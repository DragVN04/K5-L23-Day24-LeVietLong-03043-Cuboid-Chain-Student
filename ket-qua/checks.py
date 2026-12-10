"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def signed_footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def footprint(self, box):
        u, v = self.signed_footprint(box)
        return np.abs(u), np.abs(v)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (np.abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]

    def non_ground_mask(self, box, z_top_pad=0.0):
        ground = self.ground_z(box)
        z_floor = (ground if ground is not None else box["z"] - box["h"] / 2) + 0.25
        z_ceil = box["z"] + box["h"] / 2 + z_top_pad
        z = self.points[:, 2]
        return (z > z_floor) & (z <= z_ceil)


def _box_corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    hl, hw = box["l"] / 2, box["w"] / 2
    return [(box["x"] + c * u - s * v, box["y"] + s * u + c * v)
            for u, v in ((hl, hw), (-hl, hw), (-hl, -hw), (hl, -hw))]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _line_cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    denom = dx * ey - dy * ex
    if abs(denom) < 1e-12:
        return p
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / denom
    return p[0] + t * dx, p[1] + t * dy


def _clip_poly(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inside = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_line_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_line_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def _bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + (a["w"] + b["w"]) / 2:
        return 0.0
    inter = _clip_poly(_box_corners(a), _box_corners(b))
    inter_area = _poly_area(inter) if len(inter) >= 3 else 0.0
    union_area = a["l"] * a["w"] + b["l"] * b["w"] - inter_area
    return inter_area / union_area if union_area > 0 else 0.0


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_overlap(box, ctx):
    """Flag overlapping cuboids in BEV and Z (duplicate/ghost box)."""
    z_min = box["z"] - box["h"] / 2
    z_max = box["z"] + box["h"] / 2
    for other in ctx.neighbors(box, max(box["l"], 16.0) + 1.0):
        z_overlap = min(z_max, other["z"] + other["h"] / 2) - max(z_min, other["z"] - other["h"] / 2)
        if z_overlap > 0 and _bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_ground_ghost(box, ctx):
    """Flag boxes with >= 5 points that mostly contain ground-level points."""
    pts = ctx.points_in_box(box)
    if len(pts) < 5:
        return []
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    non_ground = int(np.count_nonzero(pts[:, 2] > ground + 0.25))
    if non_ground < 3 or non_ground / len(pts) < 0.15:
        return ["E6"]
    return []


def rule_yaw_pca(box, ctx):
    """Flag heading mismatch against elongated 2D PCA axis of non-ground points."""
    if box["cls"] not in {"Car", "Truck", "Bus", "Cyclist"}:
        return []
    u, v = ctx.signed_footprint(box)
    in_footprint = (np.abs(u) <= box["l"] / 2) & (np.abs(v) <= box["w"] / 2)
    mask = in_footprint & ctx.non_ground_mask(box)
    xy = ctx.points[mask, :2]
    if len(xy) < 15:
        return []
    centered = xy - xy.mean(axis=0)
    cov = np.cov(centered, rowvar=False)
    eigvals, eigvecs = np.linalg.eigh(cov)
    idx = int(np.argmax(eigvals))
    lam_max = float(eigvals[idx])
    lam_min = float(eigvals[1 - idx])
    if lam_max / max(lam_min, 1e-6) < 5.0:
        return []
    axis = eigvecs[:, idx]
    proj = centered @ axis
    if float(proj.max() - proj.min()) < 0.55 * box["l"]:
        return []
    pca_angle = math.atan2(float(axis[1]), float(axis[0]))
    diff = abs((box["yaw"] - pca_angle) % math.pi)
    diff = min(diff, math.pi - diff)
    return ["E1"] if diff > math.radians(30) else []


def rule_class_size(box, ctx):
    """Flag clear class/dimension mismatches across VF taxonomy boundaries."""
    cls = box["cls"]
    l, w, h = box["l"], box["w"], box["h"]
    if cls == "Pedestrian" and max(l, w) >= 1.2:
        return ["E4"]
    if cls == "Cyclist" and max(l, w) <= 1.0:
        return ["E4"]
    if cls == "Car" and (l >= 5.6 or h >= 2.3 or (l <= 3.0 and w <= 1.4)):
        return ["E4"]
    return []


def rule_center_shift(box, ctx):
    """Flag boxes shifted off the object when a side halo has points and the opposite strip is empty."""
    u, v = ctx.signed_footprint(box)
    hl, hw = box["l"] / 2, box["w"] / 2
    ng = ctx.non_ground_mask(box, z_top_pad=0.20)
    in_box_ng = ng & (np.abs(u) <= hl) & (np.abs(v) <= hw)
    if int(np.count_nonzero(in_box_ng)) < 5:
        return []

    z = ctx.points[:, 2]
    not_in_neighbor = np.ones(len(ctx.points), dtype=bool)
    for other in ctx.boxes:
        if other["id"] == box["id"]:
            continue
        ou, ov = ctx.signed_footprint(other)
        in_other = ((np.abs(ou) <= other["l"] / 2 + 0.15)
                    & (np.abs(ov) <= other["w"] / 2 + 0.15)
                    & (np.abs(z - other["z"]) <= other["h"] / 2 + 0.15))
        not_in_neighbor &= ~in_other

    halo_valid = ng & not_in_neighbor
    checks = (
        (halo_valid & (u >= hl + 0.15) & (u <= hl + 0.65) & (np.abs(v) <= hw),
         in_box_ng & (u <= -hl + 0.35 * box["l"])),
        (halo_valid & (u <= -hl - 0.15) & (u >= -hl - 0.65) & (np.abs(v) <= hw),
         in_box_ng & (u >= hl - 0.35 * box["l"])),
        (halo_valid & (v >= hw + 0.15) & (v <= hw + 0.65) & (np.abs(u) <= hl),
         in_box_ng & (v <= -hw + 0.35 * box["w"])),
        (halo_valid & (v <= -hw - 0.15) & (v >= -hw - 0.65) & (np.abs(u) <= hl),
         in_box_ng & (v >= hw - 0.35 * box["w"])),
    )
    for halo_mask, opp_mask in checks:
        if int(np.count_nonzero(halo_mask)) >= 10 and int(np.count_nonzero(opp_mask)) <= 1:
            return ["E7"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
