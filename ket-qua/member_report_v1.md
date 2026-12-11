# Báo cáo Cải thiện Vòng 1 → Vòng 2 (v1) · Lab Day 24

- **Mã nhóm:** `2A202603043`
- **Người tổng hợp:** `TC` (Nguyễn Văn Quang)
- **Cơ sở dữ liệu:** `ket-qua/audit_log_r2.csv` (32 dòng: nguồn `T` = 9, `PL` = 15, `K1` = 8), `ket-qua/schedule_r2.csv`, `ket-qua/audit_report_r2.json`, đối chiếu cùng cơ sở với `ket-qua/member_report_v0.md` và `ket-qua/audit_report_r1.json`.
- **Số hộp theo snapshot (Vòng 1 → Vòng 2):**

| Mốc snapshot | `L1` (v1 / v2) | `L2` (v1 / v2) | `L3` (v1 / v2) | Tổng (v1 / v2) | Ghi chú |
| --- | ---: | ---: | ---: | ---: | --- |
| Bản Tác giả (`_T`) | 72 → 79 | 90 → 102 | 81 → 72 | **243 → 253** | Vòng 2 bắt đầu từ bản K2 vòng 1, áp dụng `guideline_v1.md`. |
| Bản K1 (`_K1`) | 72 → 79 | 100 → 101 | 72 → 73 | **244 → 253** | Đổi chỗ cặp K1/K2 theo `schedule_r2.csv`. |
| Bản K2 (`_K2`) | 80 → 80 | 99 → 101 | 72 → 74 | **251 → 255** | Bộ **v1 khóa cho QC5 và Gold**: 255/255 hộp có tâm `≤ 50 m`. |

---

## 1. Thay đổi cặp K1/K2 và bối cảnh quy tắc giữa hai vòng

Theo `ket-qua/schedule.csv` và `ket-qua/schedule_r2.csv`, cả 3 phần việc giữ nguyên tác giả (`T`) và đúng 6 frame ban đầu, đồng thời **đổi chéo hoàn toàn cặp người kiểm K1/K2**:

| Phần việc | Tác giả (`T`) | K1 vòng 1 → K1 vòng 2 | K2 vòng 1 → K2 vòng 2 |
| --- | --- | --- | --- |
| `L1` | `TA` | `TB` → **`TC`** | `TC` → **`TB`** |
| `L2` | `TB` | `TC` → **`TA`** | `TA` → **`TC`** |
| `L3` | `TC` | `TA` → **`TB`** | `TB` → **`TA`** |

**Khác biệt về quy trình và số hộp giải thích kết quả đo:**
- Vòng 2 kế thừa bản K2 vòng 1 (`r1_L<n>_K2.csv`) thay vì bắt đầu từ pre-label thô `r0`, đồng thời áp dụng 4 đề xuất đã duyệt (`ĐX-01`–`ĐX-04`) trong `guideline_v1.md`.
- Cổng QC `ket-qua/checks.py` được chạy bắt buộc trước khi chuyền ở lượt `T` và `K1`: mọi hộp đều đạt bán kính tâm `≤ 50 m` (loại sạch 5 hộp ngoài 50 m ở `L1`), các cờ hình học thực được xử lý hết và chỉ giữ lại các cờ nhầm `R_DAY`/`R_CENTER_SHIFT` có giải trình LiDAR + camera.
- Bảo toàn thuộc tính `occluded` khi chuyển CSV (`ĐX-01`), chấm dứt tình trạng reset `occluded=0` gây hàng loạt lỗi `E8` nguồn `K1` ở Vòng 1.

---

## 2. Bảng mã lỗi Vòng 2 (Tác giả, K1 bỏ lọt và K1 gây thêm)

> **Nguyên tắc đối chiếu (theo Rubric):** Chỉ báo cáo thao tác và số liệu để đánh giá cải thiện quy trình; **không xếp hạng người kiểm**.

### 2.1. Lỗi nguồn `T` theo tác giả (`audit_report_r2.json`, so với Vòng 1)

| Tác giả | Phần việc | Số hộp `_T` | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi `T` (v2) | Lỗi `T`/10 hộp (v1 → v2) | Nguồn `PL`/`K1` còn tồn ở v2 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `TA` | `L1` | 79 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | **2** | 2,92 → **0,25** (−91,4%) | 0 |
| `TB` | `L2` | 102 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** | 2,67 → **0,10** (−96,3%) | `PL`: 8 (`E6=1, E8=7`); `K1` vòng 1 kế thừa: 8 (`E8=8`) |
| `TC` | `L3` | 72 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 3 | **6** | 1,98 → **0,83** (−57,9%) | `PL`: 7 (`E1=1, E6=1, E8=5`) |
| **Tổng** | **L1–L3** | **253** | **0** | **0** | **0** | **1** | **4** | **0** | **0** | **4** | **9** | **2,51 → 0,36 (−85,8%)** | **`PL`: 15; `K1` kế thừa: 8** |

### 2.2. Lỗi còn tồn sau K1 (`loi_con_ton_sau_k1`) và lỗi K1 gây thêm ở Lượt 3

| Vai K1 (v2) | Kiểm phần việc | Số hộp `_K1` | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt (v2) | Bỏ lọt / 10 hộp (v1 → v2) | K1 gây thêm Lượt 3 (v1 → v2) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `TA` | `L2` | 101 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 2,64 → **0,00** | 0 → **0** |
| `TB` | `L3` | 73 | 1 | 0 | 0 | 0 | 2 | 1 | 0 | 7 | **11** | 1,39 → **1,51** | 0 → **0** |
| `TC` | `L1` | 79 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | **2** | 1,00 → **0,25** | 22 → **0** |
| **Tổng** | **L1–L3** | **253** | **1** | **0** | **0** | **1** | **3** | **1** | **0** | **7** | **13** | **1,60 → 0,51 (−67,9%)** | **22 → 0 (−100%)** |

*Ghi chú minh bạch về 8 dòng `luot = 2, nguon_loi = K1` trên `L2`:* Đây là 8 cờ `E8` kế thừa từ thao tác K1 vòng 1 (chưa được bật lại hết ở bản `r2_L2_T.csv`), được `TA` phát hiện và bật lại ở Lượt 2 vòng 2. Tại Lượt 3 vòng 2, **không có lỗi mới nào do K1 gây thêm (`0` lỗi)**.

*Ghi chú cột `co_bi_script_co`:* Cả **32/32 dòng** trong `ket-qua/audit_log_r2.csv` đều có `co_bi_script_co = khong`. Các lỗi hình học/đáy/kích thước thuộc phạm vi script (`E2`, `E3`) giảm về **0/32 dòng** nhờ cổng QC chặn trước khi chuyền; 32 lỗi còn lại chủ yếu là lỗi cần đối chiếu ảnh camera (`E8`: 24/32 = 75,0%, `E5`: 4/32 = 12,5%, `E6`: 2/32 = 6,3%, `E1`: 1/32 = 3,1%, `E4`: 1/32 = 3,1%).

---

## 3. Đo lại mục tiêu cải thiện và tính điểm theo Rubric (7 điểm)

Giữ nguyên định nghĩa, đơn vị (**số lỗi nguồn `T` thuộc nhóm mã lỗi mục tiêu / 10 hộp bản `_T`**) và cơ sở so sánh đã chốt trước Vòng 2 trong `ket-qua/member_report_v0.md`.

Công thức theo `RUBRIC.md`:
$$\text{Tỷ lệ đạt} = \operatorname{clip}\!\left(\frac{\text{số vòng 2} - \text{số vòng 1}}{\text{mục tiêu} - \text{số vòng 1}},\ 0,\ 1\right), \qquad \text{Điểm nhóm} = 7 \times \overline{\text{Tỷ lệ đạt}}$$

| Thành viên | Nhóm lỗi mục tiêu (nguồn `T`) | Số vòng 1 (lỗi / 10 hộp) | Mục tiêu chốt trước v2 | Số vòng 2 (lỗi / 10 hộp) | Phép tính tỷ lệ đạt | Tỷ lệ đạt (giới hạn 0–1) |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| `TA` (`L1`) | `E5 + E8` | `17 / 72` = **2,361** | ≤ **0,50** | `1 / 79` = **0,127** (`E5=1, E8=0`) | `(0,1266 − 2,3611) / (0,50 − 2,3611) = 1,201` | **1,000 (100,0%)** |
| `TB` (`L2`) | `E5 + E6` | `23 / 90` = **2,556** | ≤ **0,50** | `0 / 102` = **0,000** (`E5=0, E6=0`) | `(0,0000 − 2,5556) / (0,50 − 2,5556) = 1,243` | **1,000 (100,0%)** |
| `TC` (`L3`) | `E8 + E6` | `11 / 81` = **1,358** | ≤ **0,25** | `3 / 72` = **0,417** (`E8=3, E6=0`) | `(0,4167 − 1,3580) / (0,25 − 1,3580) = 0,850` | **0,850 (85,0%)** |
| **Trung bình nhóm** | — | — | — | — | `(1,000 + 1,000 + 0,850) / 3 = 0,950` | **95,0% → 6,65 / 7,00 điểm** |

*(Nếu tính theo số đã làm tròn 2 chữ số thập phân cho `TC`: `(0,42 − 1,36) / (0,25 − 1,36) = 0,847`, trung bình nhóm = 94,9%, tương ứng 6,64 / 7,00 điểm).*

---

## 4. Ba kết luận có số liệu

1. **Chất lượng nhãn và mức đạt mục tiêu cải thiện tăng mạnh trên cả 3 thành viên:** Tổng dòng audit giảm **75,8%** (từ **132** xuống **32** dòng), tỷ lệ lỗi nguồn `T` toàn nhóm giảm **85,8%** (từ **2,51** xuống **0,36** lỗi/10 hộp), giúp tỷ lệ đạt mục tiêu trung bình của cả nhóm đạt **95,0%** (`TA` 100%, `TB` 100%, `TC` 85,0%; tương đương **6,65 / 7,00 điểm** cải thiện).
2. **Các đề xuất `ĐX-01`–`ĐX-03` giải quyết đúng nguyên nhân gốc từ Vòng 1:** Việc bảo toàn `occluded` khi chuyển CSV đưa số lỗi K1 gây thêm ở Lượt 3 từ **22 lỗi về 0 lỗi** (−100%); lỗi `E6` nguồn `T` của `TB` và `TC` giảm từ **9 lỗi** (`6 + 3`) xuống **0 lỗi**; đồng thời **255/255 hộp** (100%) trong bộ v1 khóa cho QC5 đều thỏa bán kính `≤ 50 m` (so với 5 hộp vượt 50 m bị loại bỏ ở `L1`).
3. **Cổng QC `checks.py` chặn triệt để nhóm lỗi hình học/đáy nhưng còn dư địa ở nhóm lỗi phụ thuộc camera:** Lỗi `E2` và `E3` trong audit Vòng 2 giảm về **0/32 dòng** (Vòng 1 là 12/132 dòng = 9,1%) và **32/32 dòng** lỗi còn lại đều không nằm trong cờ script (`co_bi_script_co = khong`), tập trung chủ yếu ở `E8` (**24/32 = 75,0%**) và `E5` (**4/32 = 12,5%**) — đây là 2 hạng mục trọng tâm cần quét kỹ bằng camera trong bước nghiệm thu QC5.
