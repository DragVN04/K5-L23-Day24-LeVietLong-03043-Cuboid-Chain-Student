# TEAM · Day 24

- **Mã nhóm:** `2A202603043` (`03043` trong `session.md` và guideline)
- **Lớp:** `K5-L23`
- **Trưởng nhóm kiêm nghiệm thu:** Lê Việt Long (`TA`)

| Mã vai | Thành viên | Mã học viên | Trách nhiệm |
| --- | --- | --- | --- |
| `TA` | Lê Việt Long | `2A202603043` | Guideline và mã lỗi, chốt frame khó và nghiệm thu QC5 |
| `TB` | Phạm Tiến Phát | `2A202603063` | Sprint script, đo recall/precision và cổng QC |
| `TC` | Nguyễn Văn Quang | `2A202603200` | Gom audit và snapshot, báo cáo cải thiện và đầu mối đối chiếu Gold |

Dùng bí danh hoặc mã vai. `T` là tác giả, `K1` và `K2` là hai người kiểm khác nhau.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | `TA` | `TB` | `TC` | `TC` | `TB` |
| L2 | `TB` | `TC` | `TA` | `TA` | `TC` |
| L3 | `TC` | `TA` | `TB` | `TB` | `TA` |

## Việc đã làm và thay đổi thử ở Vòng 2

- **`TA` (Lê Việt Long):** Soạn `guideline_v0.md`, duyệt `cr_form.csv` (`ĐX-01`–`ĐX-04`), lập `guideline_v1.md` và chủ trì nghiệm thu QC5 (`qc5.csv`, `qc5-frames.csv`, `decision.md`). Thử nghiệm ở Vòng 2: quét 2 lượt toàn cảnh 7 camera + LiDAR `≤ 50 m` và chạy `checks.py` trước khi chuyền (`E5 + E8` nguồn `T` trên `L1` giảm từ `2,36` xuống `0,13 lỗi/10 hộp`).
- **`TB` (Phạm Tiến Phát):** Phát triển 8 luật trong `ket-qua/checks.py`, đo `script_eval.py` cho cả hai vòng (`script_report.md`) và thiết lập cổng QC Vòng 2. Thử nghiệm ở Vòng 2: rà từng cụm LiDAR `≤ 50 m` đối chiếu camera và kiểm cổng `checks.py` trước khi chuyền (`E5 + E6` nguồn `T` trên `L2` giảm từ `2,56` xuống `0,00 lỗi/10 hộp`, riêng `L2` còn `0` cờ QC).
- **`TC` (Nguyễn Văn Quang):** Tổng hợp nhật ký audit, snapshot và báo cáo cải thiện (`member_report_v0.md`, `member_report_v1.md`), đầu mối đối chiếu Gold (`gold_report.md`). Thử nghiệm ở Vòng 2: đối chiếu người lái xe hai bánh, kiểm che khuất phần dưới (`[R-03043-01]`) và bảo toàn thuộc tính `occluded` khi xuất/nạp CSV (`E8 + E6` nguồn `T` trên `L3` giảm từ `1,36` xuống `0,42 lỗi/10 hộp`; lỗi `K1` gây thêm toàn nhóm giảm từ `22` về `0`).

[Lịch và frame](ket-qua/session.md) · [Báo cáo cải thiện](ket-qua/member_report_v1.md) · [Quyết định QC5](ket-qua/decision.md)
