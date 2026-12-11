# Phiên thực hành Day 24 · Cuboid Chain

- **Mã nhóm tạm** `03043` theo [guideline v0](guideline_v0.md). Chờ xác nhận mã nhóm chính thức.
- **SEED phiên** Chưa có SEED do Coach cung cấp trong hồ sơ. Nhóm tự chọn bộ frame thực hành từ Data-VF.
- **Danh sách frame** `local/frames.txt` có 18 frame khác nhau, theo thứ tự L1 → L2 → L3. Mỗi phần việc có 6 frame và dùng cùng bộ frame ở cả hai vòng.
- **SHA256 danh sách frame** `7392dafddd0c569aed6b4b49db369f6fc604938471e4bdc02c1fdcc5e11470fe`, tính bằng `scripts/session.py` trên danh sách đã chuẩn hóa, mỗi mã một dòng.

## Thành viên và trách nhiệm

| Mã vai | Thành viên | Phụ trách |
| --- | --- | --- |
| TA | Lê Việt Long | Guideline, mã lỗi và nghiệm thu QC5 |
| TB | Phạm Tiến Phát | Sprint script, đo recall/precision và cổng QC vòng 2 |
| TC | Nguyễn Văn Quang | Audit, snapshot, báo cáo cải thiện và đối chiếu Gold |

## Danh sách frame và lịch chuyền

| Phần việc | Frame theo thứ tự | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | `s01f06 s01f38 s02f14 s03f22 s04f06 s05f38` | TA | TB | TC | TC | TB |
| L2 | `s01f14 s02f06 s02f38 s03f14 s04f22 s05f06` | TB | TC | TA | TA | TC |
| L3 | `s01f22 s02f22 s03f06 s03f38 s04f38 s05f22` | TC | TA | TB | TB | TA |

T là tác giả. K1 và K2 kiểm nối tiếp trên CVAT local của tác giả. L1 dùng task `37`, job `35` theo đường dẫn đã dùng khi làm bài. ID task L2 và L3 trên máy tác giả cần xác nhận.

[Lịch vòng 1](schedule.csv) · [Lịch vòng 2](schedule_r2.csv) · [Phân công thành viên](../report/team/)

## Nguồn gốc snapshot r0 của L1

[r0_L1.csv](snapshots/r0_L1.csv) là bản pre-label **tái tạo** bằng cách chạy lại PointPillars Day 14 trên 6 frame L1 từ Data-VF. Nguồn của CSV là kết quả mô hình chuyển bằng `scripts/prelabel.py to-csv`, với ID dự đoán theo từng frame. Snapshot gốc của task CVAT `37` trước khi sửa hiện chưa tìm thấy.

- Dùng trọng số `epoch_160.pth` và cấu hình lưu trong `local/cvat/pp_L1_from3.json`, với ngưỡng điểm tin cậy `0,10`. Bản sao cấu hình và JSON của lần chạy lại nằm trong `local/r0_L1_rebuilt/`.
- Kết quả có **188 cuboid**. Dự đoán trên `s02f14`, `s03f22`, `s04f06` và `s05f38` khớp hoàn toàn với JSON còn lưu. Hai frame `s01f06` và `s01f38` được chạy lại bằng cùng cấu hình.
- SHA256 của CSV là `eaddef515759652fd5c111316ac8e9b07ec88309d316930e063efb48dd58a664`. Việc dùng bản tái tạo thay cho snapshot gốc khi chấm còn chờ Coach xác nhận.

## Chốt quy tắc vòng 2

Coach giao TA (Lê Việt Long) quyết định guideline v1. TA duyệt ĐX-01 đến ĐX-04 theo audit vòng 1. Xem [phiếu đề xuất](cr_form.csv) và [lịch sử thay đổi](guideline_v1.md#lịch-sử-thay-đổi).

Vòng 2 giữ nguyên tác giả và 18 frame, đổi chỗ K1/K2 theo [lịch vòng 2](schedule_r2.csv). Hồ sơ hiện chưa có đơn A hoặc B theo mục 9.2. Phạm vi đang áp dụng là 50 m và mỗi Cyclist dùng một hộp bao cả người lẫn xe.
