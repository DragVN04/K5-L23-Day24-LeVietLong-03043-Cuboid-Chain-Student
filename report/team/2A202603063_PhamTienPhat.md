# Phạm Tiến Phát · Phân công Lab Day 24

- Mã học viên `2A202603063` · Mã vai `TB`.
- Phụ trách sprint script, đo recall/precision và cổng QC vòng 2.

## 6 frame phần việc L2

Bộ tự chọn từ Data-VF để thực hành. Dùng cùng danh sách cho PointPillars, CVAT và cả hai vòng kiểm.

`s01f14`, `s02f06`, `s02f38`, `s03f14`, `s04f22`, `s05f06`

Danh sách cho tùy chọn `--frames` nằm ở `local/frames_L2.txt`.

## Lịch CVAT

| Vòng | Lượt 1 · Tác giả | Lượt 2 · K1 | Lượt 3 · K2 |
| --- | --- | --- | --- |
| 1 | L2 · `r1_L2_T.csv` | L1 · `r1_L1_K1.csv` | L3 · `r1_L3_K2.csv` |
| 2 | L2 · `r2_L2_T.csv` | L3 · `r2_L3_K1.csv` | L1 · `r2_L1_K2.csv` |

- **T2 · L2.** Đối chiếu 6 frame ở trên với task CVAT, ghi ID task, nạp pre-label PointPillars theo cấu hình chung và lưu `r0_L2.csv` trước khi sửa. Nếu Coach đã nạp đúng pre-label, xuất r0 từ task có sẵn.
- **T3 · Vòng 1.** Sửa pre-label của L2 theo guideline v0. Khi làm K1/K2, kiểm trên CVAT local của tác giả, ghi mỗi lỗi một dòng audit và ghi nguồn `T`, `K1` hoặc `PL` ở lượt K2. Xuất snapshot ngay sau mỗi lượt vào `ket-qua/snapshots/`.
- **T6 · Vòng 2.** Bắt đầu từ bản K2 vòng 1 và dùng guideline v1. Trước khi chuyền, chạy `checks.py` trên snapshot vừa lưu, xử lý cờ hoặc ghi lý do giữ lại. Ghi số cờ còn lại và điền `co_bi_script_co` trong audit vòng 2.

## Đầu việc phụ trách

- [x] **T4 · Viết luật.** Chép `scripts/checks_starter.py` thành `ket-qua/checks.py`. Phân công mỗi thành viên viết hoặc kiểm thử một luật mới dựa trên audit vòng 1. Tích hợp ít nhất 3 luật mới để có tổng cộng ít nhất 6 luật, mỗi luật mới có một ví dụ bắt đúng.
- [x] **T4 · Đo và giải thích kết quả.** Chạy `scripts/script_eval.py` trên snapshot `_T` và `_K1` của cả L1–L3, kể cả phần việc chưa có dòng audit. Trong `script_report.md`, ghi recall và precision theo mã lỗi, số cờ và precision theo luật, kèm tử số/mẫu số. Giải thích `null` khi mẫu số bằng 0. Mở cờ chưa khớp audit bằng `scripts/bev_viz.py` trên đúng snapshot. Ghi tối đa 3 ví dụ cờ đúng và 2 ví dụ cờ nhầm từ dữ liệu, dùng ca tự tạo riêng để minh họa luật mới khi thiếu ca thật.
- [x] **T5–T7 · Đo lại và hỗ trợ QC5.** Gửi lỗi lặp từ script cho TA để lập đề xuất. Hướng dẫn cả nhóm dùng cổng QC, sau đó đo lại với `--round 2` và `schedule_r2.csv`. Tham gia kiểm cuboid và quét E5 theo phân công của TA.
- [ ] **T9 · Trình bày.** Soạn slide 4 về luật hiệu quả và recall/precision. Tổng hợp 5 slide của nhóm thành `ket-qua/present.pdf`, dùng bảng, biểu đồ hoặc sơ đồ theo quy định nộp bài. Làm exit ticket 3 câu và nộp URL fork nhóm trên LMS.

## Tự đánh giá cá nhân

| Việc đã làm và bằng chứng | Điểm yếu có số liệu vòng 1 | Hành động và mục tiêu chốt trước vòng 2 | Kết quả vòng 2 và mức đạt |
| --- | --- | --- | --- |
| T2–T3: `r0_L2.csv` (128), `r1_L2_T.csv` (90), `r1_L1_K1.csv` (72, 14 dòng audit), `r1_L3_K2.csv` (72, 19 dòng audit). T4–T6: `ket-qua/checks.py` (8 luật: 3 starter + 5 mới), `ket-qua/script_report.md` (`script_eval_r1.json`, `script_eval_r2.json`), `r2_L2_T.csv` (102 hộp, 0 cờ), `r2_L3_K1.csv` (73 hộp), `r2_L1_K2.csv` (80 hộp), `audit_log_r2.csv` (4 dòng kiểm của TB), đối chiếu LiDAR 6 ca QC5 trên `L2`. | Nhóm lỗi `E5 + E6` nguồn `T` trên `L2` = `23 / 90` = **2,56 lỗi/10 hộp** (`E5 = 17`, `E6 = 6`; tổng lỗi nguồn `T` = `24 / 90` = `2,67 lỗi/10 hộp`). | Rà từng cụm điểm LiDAR `≤ 50 m` đối chiếu 7 camera (ưu tiên 10–35 m cho `Cyclist`, `Pedestrian`, `Bus`) và chạy bắt buộc cổng QC `ket-qua/checks.py` trước khi chuyền; mục tiêu giảm `E5 + E6` nguồn `T` trên `L2` xuống **≤ 0,50 lỗi/10 hộp**. | `E5 + E6` nguồn `T` trên `L2` = `0 / 102` = **0,00 lỗi/10 hộp** (`E5 = 0`, `E6 = 0`; tổng lỗi nguồn `T` giảm từ `2,67` xuống `0,10 lỗi/10 hộp` theo `member_report_v1.md`) → đạt **100,0%** (`1,000`) mục tiêu. |

Tài liệu đối chiếu [Hướng dẫn lab](../../docs/lab-day24.html#nhiem-vu) · [Lệnh thực hành](../../ngay-24/lab-24.md) · [Hồ sơ nộp](../../SUBMISSION.md).
