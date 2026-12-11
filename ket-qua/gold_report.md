# Đối chiếu Gold · Lab Day 24

**Trạng thái T8: Chưa đo.** Đến ngày 11/12/2026, hồ sơ nhóm có bộ K2 đã chốt và kết quả QC5. Repo và các gói CVAT bàn giao đã kiểm tra chưa có nhãn Gold 3D hoặc bảng kết quả T8 cho 18 frame của nhóm. Data-VF cung cấp LiDAR, ảnh camera và hiệu chuẩn. Theo [hướng dẫn T8](../docs/lab-day24.html#nhiem-vu), bảng kết quả Gold được công bố riêng cuối buổi.

## Bộ nhãn đem đối chiếu

Dùng đúng ba snapshot K2 vòng 2 đã khóa ở [quyết định QC5](decision.md). Bộ này có 263 hộp trên 18 frame, tất cả có tâm trong bán kính 50 m.

| Phần việc | Frame | Hộp trong bản K2 | Snapshot |
| --- | ---: | ---: | --- |
| L1 | 6 | 84 | [r2_L1_K2.csv](snapshots/r2_L1_K2.csv) |
| L2 | 6 | 103 | [r2_L2_K2.csv](snapshots/r2_L2_K2.csv) |
| L3 | 6 | 76 | [r2_L3_K2.csv](snapshots/r2_L3_K2.csv) |
| **Tổng** | **18** | **263** | |

## Kết quả Gold cần đối chiếu

| Lớp | Số hộp K2 | Số hộp Gold | TP / FP / FN | F1 |
| --- | ---: | --- | --- | --- |
| Car | 187 | Chưa có | Chưa đo | Chưa đo |
| Truck | 18 | Chưa có | Chưa đo | Chưa đo |
| Bus | 8 | Chưa có | Chưa đo | Chưa đo |
| Pedestrian | 16 | Chưa có | Chưa đo | Chưa đo |
| Cyclist | 34 | Chưa có | Chưa đo | Chưa đo |

| Chỉ số còn thiếu | Trạng thái |
| --- | --- |
| F1 có trọng số theo số hộp Gold mỗi lớp | Chưa đo |
| Số cặp ngược đầu, góc lệch trên 90° | Chưa đo |
| Sai số đáy tuyệt đối trung bình và sai số kích thước tương đối trung bình | Chưa đo |
| Bắt thật, gây thêm và bỏ lọt theo lượt T → K1 hoặc K1 → K2 | Chưa đo |
| Ca các lượt giữ nguyên nhưng sai khi so với Gold và ba nhận xét T8 có số | Chờ kết quả Gold |

Theo [rubric](../RUBRIC.md#đối-chiếu-gold), ghép từng cặp cùng frame và đúng lớp với BEV-IoU ≥ 0,50. Tính F1 từ TP, FP, FN rồi lấy trung bình có trọng số theo số hộp Gold mỗi lớp. Tính sai số đáy từ `z − h/2`. Với kích thước, lấy sai số tương đối lớn nhất trong ba chiều của từng cặp rồi tính trung bình. Để đo hiệu quả lượt kiểm, đối chiếu hai snapshot liên tiếp với cùng bộ Gold.

## Kết quả nội bộ đã xác minh

1. QC5 kiểm **68 hộp**, gồm **11 hộp** ở frame khó `s04f22`. Mẫu cuối ghi nhận **0/68 lỗi chính** và quyết định **Release**. [Nhật ký cuboid](qc5.csv) · [Quyết định](decision.md)
2. Nhóm quét **6 frame** và bổ sung **8 vật** qua các lượt kiểm lại, chia L1/L2/L3 là **4/2/2**. Ở lần cuối, **0/6 frame** còn E5 đã xác minh. [Nhật ký quét frame](qc5-frames.csv)
3. Ở `s03f22`, xe đỏ sẫm F-06 cách **25,04 m** có **52 điểm LiDAR** trong hộp `#8534`, đối chiếu trên cam07/cam08. [F-06 trong nhật ký quét frame](qc5-frames.csv)

## Nguồn để hoàn tất T8

Dùng bảng điểm Gold chính thức của buổi nếu có. Với buổi tự thực hành, người kiêm vai trò Coach có thể lập một bộ tham chiếu riêng bằng cách gán nhãn từ LiDAR và camera của đúng 18 frame, theo guideline v1, trước khi mở ba CSV K2 để đối chiếu. Ghi rõ nguồn và cách gán nếu dùng kết quả này để tự chấm. Báo cáo chỉ lưu bảng số tổng hợp theo [hướng dẫn nộp](../SUBMISSION.md).

