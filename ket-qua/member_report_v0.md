# Báo cáo Vòng 1 & Kế hoạch Cải thiện (v0) · Lab Day 24

- **Mã nhóm:** `2A202603043`
- **Người tổng hợp:** `TC` (Nguyễn Văn Quang)
- **Cơ sở dữ liệu:** `ket-qua/audit_log_r1.csv` (132 dòng: nguồn `PL` = 49, `T` = 61, `K1` = 22), `ket-qua/schedule.csv`, `ket-qua/audit_report_r1.json`.
- **Số hộp theo snapshot:**
  - Bản Tác giả (`_T`): `L1` = 72, `L2` = 90, `L3` = 81 (tổng 243 hộp).
  - Bản K1 (`_K1`): `L1` = 72, `L2` = 100, `L3` = 72 (tổng 244 hộp).
  - Bản K2 (`_K2`): `L1` = 80, `L2` = 99, `L3` = 72 (tổng 251 hộp).

---

## 1. Bảng mã lỗi theo tác giả (Vòng 1)

Số liệu `nguon_loi = T` lấy trực tiếp từ `audit_report_r1.json`; cột `PL còn tồn` thống kê các lỗi có `nguon_loi = PL` chưa được sửa ở lượt Tác giả.

| Tác giả | Phần việc | Số hộp `_T` | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi `T` | Lỗi `T` / 10 hộp | `PL` còn tồn |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TA` | `L1` | 72 | 1 | 0 | 0 | 2 | 9 | 1 | 0 | 8 | **21** | **2,92** | 3 (`E2=3`) |
| `TB` | `L2` | 90 | 0 | 0 | 0 | 1 | 17 | 6 | 0 | 0 | **24** | **2,67** | 9 (`E1=1, E8=8`) |
| `TC` | `L3` | 81 | 0 | 0 | 3 | 1 | 1 | 3 | 0 | 8 | **16** | **1,98** | 37 (`E1=5, E2=4, E3=1, E4=4, E6=1, E8=22`) |
| **Tổng** | **L1–L3** | **243** | **1** | **0** | **3** | **4** | **27** | **10** | **0** | **16** | **61** | **2,51** | **49** |

---

## 2. Bảng lỗi K1 bỏ lọt và lỗi K1 gây thêm

> **Nguyên tắc đối chiếu (theo Rubric):** Chỉ mô tả thao tác và số liệu để cải thiện quy trình; **không xếp hạng người kiểm**.

### 2.1. Lỗi còn tồn sau K1 (`loi_con_ton_sau_k1` ở Lượt 3, `nguon_loi ∈ {T, PL}`)

| Vai K1 | Kiểm phần việc | Số hộp `_K1` | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Lỗi bỏ lọt / 10 hộp |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TA` | `L3` | 72 | 3 | 2 | 2 | 3 | 0 | 0 | 0 | 9 | **19** | **2,64** |
| `TB` | `L1` | 72 | 0 | 0 | 0 | 0 | 9 | 1 | 0 | 0 | **10** | **1,39** |
| `TC` | `L2` | 100 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 8 | **10** | **1,00** |
| **Tổng** | **L1–L3** | **244** | **4** | **2** | **2** | **3** | **10** | **1** | **0** | **17** | **39** | **1,60** |

### 2.2. Lỗi K1 gây thêm (`luot = 3`, `nguon_loi = K1`)

| Vai K1 | Kiểm phần việc | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng gây thêm | Nguyên nhân thao tác |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `TA` | `L3` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | Kiểm trực tiếp trên bản gốc, không làm phát sinh lỗi mới. |
| `TB` | `L1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | Kiểm trực tiếp trên bản gốc, không làm phát sinh lỗi mới. |
| `TC` | `L2` | 0 | 0 | 1 | 1 | 2 | 1 | 0 | 17 | **22** | 17 lỗi `E8` phát sinh do dùng `prelabel.py push` tạo task kiểm rời làm reset `occluded=0`; 2 lỗi `E5` do xóa nhầm 2 xe bị tán cây che ở `s02f06`; 1 `E6` + 1 `E4` + 1 `E3` do thêm/đổi hộp chưa đối chiếu kỹ camera. |

---

## 3. Điểm yếu có số liệu, hành động đo được và mục tiêu chốt trước Vòng 2

Cơ sở so sánh thống nhất giữa Vòng 1 và Vòng 2: **Số lỗi nguồn `T` thuộc nhóm mã lỗi mục tiêu trên 10 hộp ở bản `_T`** (đơn vị: *lỗi / 10 hộp*). Tỷ lệ đạt mục tiêu Vòng 2 sẽ được tính theo công thức Rubric: `(Vòng 2 − Vòng 1) / (Mục tiêu − Vòng 1)`.

| Thành viên | Điểm yếu có số liệu (Vòng 1) | Hành động đo được trước & trong Vòng 2 | Chỉ số & Mục tiêu Vòng 2 |
| --- | --- | --- | --- |
| `TA` (`L1`) | Nhóm lỗi **`E5 + E8`** nguồn `T` = `17 / 72` = **2,36 lỗi/10 hộp** (`E5 = 9`, `E8 = 8`). | Quét 2 lượt toàn cảnh camera (`cam01`–`cam09`) + LiDAR trong bán kính `≤ 50 m` (chú ý `Cyclist`/`Pedestrian` và bật `occluded=1` khi có vật chắn); chạy `ket-qua/checks.py` trước khi chuyền máy. | Giảm lỗi `E5 + E8` nguồn `T` xuống **≤ 0,50 lỗi/10 hộp**. |
| `TB` (`L2`) | Nhóm lỗi **`E5 + E6`** nguồn `T` = `23 / 90` = **2,56 lỗi/10 hộp** (`E5 = 17`, `E6 = 6`). | Rà từng cụm điểm LiDAR `≤ 50 m` đối chiếu camera (ưu tiên dải `10–35 m` cho `Cyclist`, `Pedestrian`, `Bus`) để không sót vật; chạy `ket-qua/checks.py` loại hộp ma trước khi chuyền máy. | Giảm lỗi `E5 + E6` nguồn `T` xuống **≤ 0,50 lỗi/10 hộp**. |
| `TC` (`L3`) | Nhóm lỗi **`E8 + E6`** nguồn `T` = `11 / 81` = **1,36 lỗi/10 hộp** (`E8 = 8`, `E6 = 3`; đồng thời để tồn 22 `E8` từ `PL` và làm reset `occluded=0` khi kiểm `L2`). | Kiểm tra yên xe máy có người lái mới gán `Cyclist` (`[R-03043-02]`), rà từng xe bật `occluded=1` khi bị chắn bánh/thân (`[R-03043-01]`), chạy `checks.py` trước khi chuyền và không làm mất thuộc tính `occluded` khi kiểm chéo. | Giảm lỗi `E8 + E6` nguồn `T` xuống **≤ 0,25 lỗi/10 hộp**. |

---

## 4. Tổng hợp lỗi lặp lại gửi `TA` lập `cr_form.csv` và `guideline_v1.md`

Phân bố toàn bộ **132 dòng audit** Vòng 1 theo mã lỗi:

| Mã lỗi | Số dòng | Tỷ lệ (%) | Nhận xét nguyên nhân lặp lại |
| --- | ---: | ---: | --- |
| `E8` · Sai che khuất | 63 | 47,7% | Chiếm gần một nửa tổng lỗi: dễ quên bật `occluded=1` khi lan can/cây/xe khác chắn bánh, và bị reset về `0` khi đẩy CSV sang task mới. |
| `E5` · Thiếu vật | 29 | 22,0% | Sót nhiều `Cyclist`/`Pedestrian` ở tầm gần và xe sau tán cây ở tầm 30–50 m; xuất hiện một số hộp thêm ngoài 50 m. |
| `E6` · Hộp ma | 12 | 9,1% | Gán nhầm `Cyclist` cho xe máy dựng không người lái và hộp ít/không có điểm LiDAR. |
| `E4` · Sai lớp | 9 | 6,8% | Nhầm `Car` ↔ `Truck` với xe bán tải/van chở hàng thùng kín. |
| `E1` · Sai hướng | 7 | 5,3% | Ngược đầu 180° trên `Cyclist` và xe ở xa thiếu kiểm camera. |
| `E2` · Sai đáy | 7 | 5,3% | Đáy hộp PointPillars lơ lửng hoặc lệch nền > 0,30 m chưa hạ ở Side. |
| `E3` · Sai kích thước | 5 | 3,8% | Hộp cắt thân xe hoặc vượt ngưỡng Bảng 4.3 (đặc biệt van/xe tải nhẹ). |

**4 đề xuất đổi quy tắc đề nghị `TA` đưa vào `cr_form.csv` và `guideline_v1.md`:**
1. **Quy tắc `E8` (Che khuất):** Bổ sung checklist bắt buộc kiểm `occluded=1` khi dải phân cách/cây/xe khác che bánh hoặc thân dưới trên camera; khi kiểm chéo bằng snapshot CSV, không dùng công cụ làm mất `occluded`.
2. **Quy tắc `E6` (Xe máy dựng):** Làm rõ trong `[R-03043-02]`/`[R-03043-05]`: xe hai bánh dựng lề đường không có người ngồi trên yên hoặc không có người dắt **không gán** `Cyclist` hay `Pedestrian`.
3. **Quy tắc `E5` & Ranh giới 50 m:** Chốt ngưỡng cứng `≤ 50 m` (không thêm hộp mới ngoài 50 m) và bắt buộc đối chiếu camera ở các cụm điểm bị tán cây che trước khi xóa hoặc bỏ qua.
4. **Cổng QC bắt buộc ở Vòng 2:** Trước khi chuyền máy sau mỗi lượt, tác giả và K1 phải chạy `ket-qua/checks.py` để chặn sớm lỗi `E2` (đáy), `E3` (kích thước), `E6` (hộp ít điểm) và ranh giới `50 m`.
