# QC5 vòng 2 · Release

Ngày 11/12/2026. Trưởng nhóm Lê Việt Long (TA) xác nhận kiêm vai trò nghiệm thu và giao việc phân xử. TA chốt **`s04f22`** làm frame khó vì mật độ hộp và các ca che khuất. Đối chiếu ngoại tuyến bằng guideline v1, ảnh camera đã hiệu chuẩn và LiDAR.

## Bộ snapshot chốt

**263 cuboid trên 18 frame**, toàn bộ có tâm trong 50 m. Commit tham chiếu trước sửa là `8798513bf90377a97730105809617000d7cc28cd`. Mốc dữ liệu nghiệm thu là nội dung các CSV dưới đây, được khóa theo SHA-256 trước khi tính quyết định.

| Nguồn | Số hộp | SHA-256 |
| --- | ---: | --- |
| [r2_L1_K2.csv](snapshots/r2_L1_K2.csv) | 84 | `1ee152bce6d410899d8c0bb4d61d1d994ab09170a209b04cf514257f7317f9ed` |
| [r2_L2_K2.csv](snapshots/r2_L2_K2.csv) | 103 | `74665965c2ea306530098717b795ba7f11b7e5b26b6d65f6d3b6929ff70e42ef` |
| [r2_L3_K2.csv](snapshots/r2_L3_K2.csv) | 76 | `001a9c2f6d3ee6293af4dd5dad582fc1627a51c6a83855a3da49e8c54c571bed` |
| [guideline v1](guideline_v1.md) | | `836288839d3bbbbad2bb42b8bf7f50ac8cd325fb95629e39af2e8d6cfee05230` |
| [Lịch vòng 2](schedule_r2.csv) | | `b1b3bb8805be250010dfa133906fe0d988b1f04bb43b54c22b6d193f3200d27f` |
| [Audit vòng 2](audit_log_r2.csv) | | `8b0f07e076c3bbccc191d0b7cac0fa4333f9462df03872316ff7465f72bde890` |

## Mẫu và kết quả

| Phép kiểm | Kết quả trên bộ đã chốt |
| --- | --- |
| Mẫu cuboid | **68 hộp duy nhất**, L1/L2/L3 là **24/22/22**. Đủ 5 lớp, có 8 Truck/Bus, 31 hộp ở dải trên 30 đến 50 m và **11 hộp ở frame khó `s04f22`**. |
| Lỗi cuboid | **0/68 lỗi chính** (0%, Wilson 95% từ 0 đến 5,3%), 0 nặng, 0 nhẹ, 0 hộp chờ phân xử. |
| Quét thiếu vật | **6/6 frame**, 0 frame còn E5 xác minh và 0 ca E5 chờ phân xử. Nhóm đã bổ sung 8 vật qua các lượt kiểm lại. |

Giữ mẫu phân tầng ban đầu gồm 60 hộp với seed `20261211`, kiểm lại các hộp thay đổi và kiểm cả 8 hộp bổ sung. Quét lại BEV và 7 camera ở L1 `s03f22`, `s05f38`, L2 `s01f14`, `s04f22`, L3 `s01f22`, `s03f38`. Phạm vi quét là sáu frame này. [Nhật ký cuboid](qc5.csv) và [nhật ký quét frame](qc5-frames.csv) ghi căn cứ, ID hộp và các ca đã sửa.

## Phân xử và sửa ở lượt chốt

| Ca | Kết quả |
| --- | --- |
| F-03, L1 `s03f22` | Thêm Car tối màu `#8535` ở 29,85 m. Cam07/cam08 và 39 điểm LiDAR xác nhận cụm mũi xe riêng. |
| F-04 và F-07, L2 `s04f22` | Thêm Pedestrian `#8536` và Cyclist `#8537` bên làn hai bánh. Tách hai người theo cam01/cam07 và đối chiếu tư thế để phân lớp. |
| F-05 và F-08, L3 `s01f22` | Thêm hai Cyclist `#8538`, `#8539`. Cam01/cam03 thấy hai cụm ở độ sâu khác nhau. Cam07 của frame liền kề `s01f23` tách hai xe. |
| QC5-011, L1 `#7296` | Đổi Truck thành Bus theo hình dáng minibus chở khách. Giữ kích thước đo từ LiDAR. |
| QC5-019, QC5-024, QC5-036, QC5-038 | Giữ Car cho hai xe sau bụi cây và hai van chở người, theo đối chiếu cửa kính, mui và vùng điểm ở đúng frame. |
| QC5-033, QC5-039, QC5-051 | Bật `occluded=1` cho L2 `#6036`. Nâng chiều cao MPV `#6049` lên 1,78 m và Truck `#7364` lên 1,80 m, căn đỉnh theo nóc và đáy theo nền. |

Cổng LiDAR phát 8 cờ ở bộ chốt, chia **3/2/3**. Cờ kích thước ở `#7296` dùng dải xe buýt lớn cho một minibus. Hai cờ đáy ở `#8536/#8537` dùng vùng điểm quanh lan can cao. Đáy hai hộp được căn từ ảnh và mặt đường lân cận. Các cờ còn lại trên hộp cũ được đối chiếu với ảnh và lịch sử cổng QC. Với vật bị che khuất, hình học phần bị che có độ bất định từ việc suy ra theo phần nhìn thấy.

**Quyết định Release.** [Phiếu QC5](../docs/qc5.html) trả về Release sau khi đối chiếu hai nhật ký và áp [luật nghiệm thu](../docs/lab-day24.html#khuon-qc5). Dùng đúng ba CSV đã khóa nếu thực hiện đối chiếu Gold.

