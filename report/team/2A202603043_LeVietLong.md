# Lê Việt Long · Phân công Lab Day 24

- Mã học viên `2A202603043` · Mã vai `TA`.
- Phụ trách guideline, mã lỗi và nghiệm thu QC5.

## 6 frame phần việc L1

Bộ tự chọn từ Data-VF để thực hành. Dùng cùng danh sách cho PointPillars, CVAT và cả hai vòng kiểm.

`s01f06`, `s01f38`, `s02f14`, `s03f22`, `s04f06`, `s05f38`

Danh sách cho tùy chọn `--frames` nằm ở `local/frames_L1.txt`.

## Lịch CVAT

| Vòng | Lượt 1 · Tác giả | Lượt 2 · K1 | Lượt 3 · K2 |
| --- | --- | --- | --- |
| 1 | L1 · `r1_L1_T.csv` | L3 · `r1_L3_K1.csv` | L2 · `r1_L2_K2.csv` |
| 2 | L1 · `r2_L1_T.csv` | L2 · `r2_L2_K1.csv` | L3 · `r2_L3_K2.csv` |

- **T2 · L1.** Đối chiếu 6 frame ở trên với task CVAT, ghi ID task, nạp pre-label PointPillars theo cấu hình chung và lưu `r0_L1.csv` trước khi sửa. Nếu Coach đã nạp đúng pre-label, xuất r0 từ task có sẵn.
- **T3 · Vòng 1.** Sửa pre-label của L1 theo guideline v0. Khi làm K1/K2, kiểm trên CVAT local của tác giả, ghi mỗi lỗi một dòng audit và ghi nguồn `T`, `K1` hoặc `PL` ở lượt K2. Xuất snapshot ngay sau mỗi lượt vào `ket-qua/snapshots/`.
- **T6 · Vòng 2.** Bắt đầu từ bản K2 vòng 1 và dùng guideline v1. Trước khi chuyền, chạy `checks.py` trên snapshot vừa lưu, xử lý cờ hoặc ghi lý do giữ lại. Ghi số cờ còn lại và điền `co_bi_script_co` trong audit vòng 2.

## Đầu việc phụ trách

- [x] **T1 · Guideline và lịch.** Ghi mã nhóm, nguồn danh sách frame, SHA256 và phân vai vào `ket-qua/session.md`. Ghi SEED khi Coach công bố. Lịch cho bộ tự chọn nằm ở `ket-qua/schedule.csv`, sinh từ `local/frames.txt` theo thứ tự `TA TB TC`. Điền lịch và vai phụ trách vào bản sao `TEAM.md` trong hồ sơ nhóm. Cùng nhóm viết `guideline_v0.md` tối đa một trang, đủ 5 lớp và ít nhất 5 Rule ID đo được về che khuất, thưa điểm, hướng đầu xe, đáy chạm đường và ranh giới Car/Truck. Chốt mã lỗi E1–E8 và thử trên 2 frame.
- [x] **T5 · Duyệt đổi quy tắc.** Cùng nhóm lập ít nhất 3 đề xuất có bằng chứng trong `cr_form.csv` để Coach duyệt. Áp dụng các đề xuất đã duyệt vào `guideline_v1.md`, ghi mã đề xuất trong changelog và tạo `schedule_r2.csv` bằng `--round 2` với cùng thứ tự thành viên và danh sách frame.
- [x] **T7 · Nghiệm thu QC5.** Khóa bộ snapshot K2 vòng 2, guideline v1, danh sách frame và mốc commit. Chia nhóm kiểm ít nhất 60 cuboid duy nhất trong 50 m của cả lô, gồm ít nhất 10 hộp mỗi phần việc và 6 hộp ở frame khó Coach chỉ định. Lấy ít nhất 1 Truck hoặc Bus và mẫu ở dải trên 30 đến 50 m nếu có. Ghi seed lấy mẫu, phân công quét E5 ít nhất 1 frame mỗi phần việc và lưu `qc5.csv`, `qc5-frames.csv`. Ký `decision.md` hoặc `qc5.pdf` theo luật QC5. E5 nặng đã xác minh dẫn đến **Rework**.
- [x] **T9 · Trình bày.** Soạn slide 1 về gói frame và số hộp giữ/sửa/xóa/thêm trên một phần việc, slide 2 về lịch chuyền. Làm exit ticket 3 câu và nộp URL fork nhóm trên LMS.

## Tự đánh giá cá nhân

| Việc đã làm và bằng chứng | Điểm yếu có số liệu vòng 1 | Hành động và mục tiêu chốt trước vòng 2 | Kết quả vòng 2 và mức đạt |
| --- | --- | --- | --- |
| T1–T3: `session.md`, `schedule.csv`, `guideline_v0.md`, `r0_L1.csv`, `r1_L1_T.csv` (72 hộp). T5–T9: `cr_form.csv` (`ĐX-01`–`ĐX-04`), `guideline_v1.md`, `schedule_r2.csv`, `r2_L1_T.csv` (79 hộp), `r2_L2_K1.csv` (101 hộp), `r2_L3_K2.csv` (76 hộp), chủ trì nghiệm thu QC5 (`qc5.csv`: `68` hộp, `0/68` lỗi chính; `qc5-frames.csv`: `6/6` frame, `0` E5 còn tồn; `decision.md`: **Release**). | Nhóm lỗi `E5 + E8` nguồn `T` trên `L1` = `17 / 72` = **2,36 lỗi/10 hộp** (`E5 = 9`, `E8 = 8`; tổng lỗi nguồn `T` = `21 / 72` = `2,92 lỗi/10 hộp`). | Quét 2 lượt toàn cảnh 7 camera + LiDAR `≤ 50 m` (chú ý `Cyclist`/`Pedestrian` và bật `occluded=1` khi có vật chắn) và chạy `ket-qua/checks.py` trước khi chuyền máy; mục tiêu giảm `E5 + E8` nguồn `T` trên `L1` xuống **≤ 0,50 lỗi/10 hộp**. | `E5 + E8` nguồn `T` trên `L1` = `1 / 79` = **0,13 lỗi/10 hộp** (`E5 = 1`, `E8 = 0`; tổng lỗi nguồn `T` giảm từ `2,92` xuống `0,25 lỗi/10 hộp` theo `member_report_v1.md`) → đạt **100,0%** (`1,000`) mục tiêu. |

Tài liệu đối chiếu [Hướng dẫn lab](../../docs/lab-day24.html#nhiem-vu) · [Luật QC5](../../docs/lab-day24.html#khuon-qc5) · [Hồ sơ nộp](../../SUBMISSION.md).
