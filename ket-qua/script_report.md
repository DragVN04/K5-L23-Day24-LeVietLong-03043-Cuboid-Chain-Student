# Báo cáo Sprint Script & Đánh giá Cờ QC · Vòng 1 & Vòng 2 (T4–T6)

- **Phụ trách:** Phạm Tiến Phát (`2A202603063` · `TB`)
- **Tệp script kiểm tra:** [`ket-qua/checks.py`](checks.py)
- **Tài liệu & dữ liệu đối chiếu:**
  - Vòng 1: [`ket-qua/script_eval_r1.json`](script_eval_r1.json), [`ket-qua/flags_eval_r1.csv`](flags_eval_r1.csv), [`ket-qua/audit_log_r1.csv`](audit_log_r1.csv)
  - Vòng 2: [`ket-qua/script_eval_r2.json`](script_eval_r2.json), [`ket-qua/flags_eval_r2.csv`](flags_eval_r2.csv), [`ket-qua/audit_log_r2.csv`](audit_log_r2.csv)

---

## 1. Phạm vi và 8 luật trong `ket-qua/checks.py`

Script đọc từng snapshot CSV (lọc các hộp trong phạm vi `hypot(x, y) <= 50 m`) cùng đám mây điểm LiDAR `.bin` tương ứng của frame và áp dụng **8 luật** (3 luật starter + 5 luật tích hợp mới, đáp ứng yêu cầu ≥ 6 luật và ≥ 3 luật mới):

| Luật | Nguồn | Mã lỗi | Điều kiện phát cờ |
| --- | --- | --- | --- |
| `R_DAY` | Starter | `E2` | Có ước lượng mặt đất (`ground_z`, phân vị 5% vùng đệm 4 m quanh hộp với ≥ 12 điểm nền) và `|bottom - ground_z| > 0.30 m`. |
| `R_SIZE` | Starter | `E3` | Kích thước `l`, `w`, hoặc `h` nằm ngoài dải `SIZES[class] × [0.85, 1.15]`. |
| `R_PTS` | Starter | `E6` | Số điểm LiDAR nằm trong cuboid `< 5` điểm (cảnh báo hộp ảo hoặc vật thể bị che khuất nặng). |
| `R_OVERLAP` | Mới | `E6` | Hai cuboid lân cận có phần giao theo trục Z (`z_overlap > 0`) và `BEV-IoU > 0.30` (hộp trùng/ảo đè lên nhau). |
| `R_GROUND_GHOST` | Mới | `E6` | Hộp có `≥ 5` điểm và có `ground_z`, nhưng số điểm phi mặt đất (`z > ground_z + 0.25 m`) `< 3` điểm hoặc `< 15%` tổng số điểm trong hộp. |
| `R_YAW_PCA` | Mới | `E1` | Với `Car`, `Truck`, `Bus`, `Cyclist` có `≥ 15` điểm phi mặt đất trong footprint, cụm điểm kéo dài (`λ_max / λ_min ≥ 5.0`, chiều dài chiếu `≥ 0.55 × l`) có góc trục chính 2D PCA lệch `yaw` quá `30°` (theo `mod 180°`). |
| `R_CLASS_SIZE` | Mới | `E4` | Lệch ranh giới phân lớp và kích thước: `Pedestrian` có `max(l, w) ≥ 1.2 m`; `Cyclist` có `max(l, w) ≤ 1.0 m`; `Car` có `l ≥ 5.6 m` hoặc `h ≥ 2.3 m` hoặc (`l ≤ 3.0 m` và `w ≤ 1.4 m`). |
| `R_CENTER_SHIFT` | Mới | `E7` | Hộp có `≥ 5` điểm phi mặt đất, đồng thời có `≥ 10` điểm phi mặt đất nằm trong dải ngoài biên (`+0.15 m` đến `+0.65 m`, loại trừ hộp lân cận) trong khi vùng `35%` ở phía đối diện trong hộp chỉ có `≤ 1` điểm. |

---

## 2. Kết quả đo Vòng 1 (`scripts/script_eval.py`)

Evaluation chạy trên toàn bộ **6 snapshot trước sửa** của cả L1–L3: `r1_L1_T.csv`, `r1_L1_K1.csv`, `r1_L2_T.csv`, `r1_L2_K1.csv`, `r1_L3_T.csv`, `r1_L3_K1.csv`.

### 2.1 Tổng hợp chung

- **Tổng nhật ký audit vòng 1:** `132` dòng (`audit_so_duoc = 103`, `audit_ngoai_mau = {"E5": 29}`). Toàn bộ `29` dòng `E5` (bỏ sót vật thể) không có hộp tương ứng trong snapshot trước sửa nên không thuộc mẫu kiểm tra theo hộp của script.
- **Tổng số cờ và khớp:** `co = 37`, `khop = 15`.
- **Recall tổng:** `15 / 103 = 0.146` (`14.6%`).
  - Lý do recall tổng thấp: trong `103` dòng audit so được, có tới `63 / 103` (`61.2%`) là lỗi `E8` (`occluded`) đòi hỏi chiếu camera kiểm tra độ che khuất — ngoài phạm vi script LiDAR thuần hình học. Nếu chỉ xét 4 mã lỗi mà script có luật phủ trực tiếp trên Vòng 1 (`E2 + E3 + E4 + E6` = `7 + 5 + 9 + 12 = 33` dòng), recall đạt **`15 / 33 = 45.5%`** (riêng `E2` đạt `7/7 = 100.0%`, `E3` đạt `4/5 = 80.0%`).
- **Precision tối thiểu (`precision_toi_thieu`):** `15 / 37 = 0.405` (`40.5%`).
  - Vì sao con số `0.405` là **cận dưới**:
    1. Trong `22` cờ có `khop_audit = 0`, có **`5` cờ trên `r1_L3_T.csv`** (`s02f22 #5799 E2`, `s02f22 #5804 E2`, `s03f06 #5957 E4`, `s05f22 #5961 E3`, `s05f22 #5962 E3`) thực chất là **lỗi thật** đã tồn tại từ lượt `T` nhưng được phát hiện và ghi audit ở lượt `K2` (`luot = 3`, gắn với `r1_L3_K1.csv`). Do khớp đúng `snapshot`, `script_eval.py` tính `khop_audit = 1` ở `r1_L3_K1.csv` và `0` ở `r1_L3_T.csv`.
    2. Ngoài ra có **`3` cờ đồng phát hiện chéo mã lỗi** trên hộp thực sự lỗi: `r1_L2_K1.csv · s03f14 #6061` bị `R_DAY/E2` bắt cùng lúc với `R_PTS/E6` (hộp chìm dưới đất, audit ghi `E6`); `r1_L1_T.csv · s03f22 #5481` bị `R_SIZE/E3` bắt cùng `R_CLASS_SIZE/E4` (audit ghi `E4`); `r1_L2_K1.csv · s04f22 #6068` bị `R_CLASS_SIZE/E4` bắt cùng `R_SIZE/E3` (audit ghi `E3`).
    3. Nếu tính thêm `5` cờ lỗi thật trên `r1_L3_T.csv` và `1` cờ `R_DAY` trên hộp lỗi `#6061`, ít nhất `21 / 37` (`56.8%`) số cờ (hoặc `23 / 37 = 62.2%` nếu tính cả hai cờ chéo mã `#5481`, `#6068`) trỏ vào các hộp thực sự có lỗi.

### 2.2 Theo mã lỗi (`theo_ma_loi`)

| Mã lỗi | Số dòng audit (`audit_so_duoc`) | Số cờ (`co`) | Số khớp (`khop`) | Recall (`khop / audit`) | Precision tối thiểu (`khop / co`) | Ghi chú |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `E1` | 7 | 0 | 0 | `0.000` (`0/7`) | `null` (`0/0`) | Tất cả `7/7` ca `E1` vòng 1 là ngược đầu `180°`; `R_YAW_PCA` đối xứng `mod 180°` nên không phát cờ (`mẫu số = 0`). |
| `E2` | 7 | 20 | 7 | `1.000` (`7/7`) | `0.350` (`7/20`) | Bắt toàn bộ `7/7` ca `E2` trong audit; nhiều cờ dư do lề/bụi cây kéo `ground_z` và 2 ca lặp ở `r1_L3_T`. |
| `E3` | 5 | 9 | 4 | `0.800` (`4/5`) | `0.444` (`4/9`) | Có `2` cờ là lỗi thật ở `r1_L3_T` (`#5961`, `#5962`) và `1` cờ chéo mã trên `#5481`. |
| `E4` | 9 | 5 | 3 | `0.333` (`3/9`) | `0.600` (`3/5`) | `R_CLASS_SIZE` bắt `3` ca `E4` (`#5481`, `#5957`, `#6063`), `1` ca lặp ở `r1_L3_T` (`#5957`), `1` ca chéo mã (`#6068`). |
| `E6` | 12 | 1 | 1 | `0.083` (`1/12`) | `1.000` (`1/1`) | `R_PTS` bắt chính xác hộp ảo dưới mặt đất `#6061`; các ca `E6` còn lại vẫn chứa ≥ 5 điểm nhiễu nền/thực thể. |
| `E7` | 0 | 2 | 0 | `null` (`0/0`) | `0.000` (`0/2`) | Không có dòng audit `E7` nào ở vòng 1 (`mẫu số = 0`), nên recall trả về `null`. |
| `E8` | 63 | 0 | 0 | `0.000` (`0/63`) | `null` (`0/0`) | Chưa có luật camera phát hiện `occluded` (`mẫu số = 0`), nên precision trả về `null`. |
| `E5` | *(29 ngoài mẫu)* | — | — | — | — | Không có hộp trong snapshot trước sửa để chạy luật (`audit_ngoai_mau`). |

### 2.3 Theo luật (`theo_luat`)

`script_eval.py` chỉ liệt kê trong `theo_luat` các luật có phát sinh ít nhất 1 cờ (`co > 0`). Bảng dưới tổng hợp đầy đủ cả 8 luật của `ket-qua/checks.py`:

| Luật | Mã lỗi | Số cờ (`co`) | Số khớp (`khop`) | Precision tối thiểu (`khop / co`) | Trạng thái trên Vòng 1 |
| --- | --- | ---: | ---: | --- | --- |
| `R_PTS` | `E6` | 1 | 1 | `1.000` (`1/1`) | Đã chạy & khớp thật |
| `R_CLASS_SIZE` *(mới)* | `E4` | 5 | 3 | `0.600` (`3/5`) | Đã chạy & khớp thật |
| `R_SIZE` | `E3` | 9 | 4 | `0.444` (`4/9`) | Đã chạy & khớp thật |
| `R_DAY` | `E2` | 20 | 7 | `0.350` (`7/20`) | Đã chạy & khớp thật |
| `R_CENTER_SHIFT` *(mới)* | `E7` | 2 | 0 | `0.000` (`0/2`) | Phát `2` cờ giả trên `#5778` (`r1_L3_T`, `r1_L3_K1`) |
| `R_OVERLAP` *(mới)* | `E6` | 0 | 0 | `null` (`0/0`) | Không phát cờ trên Vòng 1 (minh họa ở Mục 4) |
| `R_GROUND_GHOST` *(mới)* | `E6` | 0 | 0 | `null` (`0/0`) | Không phát cờ trên Vòng 1 (minh họa ở Mục 4) |
| `R_YAW_PCA` *(mới)* | `E1` | 0 | 0 | `null` (`0/0`) | Không phát cờ trên Vòng 1 vì mọi ca `E1` là ngược `180°` (minh họa ở Mục 4) |

---

## 3. Minh họa từ dữ liệu thật (kiểm tra bằng `scripts/bev_viz.py`)

Toàn bộ các cờ chưa khớp và cờ tiêu biểu đã được mở bằng `scripts/bev_viz.py` trên đúng snapshot (không chèn ảnh vào hồ sơ public theo quy định).

### 3.1 Cờ đúng tiêu biểu (3 ví dụ)

1. **`r1_L2_K1.csv` · `s03f14` · `#6061` (`R_PTS` / `E6`, `khop_audit = 1`; đồng thời `R_DAY` / `E2`):** Hộp `Car` (`l=3.98, w=1.75, h=1.39 m`) nằm hoàn toàn dưới mặt đất ở `z ∈ [-3.45, -2.06] m` (`ground_z = -2.14 m`) và chứa `0` điểm LiDAR bên trong trong khi cụm điểm xe thật nằm phía trên. Luật `R_PTS` bắt chính xác `1/1`.
2. **`r1_L1_T.csv` · `s03f22` · `#5481` và `r1_L3_K1.csv` · `s03f06` · `#5957` (`R_CLASS_SIZE` / `E4`, `khop_audit = 1`):** Trên góc nhìn BEV và side kết hợp ảnh đối chiếu, cả hai đều là xe tải thùng/van giao hàng có chiều cao lớn (`h = 2.61 m` với `#5481` và `h = 2.41 m` với `#5957`) nhưng bị gán nhầm lớp `Car`. Luật mới `R_CLASS_SIZE` (`h >= 2.3 m` hoặc `l >= 5.6 m`) phát hiện đúng cả hai ca `E4`.
3. **`r1_L3_K1.csv` · `s02f22` · `#5799` (`R_DAY` / `E2`, `khop_audit = 1` ở lượt 3; đã báo cờ sớm trên `r1_L3_T.csv`):** Góc nhìn side cho thấy hộp `Car` có `bottom = -1.55 m` bị treo cao `+0.43 m` phía trên mặt đường (`ground_z = -1.98 m`). Việc cờ đã bật từ `r1_L3_T.csv` cho thấy cổng QC ở Vòng 2 có thể chặn sớm loại lỗi này trước khi qua K1.

### 3.2 Cờ nhầm tiêu biểu (2 ví dụ)

1. **`r1_L1_T.csv` & `r1_L1_K1.csv` · `s03f22` · `#5452` (`R_DAY` / `E2`, `khop_audit = 0`):** Góc nhìn side cho thấy đáy hộp (`bottom = -1.73 m`) đặt khít phần bánh xe tiếp xúc mặt đường (`387` điểm trong hộp). Tuy nhiên cụm cây/lề đường nâng cao xung quanh khiến `ground_z` (phân vị 5% trong vòng đệm 4 m) bị kéo lên `-1.28 m` (`dz = -0.45 m`), vượt ngưỡng `0.30 m`. Đây cũng là nguyên nhân chung của các cờ nhầm `R_DAY` khác như `#5486`, `#5945`, `#5956`.
2. **`r1_L3_T.csv` & `r1_L3_K1.csv` · `s01f22` · `#5778` (`R_CENTER_SHIFT` / `E7`, `khop_audit = 0`):** Hộp `Car` (`l=4.68, w=1.83, h=1.68 m`, `140` điểm) ôm đúng thân SUV đang đỗ; do góc quét LiDAR chỉ thu được mặt sau kèm phần lốp dự phòng nhô ở đuôi trong khi phần đầu xe bị che khuất hoàn toàn (trống điểm ở vùng đối diện `+u`), `R_CENTER_SHIFT` nhận nhầm cụm điểm đuôi xe/lốp dự phòng ở dải ngoài `-u` thành lệch tâm `E7`.

---

## 4. Ca tự tạo minh họa các luật mới (tách riêng khỏi số liệu thật)

Để kiểm chứng các luật chưa phát cờ trên dữ liệu Vòng 1 (`R_OVERLAP`, `R_GROUND_GHOST`, `R_YAW_PCA`) cùng toàn bộ 8 luật, một bộ dữ liệu tổng hợp tách biệt gồm `12` hộp trên frame `s01f00` (`ground_z = -1.70 m`) được tạo và kiểm thử qua `checks.py`, `script_eval.py` và `bev_viz.py`:

- **Kết quả kiểm thử tổng hợp:** `3` hộp chuẩn (`#1–#3`: `Car`, `Pedestrian`, `Cyclist`) không phát cờ (`0/3`); `9` hộp lỗi tổng hợp (`#4–#12`) phát đúng `9/9` cờ tương ứng (`recall = 9/9 = 1.000`, `precision_toi_thieu = 9/9 = 1.000`, phủ đủ `8/8` luật).
- **Minh họa 5 luật mới trên ca tự tạo:**
  - **`R_OVERLAP` (`E6`) — hộp `#7` và `#8`:** Hai `Car` kích thước `4.4 × 1.9 × 1.5 m` đặt sát nhau tại `(0.0, 10.0, -0.95)` và `(0.5, 10.2, -0.95)` (`BEV-IoU > 0.30`, `z_overlap > 0`), cả hai bị gắn cờ `E6`.
  - **`R_GROUND_GHOST` (`E6`) — hộp `#9`:** Hộp `Car` đặt trên vùng `16` điểm tại `z = -1.65 m` (`≤ ground_z + 0.25 m`, tức `0/16` điểm phi mặt đất) → vượt ngưỡng `>= 5` điểm của `R_PTS` nhưng bị `R_GROUND_GHOST` gắn cờ `E6`.
  - **`R_YAW_PCA` (`E1`) — hộp `#10`:** Hộp `Car` (`yaw = 0°`) chứa `25` điểm phi mặt đất xếp dọc đường thẳng nghiêng `45°` → tỷ số trị riêng `λ_max / λ_min >= 5.0`, lệch góc PCA `45° > 30°`, gắn cờ `E1`.
  - **`R_CLASS_SIZE` (`E4`) — hộp `#11`:** Hộp `Car` kích thước `(5.8, 2.0, 1.8) m` vẫn nằm trong dải nới `±15%` của `R_SIZE` (`5.3 × 1.15 = 6.095 m`), nhưng vi phạm ngưỡng `l >= 5.6 m` của `Car` nên chỉ `R_CLASS_SIZE` phát cờ `E4`.
  - **`R_CENTER_SHIFT` (`E7`) — hộp `#12`:** Hộp `Car` dài `4.4 m` có `16` điểm ở dải ngoài `-u` (`[-2.65, -2.35] m`) và cụm điểm lệch về `-u`, trong khi dải đối diện `35%` ở phía `+u` trống `0` điểm → gắn cờ `E7`.

---

## 5. Lỗi lặp đề xuất CR cho TA (T5) & Cổng QC Vòng 2 (T6)

### 5.1 Tóm tắt lỗi lặp Vòng 1 gửi TA (`cr_form.csv` & `guideline_v1.md`)

Từ `132` dòng của `audit_log_r1.csv`:
- **`E8` (`63/132 = 47.7%`):** Nguồn sai nhiều nhất nhưng chưa thống nhất ngưỡng đánh dấu `occluded = 1` khi bị hàng rào, bụi cây hoặc xe khác che một phần → cần bổ sung ngưỡng định lượng rõ trong `[R-03043-01]`.
- **`E5` (`29/132 = 22.0%`):** Bỏ sót vật thể (đặc biệt là `Pedestrian`/`Cyclist` trên vỉa hè và xe bị che một phần ở cự ly 30–50 m) → bổ sung quy trình quét bắt buộc trước khi lưu frame ở `[R-03043-02]`.
- **`E6` (`12/132 = 9.1%`) và `E4` (`9/132 = 6.8%`):** Hộp ảo hoặc gán nhầm xe van/xe tải nhỏ vào `Car` → thống nhất tiêu chí phân biệt `Car` vs `Truck` (`h ≥ 2.3 m` hoặc `l ≥ 5.6 m` hoặc thùng hàng kín) ở `[R-03043-05]`, đồng bộ với luật `R_CLASS_SIZE`.
- **`E1` (`7/132 = 5.3%`, đều là ngược `180°`) và `E2` (`7/132 = 5.3%`, sai đáy):** Cần quy tắc đối chiếu đầu/đuôi xe bằng đèn trên camera (`[R-03043-03]`) và bắt buộc chạy `checks.py` trước khi bàn giao (`[R-03043-04]`).

### 5.2 Quy trình cổng QC Vòng 2 cho cả nhóm (T6)

Trước khi chuyền mỗi snapshot `r2_L<n>_<vai>.csv` sang lượt kế tiếp, người làm chạy bắt buộc:

```powershell
py -3.12 ket-qua/checks.py ket-qua/snapshots/r2_L<n>_<vai>.csv --data-vf <DATA_VF> --out local/flags_r2_L<n>_<vai>.csv
```

1. Kiểm tra từng cờ xuất ra (mở trực tiếp trong CVAT hoặc `scripts/bev_viz.py`).
2. Nếu là lỗi thật (`R_DAY` treo/lún đáy không do lề đường, `R_SIZE`, `R_CLASS_SIZE`, `R_OVERLAP`, `R_GROUND_GHOST`, `R_YAW_PCA`, `R_CENTER_SHIFT` lệch thật): sửa ngay trên CVAT trước khi xuất snapshot chốt.
3. Nếu xác minh là cờ nhầm (ví dụ `R_DAY` bị bụi cây/lề đường kéo `ground_z`, `R_CENTER_SHIFT` do che khuất một mặt, `R_PTS` trên vật thể thật bị che khuất nặng): giữ nguyên hộp và ghi rõ lý do cùng số cờ còn lại; ở lượt kiểm điền `co_bi_script_co` trong `audit_log_r2.csv`.

---

## 6. Kết quả đo lại Vòng 2 (`--round 2`)

Evaluation chạy với `scripts/script_eval.py --round 2` trên [`ket-qua/schedule_r2.csv`](schedule_r2.csv) và [`ket-qua/audit_log_r2.csv`](audit_log_r2.csv) cho toàn bộ **6 snapshot trước sửa** Vòng 2: `r2_L1_T.csv`, `r2_L1_K1.csv`, `r2_L2_T.csv`, `r2_L2_K1.csv`, `r2_L3_T.csv`, `r2_L3_K1.csv` (toàn bộ 10 cờ Vòng 2 đã được mở đối chiếu qua `scripts/bev_viz.py` trên đúng snapshot).

### 6.1 Tổng hợp Vòng 2 và so sánh Vòng 1 → Vòng 2

| Chỉ số | Vòng 1 | Vòng 2 | Biến động |
| --- | ---: | ---: | --- |
| Tổng dòng audit (`audit_log`) | 132 | 32 | −75.8% (`132 → 32`) |
| Số dòng so được (`audit_so_duoc`) | 103 | 28 | −72.8% (`103 → 28`) |
| Ngoài mẫu (`audit_ngoai_mau`: `E5`) | 29 | 4 | −86.2% (`29 → 4`) |
| Số cờ script phát (`co`) | 37 | 10 | −73.0% (`37 → 10`; riêng `L2` = `0` cờ) |
| Số cờ khớp audit (`khop`) | 15 | 0 | `15 → 0` (toàn bộ lỗi hình học thuộc script đã xử lý trước khi chuyền) |
| Recall tổng (`khop / audit_so_duoc`) | `0.146` (`15/103`) | `0.000` (`0/28`) | — |
| Precision tối thiểu (`khop / co`) | `0.405` (`15/37`) | `0.000` (`0/10`) | — |
| Dòng audit có cờ script (`co_bi_script_co = co`) | — | `0/32` | `32/32` dòng còn lại đều `khong` (`E8=24`, `E5=4`, `E6=2`, `E1=1`, `E4=1`) |

**Giải thích tại sao `recall = 0/28 = 0.000` và `precision_toi_thieu = 0/10 = 0.000` ở Vòng 2 sau khi bật cổng QC (`ĐX-04`):**
1. Khi áp dụng bắt buộc `ket-qua/checks.py` trước khi chuyền ở lượt `T` và `K1`, toàn bộ lỗi thật thuộc vùng phủ trực tiếp của script ở Vòng 1 (`E2`: `7 → 0` dòng; `E3`: `5 → 0` dòng; ca `R_CLASS_SIZE` trên `s04f22 #6068`) đã được tác giả xử lý dứt điểm trước khi xuất snapshot bàn giao, nên không còn lọt vào `audit_log_r2.csv`.
2. Toàn bộ **`10 / 10` cờ** xuất hiện trên 6 snapshot trước sửa Vòng 2 thực chất chỉ là **`5` ca cờ nhầm đã xác minh từ Vòng 1** lặp lại ở cả bản `_T` và `_K1` (riêng `L2` không còn cờ nào ở cả `_T` và `_K1`):
   - `L1` (`4` cờ `R_DAY`): `s03f22 #6107` (`_T`) / `#7286` (`_K1`) (`bottom = -1.728 m`, `ground_z = -1.275 m`, `dz = -0.452 m`); `s05f38 #6145` (`_T`) / `#7326` (`_K1`) (`bottom = -1.923 m`, `ground_z = -1.179 m`, `dz = -0.745 m`) — đều bị bụi cây/hàng rào kéo `ground_z` lên cao.
   - `L3` (`6` cờ): `s01f22 #7332` (`_T` và `_K1`, `R_CENTER_SHIFT` giả do lốp dự phòng đuôi xe, nửa trước bị che); `s01f22 #7334` (`_T` và `_K1`, `R_DAY` giả do bụi cây dải phân cách); `s03f06 #7365` (`_T` và `_K1`, `R_DAY` giả do lề/xe cạnh bên kéo `ground_z = -1.564 m` trong khi đáy hộp `-1.941 m` khớp mặt đường).
3. Trong `28` dòng `audit_so_duoc` còn tồn tại ở Vòng 2 (`co_bi_script_co = khong`), `24 / 28` (`85.7%`) là lỗi `E8` (cần ảnh camera), `2 / 28` là `E6` trên cụm điểm đơn lẻ (`#6015`, `#7372`), `1 / 28` là `E1` ngược đầu `180°` trên `Cyclist` (`#7346`, ngoài khả năng `mod 180°` của `R_YAW_PCA`), và `1 / 28` là `E4` trên xe chuyên dụng Huyết học (`#7315`, kích thước `4.98 × 2.24 × 2.14 m` nằm dưới ngưỡng `l >= 5.6 m` / `h >= 2.3 m` của `R_CLASS_SIZE`).

### 6.2 Theo mã lỗi Vòng 2 (`theo_ma_loi`)

| Mã lỗi | Số dòng audit (`audit_so_duoc`) | Số cờ (`co`) | Số khớp (`khop`) | Recall (`khop / audit`) | Precision tối thiểu (`khop / co`) | Ghi chú Vòng 2 |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `E1` | 1 | 0 | 0 | `0.000` (`0/1`) | `null` (`0/0`) | Ca duy nhất (`#7346`) là ngược đầu `180°`, nằm ngoài giới hạn `mod 180°` của `R_YAW_PCA` (`mẫu số = 0`). |
| `E2` | 0 | 8 | 0 | `null` (`0/0`) | `0.000` (`0/8`) | Không còn lỗi thật `E2` trong `audit_log_r2.csv` (`mẫu số = 0`), toàn bộ 8 cờ là 4 ca cờ nhầm đã xác minh lặp ở `_T`/`_K1`. |
| `E3` | 0 | 0 | 0 | `null` (`0/0`) | `null` (`0/0`) | Không phát sinh cả lỗi audit lẫn cờ script (`mẫu số = 0`); `script_eval.py` không ghi mục `co = 0, audit = 0` vào JSON. |
| `E4` | 1 | 0 | 0 | `0.000` (`0/1`) | `null` (`0/0`) | Ca duy nhất (`#7315`, `4.98×2.24×2.14 m`) dưới ngưỡng kích thước `R_CLASS_SIZE` (`mẫu số = 0`). |
| `E6` | 2 | 0 | 0 | `0.000` (`0/2`) | `null` (`0/0`) | Hai hộp ảo `#6015` (17 điểm) và `#7372` (5 điểm phi mặt đất) không chạm ngưỡng `< 5` điểm hay `R_GROUND_GHOST` (`mẫu số = 0`). |
| `E7` | 0 | 2 | 0 | `null` (`0/0`) | `0.000` (`0/2`) | Không có dòng audit `E7` ở Vòng 2 (`mẫu số = 0`), 2 cờ là cờ nhầm lặp trên `#7332`. |
| `E8` | 24 | 0 | 0 | `0.000` (`0/24`) | `null` (`0/0`) | Chiếm `24/28` (`85.7%`) dòng so được; chưa có luật camera nên không phát cờ (`mẫu số = 0`). |
| `E5` | *(4 ngoài mẫu)* | — | — | — | — | Giảm mạnh từ `29` xuống `4` ca thiếu vật (không có hộp sẵn để script gắn cờ). |

### 6.3 Theo luật Vòng 2 (`theo_luat`)

| Luật | Mã lỗi | Số cờ (`co`) | Số khớp (`khop`) | Precision tối thiểu (`khop / co`) | So với Vòng 1 |
| --- | --- | ---: | ---: | --- | --- |
| `R_DAY` | `E2` | 8 | 0 | `0.000` (`0/8`) | Giảm `20 → 8` cờ (`−60.0%`); `7` lỗi thật đã được dọn trước khi chuyền, chỉ còn 4 ca cờ nhầm lặp lại. |
| `R_CENTER_SHIFT` *(mới)* | `E7` | 2 | 0 | `0.000` (`0/2`) | Giữ nguyên 1 ca cờ nhầm lặp trên `#7332` (`r2_L3_T`, `r2_L3_K1`). |
| `R_SIZE` | `E3` | 0 | 0 | `null` (`0/0`) | Giảm `9 → 0` cờ (`−100%`), lỗi `E3` giảm `5 → 0`. |
| `R_CLASS_SIZE` *(mới)* | `E4` | 0 | 0 | `null` (`0/0`) | Giảm `5 → 0` cờ (`−100%`), các xe van chở hàng/van nóc cao bất thường đã xử lý hết từ trước chuyền. |
| `R_PTS` | `E6` | 0 | 0 | `null` (`0/0`) | Giảm `1 → 0` cờ (`−100%`). |
| `R_OVERLAP` *(mới)* | `E6` | 0 | 0 | `null` (`0/0`) | Không phát sinh hộp trùng `BEV-IoU > 0.30` ở cả hai vòng. |
| `R_GROUND_GHOST` *(mới)* | `E6` | 0 | 0 | `null` (`0/0`) | Không phát sinh hộp chỉ chứa điểm nền ở cả hai vòng. |
| `R_YAW_PCA` *(mới)* | `E1` | 0 | 0 | `null` (`0/0`) | Không phát sinh hộp lệch góc ngoài `mod 180°` (ca `#7346` ngược `180°`). |

### 6.4 Kết luận tổng hợp về Sprint Script & Cổng QC

1. **Cổng QC `checks.py` phát huy tác dụng chặn trước khi chuyền:** Nhóm lỗi thuộc phạm vi phát hiện trực tiếp của script (`E2` + `E3`) giảm từ `12 / 132` (`9.1%`) ở Vòng 1 xuống **`0 / 32` (`0.0%`)** ở Vòng 2; tổng số cờ trên 6 snapshot trước sửa giảm **`73.0%`** (`37 → 10` cờ) và riêng `L2` đạt **`0` cờ**.
2. **Đánh giá hiệu quả từng nhóm luật:** Ba luật phát hiện lỗi thực nhiều nhất khi chưa bật cổng QC ở Vòng 1 là `R_DAY` (`7/7 = 100%` ca `E2`), `R_SIZE` (`4/5 = 80.0%` ca `E3`) và luật mới `R_CLASS_SIZE` (`3/9` ca `E4` + cờ chéo `#6068`). Hai luật gây cờ nhầm lặp lại khi làm cổng QC là `R_DAY` (`13` cờ nhầm R1, `8` cờ nhầm lặp R2 do bụi cây/lề kéo `ground_z`) và `R_CENTER_SHIFT` (`2` cờ nhầm trên `#5778`/`#7332` do che khuất một mặt).
3. **Giới hạn hiện tại của kiểm tra thuần LiDAR:** Sau khi cổng QC dọn sạch lỗi hình học cơ bản, `85.7%` (`24/28`) lỗi so được còn lại là `E8` (`occluded`), cùng `4` ca `E5` ngoài mẫu và `1` ca ngược đầu `180°` (`E1`) — các hạng mục này vẫn bắt buộc đối chiếu ảnh camera ở lượt kiểm và bước nghiệm thu QC5.
