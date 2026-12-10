# Guideline Cuboid 3D v0 · Lab Day 24

T, K1 và K2 dùng **Shape** theo từng frame, mỗi vật một hộp, bán kính ngang **≤ 50 m** theo tâm. Kiểm ở 3D, Top, Side, Front và đối chiếu camera.

**Lớp cố định** · **Car** xe chở người, **Truck** xe chở hàng/chuyên dụng cỡ lớn, **Bus** xe buýt/xe khách, **Pedestrian** người đi bộ hoặc dắt xe, **Cyclist** xe hai/ba bánh có người lái (hộp bao cả người và xe).

## Quy tắc gán và kiểm

| Rule ID | Tiêu chí kiểm trong CVAT |
| --- | --- |
| `[R-03043-01]` | **Che khuất.** Bật `occluded` khi camera hoặc LiDAR cho thấy vật khác chắn một phần đối tượng. Bao cả phần có căn cứ suy ra. |
| `[R-03043-02]` | **Thưa điểm.** Gán nếu thấy khoảng 15–20% thể tích dự kiến trở lên. Dưới mức đó, cần đủ bằng chứng suy ra lớp, vị trí và hình dạng, ví dụ ảnh camera rõ. |
| `[R-03043-03]` | **Hướng.** So đầu/đuôi bằng camera. Căn `+X` ở Top theo chiều chạy hoặc đầu xe khi đỗ, lệch ≤ 30°. Người đi bộ theo hướng đi/mặt. |
| `[R-03043-04]` | **Đáy.** Ở Side/Front, căn đáy chạm dải điểm mặt đường tại vật. Độ lệch tuyệt đối giữa đáy và nền ≤ 0,30 m. |
| `[R-03043-05]` | **Car/Truck.** Bán tải và van chở hàng là **Truck**, van chở người là **Car**. So thùng/khoang hàng, cửa kính và ghế trên ảnh nếu thấy được. |
| `[R-03043-06]` | **Hình học.** Kiểm sáu mặt hộp theo cụm điểm và phần vật suy ra được. So dài × rộng × cao với đúng kiểu vật trong Bảng 4.3 Day 13. |

## Mã lỗi vòng 1

| Mã | Mức | Dấu hiệu ghi audit |
| --- | --- | --- |
| E1 · Sai hướng | Nặng / Chính | So camera. Lệch > 90° là nặng, trên 30° đến 90° là chính. |
| E2 · Sai đáy | Chính | Đáy cao hơn hoặc chìm dưới mặt đường quá 0,30 m. |
| E3 · Sai kích thước | Chính | Một chiều lệch > 15% so với vật hoặc ngoài khoảng Bảng 4.3. |
| E4 · Sai lớp | Nặng / Chính | Nhầm Pedestrian ↔ Cyclist là nặng. Nhầm Car/Truck hoặc Bus/Truck là chính. |
| E5 · Thiếu vật | Nặng / Chính | Thiếu hộp cho vật đủ điều kiện theo quy tắc 02. Nặng ở ≤ 30 m, chính ở > 30 m đến 50 m. |
| E6 · Hộp ma | Chính | Kiểm LiDAR và camera. Hộp chỉ bao vùng trống, nền, tường hoặc cây. |
| E7 · Lệch tâm | Chính | Tâm lệch rõ khỏi cụm điểm, thường > 0,30 m. Gold dùng cặp đã ghép có 0,50 ≤ BEV-IoU < 0,70. |
| E8 · Sai che khuất | Nhẹ | `occluded` bật/tắt sai theo bằng chứng che khuất và độ quan sát (quy tắc 01–02). |

**Bàn giao.** T sửa pre-label. K1/K2 kiểm, sửa và ghi mỗi lỗi một dòng, kể cả lỗi K1 gây thêm. Ghi frame, ID hộp nếu có, mức, nguồn `T`/`K1`/`PL`, tình trạng sửa, bằng chứng và Rule ID. Chuyển phân xử ca mơ hồ. Lưu snapshot mỗi lượt. [Mẫu audit](../templates/audit_log_r1.csv)

**Xác nhận tại T1.** Chốt mã nhóm thay cho mã tạm `03043`. Thử hai frame, xác nhận với Coach cách chấm E8 quanh ngưỡng 15–20%.

Day 13 `docs/GUIDELINE.md` (mục 1–3, Bảng 4.3) · [T1 Day 24](../docs/lab-day24.html#nhiem-vu) · [Mã lỗi §8.1](../docs/lab-day24.html#khuon-ma-loi)
