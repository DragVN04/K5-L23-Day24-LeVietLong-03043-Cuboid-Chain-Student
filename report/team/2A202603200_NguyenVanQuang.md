# Nguyễn Văn Quang · Phân công Lab Day 24

- Mã học viên `2A202603200` · Mã vai `TC`.
- Phụ trách audit, snapshot, báo cáo cải thiện và đối chiếu Gold.

## 6 frame phần việc L3

Bộ tự chọn từ Data-VF để thực hành. Dùng cùng danh sách cho PointPillars, CVAT và cả hai vòng kiểm.

`s01f22`, `s02f22`, `s03f06`, `s03f38`, `s04f38`, `s05f22`

Danh sách cho tùy chọn `--frames` nằm ở `local/frames_L3.txt`.

## Lịch CVAT

| Vòng | Lượt 1 · Tác giả | Lượt 2 · K1 | Lượt 3 · K2 |
| --- | --- | --- | --- |
| 1 | L3 · `r1_L3_T.csv` | L2 · `r1_L2_K1.csv` | L1 · `r1_L1_K2.csv` |
| 2 | L3 · `r2_L3_T.csv` | L1 · `r2_L1_K1.csv` | L2 · `r2_L2_K2.csv` |

- **T2 · L3.** Đối chiếu 6 frame ở trên với task CVAT, ghi ID task, nạp pre-label PointPillars theo cấu hình chung và lưu `r0_L3.csv` trước khi sửa. Nếu Coach đã nạp đúng pre-label, xuất r0 từ task có sẵn.
- **T3 · Vòng 1.** Sửa pre-label của L3 theo guideline v0. Khi làm K1/K2, kiểm trên CVAT local của tác giả, ghi mỗi lỗi một dòng audit và ghi nguồn `T`, `K1` hoặc `PL` ở lượt K2. Xuất snapshot ngay sau mỗi lượt vào `ket-qua/snapshots/`.
- **T6 · Vòng 2.** Bắt đầu từ bản K2 vòng 1 và dùng guideline v1. Trước khi chuyền, chạy `checks.py` trên snapshot vừa lưu, xử lý cờ hoặc ghi lý do giữ lại. Ghi số cờ còn lại và điền `co_bi_script_co` trong audit vòng 2.

## Đầu việc phụ trách

- [x] **T3 và T6 · Gom audit và snapshot.** Tổng hợp `ket-qua/audit_log_r1.csv` và `ket-qua/audit_log_r2.csv`. Đối chiếu phần việc, frame, ID cuboid, mã lỗi, mức độ, bằng chứng và nguồn lỗi với đúng snapshot. Soát đủ r0 và ba snapshot T/K1/K2 cho từng phần việc ở mỗi vòng.
- [x] **T5 · Báo cáo vòng 1.** Chạy `scripts/audit_report.py` với lịch vòng 1. Lập bảng mã lỗi theo tác giả và bảng lỗi K1 bỏ lọt hoặc gây thêm trong `member_report_v0.md`. Lấy từ mỗi thành viên một điểm yếu có số liệu, một hành động đo được và một mục tiêu đã chốt trước vòng 2. Gửi lỗi lặp lại cho TA để lập đề xuất đổi quy tắc.
- [x] **T6–T7 · Báo cáo cải thiện.** Tổng hợp kết quả đo lại vào `member_report_v1.md` theo cùng định nghĩa, đơn vị và cơ sở so sánh. Ghi thay đổi cặp K1/K2, tính mức đạt mục tiêu theo rubric và viết 3 kết luận có số. Tham gia kiểm cuboid và quét E5 theo phân công của TA.
- [x] **T8–T9 · Gold và bàn giao.** Khóa bộ snapshot v1 cho QC5 và lập `ket-qua/gold_report.md` (trạng thái T8 chờ bảng điểm Gold chính thức của lớp, kèm kết quả nội bộ QC5 `68` hộp, `6/6` frame). Hoàn tất slide 3, slide 5 trong `ket-qua/present.pdf`, kiểm `python -m labkit --checkpoint submit`, làm exit ticket 3 câu và nộp URL fork nhóm trên LMS.

## Tự đánh giá cá nhân

| Việc đã làm và bằng chứng | Điểm yếu có số liệu vòng 1 | Hành động và mục tiêu chốt trước vòng 2 | Kết quả vòng 2 và mức đạt |
| --- | --- | --- | --- |
| T2–T3: `r0_L3.csv`, `r1_L3_T.csv` (81 hộp), `audit_log_r1.csv` (132 dòng). T5–T9: `member_report_v0.md`, `member_report_v1.md`, `audit_log_r2.csv` (32 dòng), `r2_L3_T.csv` (72 hộp), `r2_L1_K1.csv` (79 hộp), `r2_L2_K2.csv` (103 hộp), `gold_report.md` (263 hộp K2 khóa cho T8), slide 3 & 5 trong `present.pdf`. | Nhóm lỗi `E8 + E6` nguồn `T` trên `L3` = `11 / 81` = **1,36 lỗi/10 hộp** (`E8 = 8`, `E6 = 3`; đồng thời làm phát sinh `22` lỗi `K1` ở Lượt 3 khi kiểm `L2` do reset `occluded=0`). | Kiểm tra yên xe máy có người lái mới gán `Cyclist`, bật `occluded=1` khi bị chắn bánh/thân (`[R-03043-01]`), chạy `checks.py` trước khi chuyền và bảo toàn `occluded` khi xuất/nạp CSV; mục tiêu giảm `E8 + E6` nguồn `T` trên `L3` xuống **≤ 0,25 lỗi/10 hộp**. | `E8 + E6` nguồn `T` trên `L3` = `3 / 72` = **0,42 lỗi/10 hộp** (`E8 = 3`, `E6 = 0`; lỗi `K1` gây thêm Lượt 3 giảm từ `22` xuống `0`) → đạt **85,0%** (`0,850`) mục tiêu; trung bình nhóm đạt **95,0%** (`6,65 / 7,00` điểm). |

Tài liệu đối chiếu [Hướng dẫn lab](../../docs/lab-day24.html#nhiem-vu) · [Rubric](../../RUBRIC.md#cách-tính-7-điểm-cải-thiện) · [Hồ sơ nộp](../../SUBMISSION.md).
