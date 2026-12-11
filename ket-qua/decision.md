# QC5 vòng 2 · Rework

Ngày kiểm 11/12/2026. Phụ trách nghiệm thu nhóm **TA · Lê Việt Long**. Kiểm ngoại tuyến trên bộ K2, guideline v1, LiDAR và ảnh camera Data-VF đã hiệu chuẩn.

## Phiên bản và phạm vi

Mốc khóa `76f7115b6244f10965fa4773935778b0d132f82d`. Lô có **255 cuboid trong 50 m trên 18 frame**, theo [lịch vòng 2](schedule_r2.csv). L1 dùng task 37, job 35. L2 và L3 đối chiếu theo frame và ID trong snapshot của tác giả. [Session](session.md) còn thiếu ID task/job cho hai phần này.

| Nguồn đã khóa | Số hộp | SHA-256 |
| --- | ---: | --- |
| [r2_L1_K2.csv](snapshots/r2_L1_K2.csv) | 80 | `0b10c8305ef6e07a3d2758e833664c72077492ac8f2ba4fa0786e495c87c66f5` |
| [r2_L2_K2.csv](snapshots/r2_L2_K2.csv) | 101 | `aa40984688822993fd935121ebfd70e689c6861bc1dedc7328dd9f75e3797d43` |
| [r2_L3_K2.csv](snapshots/r2_L3_K2.csv) | 74 | `e90042a318584c2fe38383760530c487f915c3e82ec252eeea60d97f950211bf` |
| [guideline_v1.md](guideline_v1.md) | | `836288839d3bbbbad2bb42b8bf7f50ac8cd325fb95629e39af2e8d6cfee05230` |
| [schedule_r2.csv](schedule_r2.csv) | | `b1b3bb8805be250010dfa133906fe0d988b1f04bb43b54c22b6d193f3200d27f` |
| [audit_log_r2.csv](audit_log_r2.csv) | | `8b0f07e076c3bbccc191d0b7cac0fa4333f9462df03872316ff7465f72bde890` |

L2 K2 của Quang có 101 hộp trên đúng 6 frame. Đối chiếu với K1 bằng frame, lớp, tâm, kích thước, yaw và `occluded` cho kết quả trùng toàn bộ. ID được cấp lại. Cổng script trả về 0 cờ. Audit vòng 2 có 32 dòng, các ID lỗi có sẵn hộp đều khớp snapshot đầu vào của lượt kiểm. Audit có 17 dòng K1 L2 và chưa có dòng K2 L2. Ca phân lớp Car/Bus ở `s04f22 #6068` vẫn chờ phân xử tại QC5-036.

## Lấy mẫu và quét frame

- Khóa danh sách trước khi xem. Sắp theo frame và ID, dùng Python `random.Random` với seed **20261211** để rút ngẫu nhiên trong từng nhóm mẫu. Mỗi L có 20 hộp và mỗi frame có hộp đại diện. Ưu tiên phủ Truck/Bus, Cyclist/Pedestrian và ít nhất 8 hộp ở dải trên 30 m đến 50 m mỗi L. Toàn mẫu có 60 hộp duy nhất, 27 hộp ở dải xa, 8 Truck/Bus và đủ 5 lớp.
- Hồ sơ chưa có frame khó do Coach chỉ định. Lượt này lấy 9 hộp ở `s04f22` làm frame khó tạm vì frame có 37 hộp và nhiều ca che khuất. Số mẫu ở frame khó do Coach xác nhận hiện là 0.
- Quét thiếu vật qua BEV và 7 camera trên 6 frame đã chốt trước. L1 `s03f22`, `s05f38`. L2 `s01f14`, `s04f22`. L3 `s01f22`, `s03f38`. Kết quả quét chỉ áp dụng cho 6 frame này.

## Kết quả và quyết định

| Phép kiểm | Kết quả |
| --- | --- |
| [Mẫu cuboid](qc5.csv) | 60 hộp, gồm 52 hộp đạt, 0 lỗi nặng, 1 lỗi chính E3, 1 lỗi nhẹ E8 và 6 hộp chờ phân xử. |
| Tỷ lệ lỗi chính trong mẫu | **1/60 = 1,67%**. Khoảng tin cậy Wilson 95% **0,3–8,9%**. |
| [Quét thiếu vật](qc5-frames.csv) | 6/6 frame đã quét. **1/6 frame có E5 xác minh**, với **2 E5 nặng**, 0 E5 chính và 3 ứng viên E5 chờ phân xử. |

**Rework toàn lô.** Quy tắc của [phiếu QC5](../docs/qc5.html) ưu tiên lỗi nặng đã xác minh trong phạm vi. Cả hai E5 ở L1, frame `s03f22`, có tâm trong 30 m theo [guideline v1](guideline_v1.md) và [luật nghiệm thu của lab](../docs/lab-day24.html#khuon-qc5).

| Mã | Phát hiện đã xác minh | Xử lý |
| --- | --- | --- |
| F-01 | Thiếu Pedestrian áo tối cạnh cọc đỏ trên đảo giữa đường, khoảng 23,81 m. | TA bổ sung trên task L1, dùng cam05/cam06 và cụm LiDAR để căn hộp. |
| F-02 | Thiếu Car trắng thứ hai trong hàng đỗ, khoảng 27,14 m, tách khỏi sedan `#7301`. | TA bổ sung hộp riêng, đối chiếu cam07/cam08 và đối chiếu cờ che khuất. |
| QC5-051 | E3 chính, L3 `s03f06 #7364` Truck. Hộp thấp hơn nóc cabin khoảng 18%. | TC căn lại chiều cao theo camera và LiDAR, giữ đáy bám nền. |
| QC5-033 | E8 nhẹ, L2 `s04f22 #6036` Car. Một phần thân bị xe gần che, `occluded=0`. | TB kiểm lại cam05/cam06 và đặt `occluded=1`. |

Phân xử 6 hộp và 3 ứng viên E5 theo bằng chứng trong hai nhật ký. Xác nhận frame khó với Coach trước lượt nghiệm thu tiếp theo. Sau khi nhóm sửa và kiểm chéo, khóa mốc snapshot mới, kiểm lại các phát hiện và chạy QC5 trên mốc đó. Dùng cùng bộ snapshot khóa cho lượt đối chiếu Gold theo [RUBRIC](../RUBRIC.md).

