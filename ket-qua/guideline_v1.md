# Guideline Cuboid 3D v1 · Lab Day 24

Vòng 2 bắt đầu từ snapshot K2 vòng 1. T, K1 và K2 chuyền theo [lịch vòng 2](schedule_r2.csv). Dùng **Shape** theo từng frame, mỗi vật một hộp. Tâm hộp phải nằm trong bán kính ngang **≤ 50 m**, tính bằng `√(x² + y²)`. Kiểm ở 3D, Top, Side, Front và đối chiếu camera.

**Lớp cố định** · **Car** xe chở người, **Truck** xe chở hàng/chuyên dụng cỡ lớn, **Bus** xe buýt/xe khách, **Pedestrian** người đi bộ hoặc dắt xe, **Cyclist** xe hai/ba bánh có người lái.

## Quy tắc gán và kiểm

| Rule ID | Tiêu chí kiểm trong CVAT |
| --- | --- |
| `[R-03043-01]` | **Che khuất.** Bật `occluded=1` nếu camera hoặc LiDAR cho thấy vật khác che một phần đối tượng, kể cả khi lan can, cây hoặc xe che bánh hay thân dưới. Bao cả phần suy ra có căn cứ. Khi chuyển CSV, đối chiếu cờ trước và sau ở mọi hộp không chỉnh che khuất. |
| `[R-03043-02]` | **Thưa điểm và xe hai bánh.** Gán nếu thấy khoảng 15–20% thể tích dự kiến trở lên. Dưới mức đó, cần đủ căn cứ xác định lớp, vị trí và hình dạng. Kiểm camera trước khi xóa hoặc bỏ qua vật sau tán cây trong phạm vi. Chỉ thêm hộp có tâm cách ≤ 50 m. Dùng Cyclist bao cả người và xe khi thấy người đang lái. Gán Pedestrian cho người dắt xe. Bỏ hộp nếu camera xác nhận xe dựng không có người lái hay dắt. |
| `[R-03043-03]` | **Hướng.** So đầu và đuôi bằng camera. Căn `+X` ở Top theo chiều chạy hoặc đầu xe khi đỗ, lệch ≤ 30°. Người đi bộ theo hướng đi hoặc hướng mặt. |
| `[R-03043-04]` | **Đáy.** Ở Side/Front, căn đáy chạm dải điểm mặt đường tại vật. Độ lệch tuyệt đối giữa đáy và nền ≤ 0,30 m. |
| `[R-03043-05]` | **Car/Truck.** Bán tải và van chở hàng là **Truck**, van chở người là **Car**. So thùng/khoang hàng, cửa kính và ghế trên ảnh nếu thấy được. |
| `[R-03043-06]` | **Hình học.** Kiểm sáu mặt hộp theo cụm điểm và phần vật suy ra được. So dài × rộng × cao với đúng kiểu vật trong Bảng 4.3 Day 13. |

## Mã lỗi và mức độ

| Mã | Mức | Dấu hiệu ghi audit |
| --- | --- | --- |
| E1 · Sai hướng | Nặng / Chính | Lệch > 90° là nặng, trên 30° đến 90° là chính. |
| E2 · Sai đáy | Chính | Đáy cao hơn hoặc chìm dưới mặt đường quá 0,30 m. |
| E3 · Sai kích thước | Chính | Một chiều lệch > 15% so với vật hoặc ngoài khoảng Bảng 4.3. |
| E4 · Sai lớp | Nặng / Chính | Nhầm Pedestrian ↔ Cyclist là nặng. Nhầm Car/Truck hoặc Bus/Truck là chính. |
| E5 · Thiếu vật | Nặng / Chính | Thiếu hộp cho vật đủ căn cứ gán. Nặng ở ≤ 30 m, chính ở > 30 m đến 50 m. |
| E6 · Hộp ma | Chính | Camera và LiDAR cho thấy hộp bao nền, cây, vật ngoài lớp hoặc vùng trống. |
| E7 · Lệch tâm | Chính | Tâm lệch rõ khỏi cụm điểm, thường > 0,30 m. Với cặp đã ghép Gold, 0,50 ≤ BEV-IoU < 0,70. |
| E8 · Sai che khuất | Nhẹ | `occluded` bật hoặc tắt sai theo bằng chứng quan sát. |

## Bàn giao và cổng QC

Trước khi chuyền, T và K1 chạy `checks.py` trên snapshot vừa lưu. Đối chiếu cờ qua LiDAR và camera, nhất là E2, E3, E6, và kiểm riêng bán kính theo tâm. Ghi số cờ còn lại và lý do cho từng cờ giữ lại trước khi bàn giao.

K1 và K2 ghi mỗi lỗi một dòng trong [audit vòng 2](../templates/audit_log_r2.csv), kèm frame, ID hộp nếu có, mức, nguồn `T`/`K1`/`PL`, tình trạng sửa, bằng chứng, Rule ID và `co_bi_script_co` (`co`/`khong`). Chuyển phân xử ca còn mơ hồ. Xuất snapshot sau mỗi lượt.

## Lịch sử thay đổi

TA chốt theo phân công của Coach. Chi tiết và bằng chứng nằm trong [phiếu đề xuất](cr_form.csv) và [báo cáo vòng 1](member_report_v0.md).

| Đề xuất | Thay đổi áp dụng |
| --- | --- |
| ĐX-01 | R-03043-01 · Kiểm che khuất phần dưới và bảo toàn cờ khi chuyển CSV. |
| ĐX-02 | R-03043-02 · Phân biệt người lái, người dắt và xe dựng. |
| ĐX-03 | R-03043-02 · Kiểm bán kính theo tâm và đối chiếu camera cho vật sau tán cây. |
| ĐX-04 | Cổng QC · Chạy script, kiểm bán kính riêng và ghi cách xử lý cờ trước khi chuyền. |
