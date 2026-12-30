# DELUTOPIA · Tiến Triển Nhân Vật & Cây Kỹ Năng (Character Progression 0.1.1)

**Phiên bản:** Character Progression 0.1.1 (Đợt 3b · Đã vá Phần A) · **Trạng thái:** `[ĐỀ XUẤT 0.1.1]` *(xây trên nền tự sự `0.2.1` đã khóa và Combat Foundation `0.2.1` đã duyệt có điều kiện; chưa khóa hệ số cân bằng GDD)*  
**Căn cứ trực tiếp:** [Hệ thống Chiến đấu 0.2.1](./DELUTOPIA_He_thong_Chien_dau_0.2.md), [Canon tóm tắt](../04_Tong_hop/UTOPIA_Canon_Tom_tat.md), [Hồ sơ Kael & Lyra](./Character_Arc_1.2_De_xuat/01_Ho_so_Kael_Lyra.md), [Hồ sơ Orin & Seraphine](./Character_Arc_1.2_De_xuat/02_Ho_so_Orin_Seraphine.md) và 7 Scene Outline `0.2`.  
**Phạm vi Đợt 3b (đã vá 7 điểm Phần A):** Thiết lập hoàn chỉnh đường cong `Lv 1–40`, quy tắc tăng trưởng tự động tất định theo từng cấp (`~75%`) + điểm tự phân bổ `AP` (`~25%`, trần `max(1, floor(AP × 40%))`) + hoàn điểm, **bộ kỹ năng nền cứu hộ `0 SP`** tách biệt hoàn toàn với phiên bản nâng cấp SP, **8 nhánh kỹ năng đầy đủ (56 nút · biểu giá `1/3/4/7 SP`, tổng cây `58 SP` > trần `46 SP`)** chứng minh chi phí cơ hội thực giữa build thuần và build lai, xử lý Seraphine gia nhập muộn/rời đội/tử vong, tuyến phụ trợ **Độc lập Ngoại tuyến vs. Kỹ thuật Đồng nhịp (`SP` cá nhân + trần cộng dồn cứng)**, **12 bảng build mẫu kèm phân bổ `AP` số nguyên thực tế**, và **bảng kiểm tra mở kỹ năng đúng thời điểm trên cả 5 trận mẫu Combat Foundation**.

---

## 1. ĐƯỜNG CONG CẤP ĐỘ `LV 1–40`, `EXP`, MỐC `SP` TRƯỚC/SAU CAO TRÀO & CHỐNG GRIND (`[ĐỀ XUẤT 0.1.1]`)

### 1.1. Công thức `EXP` & Nhịp `SP` / `AP` tích lũy (Tách rõ trước & sau cao trào Arc)
- **Công thức `EXP` lên cấp ($L \to L+1$):**
  $$\text{EXP}_{\text{cần}}(L \to L+1) = 100 + 25 \times L + 5 \times L^2$$
- **Ngân sách điểm theo cấp:**
  - **Điểm Kỹ năng (`SP` cá nhân):** Khởi đầu `Lv 1 = 1 SP`, mỗi lần lên cấp nhận **`+1 SP`** (`Lv 2→40 = 39 SP`), cộng **`+1 SP` Mốc Hoàn Thành Arc** sau cao trào Arc I–VI (`6 SP`) → **Trần tối đa ở `Lv 40 = 46 SP`** *(trong khi tổng toàn cây 2 nhánh `46 SP` + 2 tuyến phụ trợ `12 SP` = **`58 SP`** → thiếu `12 SP`, **bắt buộc phải đánh đổi kể cả ở `Lv 40`**)*.
  - **Điểm Chỉ số Tùy Chỉnh (`AP` — ~25% tổng tăng trưởng):** Cấp chẵn (`2, 4, 6…`) nhận **`+2 AP` (+4 Auto)**, cấp lẻ (`3, 5, 7…`) nhận **`+1 AP` (+5 Auto)** → mọi cấp tăng đúng `+6` chỉ số tổng.

| Mốc cấp | `EXP` tích lũy | `EXP` lên cấp kế | `SP` **Trước / Sau** cao trào Arc | Tổng `AP` (`Trần 40%`) | Mốc Arc tương ứng *(Mạch chính · Khám phá đầy đủ)* |
|---:|---:|---:|:---:|---:|---|
| **`Lv 1`** | `0` | `130` | **`1 / 1`** | `0 (0)` | Khởi đầu **Arc I (`VITA`)** |
| **`Lv 2`** | `130` | `170` | **`2 / 2`** | `2 (1)` | Hành lang sơ cấp `VITA` *(kiểm chứng `max(1, floor(2×0.4)) = 1`)* |
| **`Lv 5`** | `800` | `350` | **`5 / 6`** | `6 (2)` | Cao trào **Arc I** (`Ysen Hale`: `Lv 4–5`, trước cao trào `5 SP`, xong Arc I lên `6 SP`) |
| **`Lv 10`** | `3.450` | `850` | **`11 / 12`** | `14 (5)` | Cao trào **Arc II (`LABORA`)** *(`L-S03 Lv 8 = 9 SP` · `Kors Lv 9 = 10 SP` · sau Arc II `12 SP`)* |
| **`Lv 15`** | `9.100` | `1.600` | **`17 / 18`** | `21 (8)` | Cao trào **Arc III (`DOMUS`)** *(`Sân kho Bram`: `Lv 14–15`, xong Arc III `18 SP`)* |
| **`Lv 20`** | `19.000` | `2.600` | **`23 / 24`** | `29 (11)` | Cao trào **Arc IV (`AURUM`)** *(Seraphine vào ở `Lv 17 = 20 SP`; `Corvus Lv 20 = 23 SP`; sau Arc IV `24 SP`)* |
| **`Lv 26`** | `38.250` | `4.130` | **`30 / 31`** | `38 (15)` | Cao trào **Arc V (`SENTINEL`)** *(`ARGUS Lv 22 = 26 SP`; `Thane Lv 26 = 30 SP`; sau Arc V `31 SP`)* |
| **`Lv 30`** | `56.550` | `5.350` | **`35 / 36`** | `44 (17)` | Cao trào **Arc VI (`MNEMOS`)** *(`Solen + The Echo Lv 30 = 35 SP`; sau Arc VI `36 SP`)* |
| **`Lv 35`** | `86.700` | `7.100` | **`41 / 41`** | `51 (20)` | Cao trào **Arc VII (`Trung tâm`)** *(`The Witness` & Buồng Lõi: `Lv 35–38`)* |
| **`Lv 40`** | `126.100` | `—` | **`46 / 46`** | `59 (23)` | Trần tối đa (hoàn tất toàn bộ việc phụ, elite tiền chiến & thách đấu sâu) |

### 1.2. Cơ chế Chống Grind Bắt Buộc & Chống Vượt Cấp Quá Mức
1. **Nguồn `Objective EXP` chủ đạo (`65%–70%` tổng EXP mỗi Arc):** Giải cứu mục tiêu sống, tách sạch bộ phận (`[TÁCH SẠCH]`), đối chứng sự thật và hoàn thành nhiệm vụ phụ (`V-S`, `L-S`, `D-S`, `A-S`, `S-S`, `M-S`) cấp đủ `EXP` để đi thẳng mạch chính mà **không bao giờ bắt buộc chạy vòng cày quái**. Tách sạch / cứu người thưởng `EXP` **ngang hoặc cao hơn `10%`** so với đập phá cưỡng bức.
2. **Hệ số Bù Đuổi (`Catch-up EXP`):** Thành viên thấp hơn cấp chuẩn khu vực từ `3 Lv` trở lên nhận **`+35%` `EXP` chiến đấu**.
3. **Hệ số Giảm Đuôi (`Soft Cap chống Overleveling`):** Vượt cấp chuẩn khu vực `+3 Lv`, `EXP` trận thường giảm còn **`50%`**; vượt `+5 Lv` giảm còn **`10%`**. **`Objective EXP` luôn giữ `100%`**.

---

## 2. TĂNG TRƯỞNG TỰ ĐỘNG TẤT ĐỊNH (~75%), ĐIỂM `AP` (~25%) & HOÀN ĐIỂM (`[ĐỀ XUẤT 0.1.1]`)

### 2.1. Quy tắc Tăng trưởng Tự động Từng cấp (Chu kỳ 4 cấp tất định · Khớp 100% Combat Foundation `0.2.1` §7)
Mọi nhân vật khởi đầu ở **`Lv 1` với tổng 6 chỉ số = `56`**, mỗi cấp tăng đúng **`+6`** (`Auto +4/+5` + `AP +2/+1`) → `Lv 5 = 80`, `Lv 10 = 110`, `Lv 20 = 170`, `Lv 30 = 230`, **`Lv 35 = 260`** *(đã sửa tổng Kael `Lv 35` từ `261 → 260` với `FOC = 49`)*, `Lv 40 = 290`.

- **Quy tắc chu kỳ 4 cấp tự động (`18 điểm Auto / 4 cấp`, lặp theo `L mod 4` từ `Lv 2 → 40`, tổng `175 Auto` + `59 AP` = `234` điểm tăng thêm ở `Lv 40`):**

| Nhân vật | `Lv 1` (`VIT/PWR/AGI/TEC/RES/FOC`) | Cấp `4k+2` (`+4`) | Cấp `4k+3` (`+5`) | Cấp `4k+4` (`+4`) | Cấp `4k+5` (`+5`) | Tổng mỗi `4 Lv` (`+18`) | Auto thuần `Lv 35` *(+ `51 AP` chuẩn = Combat `0.2.1`)* |
|---|---|---|---|---|---|---|---|
| **Kael Ryn** | `12/10/9/7/9/9` | `V·P·A·F` | `V·P·A·R·F` | `V·P·T·F` | `V·P·A·R·F` | `+4/+4/+3/+1/+2/+4` | `46/44/35/15/26/43` *(+`6/2/8/15/14/6` = **`52/46/43/30/40/49 = 260`**)* |
| **Lyra Voss** | `8/6/10/12/11/9` | `A·T·R·F` | `V·A·T·R·F` | `P·A·T·R` | `V·A·T·R·F` | `+2/+1/+4/+4/+4/+3` | `25/14/44/46/45/35` *(+`11/10/2/12/7/9` = **`36/24/46/58/52/44 = 260`**)* |
| **Orin Kade** | `13/13/7/7/8/8` | `V·P·A·F` | `V·P·T·R·F` | `V·P·A·R` | `V·P·T·R·F` | `+4/+4/+2/+2/+3/+3` | `47/47/24/24/33/34` *(+`15/11/5/6/7/7` = **`62/58/29/30/40/41 = 260`**)* |
| **Seraphine Dune** | `7/6/11/11/9/12` | `A·T·R·F` | `V·A·T·R·F` | `P·A·T·F` | `V·A·T·R·F` | `+2/+1/+4/+4/+3/+4` | `24/14/45/45/35/46` *(+`10/13/9/7/8/4` = **`34/27/54/52/43/50 = 260`**)* |

*(Ghi chú: Ký hiệu `V/P/A/T/R/F` tương ứng `+1` vào `VIT/PWR/AGI/TEC/RES/FOC`. Toàn bộ 4 nhân vật đã được kiểm chứng bằng mã Python: tại mọi mốc `Lv 5`, `Lv 20`, `Lv 35`, bộ chỉ số mẫu trong Combat Foundation `0.2.1` §7 đều là kết quả hợp lệ của `Auto tất định + 1 phân bổ AP trung tính` không âm và không vượt trần `AP`!)*

- **Công thức Trần `AP` sửa chuẩn (áp dụng khi `Tổng AP đã nhận ≥ 1`):**
  $$\text{Trần } AP_{\text{1 chỉ số}} = \max\!\big(1,\; \lfloor \text{Tổng } AP \text{ đã nhận} \times 40\% \rfloor\big)$$
  - *Kiểm chứng biên thấp:* Ở `Lv 2` (`2 AP`), `floor(2 × 0.40) = 0` nhưng hàm `max(1, 0) = 1` → người chơi đặt được tối đa `+1` vào 2 chỉ số khác nhau, không bao giờ kẹt trần `0`. Ở `Lv 5` (`6 AP`) trần `2`; `Lv 10` (`14 AP`) trần `5`; `Lv 20` (`29 AP`) trần `11`; `Lv 30` (`44 AP`) trần `17`; `Lv 35` (`51 AP`) trần `20`; `Lv 40` (`59 AP`) trần `23`.

### 2.2. Phương án Hoàn điểm (`Respec`) Hợp Lý Trong Thế Giới Game
- **Miễn phí 100% tại 3 cột mốc chuyển pha lớn:** Đầu **Arc II** (xưởng Orin sau khi Orin vào đội), đầu **Arc IV** (sau khi Seraphine vào đội), và đầu **Arc VI** (phòng chuẩn bị `MNEMOS`).
- **Hoàn điểm bất kỳ lúc nào tại Trạm nghỉ / Xưởng ngoại tuyến:** Tốn **1 Bộ Dụng Cụ Hiệu Chuẩn (`Calibration Kit`)** mua bằng `Cred` nhỏ HOẶC đổi từ linh kiện phụ tùng ngoại tuyến khi `AURUM`/`SENTINEL` phong tỏa (đặc tả giá & nguồn ở Đợt 3c). Hoàn trả trọn `100% AP & SP` đã đầu tư (trừ Bộ Kỹ Năng Nền luôn giữ nguyên).

---

## 3. BỘ KỸ NĂNG NỀN CỨU HỘ & MỤC TIÊU CỐT TRUYỆN (`0 SP` · BẢO TOÀN CHO MỌI BUILD)

Mọi thao tác sống còn của cốt truyện đã khóa ở 7 Arc `0.2` đều nằm trong **Bộ Kỹ Năng Nền miễn phí `0 SP`** — không bao giờ bị mất khi đổi build hay hoàn điểm, luôn mang **`100% Hit` tất định** theo Combat Foundation `0.2.1` §3.2, và **tách biệt rõ khỏi các nút nâng cấp mua bằng `SP` ở Mục 4**:

| Nhân vật | Bộ Kỹ Năng Nền (`0 SP` · Khả dụng từ khi vào đội) | Bảo đảm mục tiêu cốt truyện |
|---|---|---|
| **Kael Ryn** | *Đánh thường*, *Priority Guard* (`+20 TP`), *Che Chắn Cơ Bản* (`20 TP`, `0.65×` chắn đơn), *Tương tác Mục tiêu / Cắt cầu dao tay* (`0 TP → +10 TP`, `100% Hit`). | Che chắn máy tim Nia (Arc I), canh cầu dao tổng & giữ tải thay Kors (Arc II), giữ cửa kho & điều cáng (Arc III), chắn Rin (Arc V), gạt cầu dao cam (Arc VI). |
| **Lyra Voss** | *Đầu Dò Cơ Bản*, *Quét Bộ Phận / Dấu Giờ* (`0 TP → +10 TP`), *Sơ Cứu Ổn Định* (`20 TP`, Heal `80 + TEC×1.8`), *Mỏ Neo Băng Từ* (`20 TP`, giải *Êm dịu* & mở *Tách Âm Vực* `[TÁCH SẠCH]`), *Đối chứng Chứng cứ / Cách ly Tủ* (`0 TP`, `100% Hit`). | Đối chiếu lệnh Thorne (Arc I), cách ly tủ Edda & đọc áp suất (Arc II), giữ nhiệt hầm & giải cứu `The Choir` (Arc III & VI), Tranh luận `1/3–3/3` (Arc VI) và dựng lại chữ "tôi" cho `The Nameless` (Arc VII). |
| **Orin Kade** | *Offline Rig Cơ Bản* (`Piston / Kẹp / Cáp`), *Xả Áp Khớp* (`0 TP → +20 TP`, `JS→0/2`), *Đóng Cầu Dao Tay / Kéo Cáp Cứu Hộ / Rút Chốt Khung* (`0 TP`, `100% Hit`, không nặng), *Chắn Khung Thép / Giữ Nhiệt / Đỡ Móc* (`15–25 TP`, `JS +1`). | Giữ nhiệt & đỡ móc cầu trục `ATLAS` (Arc II), vá ống & kéo người dưới `LEVIATHAN` (Arc III), kéo tấm chắn che Rin (Arc V), xả van phòng máy (Arc VI). |
| **Seraphine Dune** | *Quét Đối Soát*, *Chuyển Nhịp Cơ Bản* (`20 TP`, đẩy đồng đội lên +1 bậc `INIT` không thưởng `Chain`/`TP`), ***Đóng Băng Bảo Lãnh (Cơ bản · `20 TP` · `1 vòng`, `0` sát thương)***, ***Cầu Chuyển Mạch (Cơ bản · `25 TP` · giữ thiết bị dân sự `1 vòng` + lá chắn `15% Max HP`)***. | Luôn xử lý được 3 Trụ Thanh toán Corvus (Arc IV) và hỗ trợ hạ tầng mà không bị ép mua Nhánh B; **phiên bản nâng cấp SP của hai kỹ năng này nằm ở Nhánh B T1 & T2 (§4.5)** (tăng lên `2 vòng`, thêm sát thương kỹ thuật hoặc lá chắn `25%`). |

---

## 4. CẤU TRÚC CÂY KỸ NĂNG & TÁM NHÁNH CHI TIẾT (56 NÚT · BIỂU GIÁ `1/3/4/7 SP`) `[ĐỀ XUẤT 0.1.1]`

### 4.1. Luật Mở Khóa 4 Tầng & Chứng minh Chi Phí Cơ Hội Thực (Tổng cây `58 SP` vs. Trần `46 SP`)
- **Mỗi nhánh có 7 nút thuộc 4 tầng** *(biểu giá vá Phần A `1/3/4/7 SP` → **`23 SP/nhánh`**)*:
  - **Tầng 1 (`1 SP`/nút · 2 nút = `2 SP` · `Lv 1+`, yêu cầu `0 SP` trước đó):** Nền bản sắc (1 Chủ động + 1 Bị động).
  - **Tầng 2 (`3 SP`/nút · 2 nút = `6 SP` · `Lv 8+`, yêu cầu `≥ 2 SP` trong nhánh):** Chuyên sâu chiến thuật + Tương tác dòng trang bị.
  - **Tầng 3 (`4 SP`/nút · 2 nút = `8 SP` · `Lv 18+`, yêu cầu `≥ 8 SP` trong nhánh):** 1 Kỹ năng **Đổi Luật Chiến Đấu** + 1 Kỹ năng nâng cao.
  - **Tầng 4 — Đỉnh Nhánh / Capstone (`7 SP` · 1 nút · `Lv 28+`, yêu cầu `≥ 16 SP` trong nhánh):** Kỹ năng định hình toàn cục *(mỗi nhân vật chỉ kích hoạt **tối đa `1 Đỉnh Nhánh`** tại một thời điểm)*.
- **Tổng chi phí toàn bộ cây của 1 nhân vật:** `23 SP` (Nhánh A) + `23 SP` (Nhánh B) + `6 SP` (Tuyến Độc lập) + `6 SP` (Tuyến Đồng nhịp) = **`58 SP`**, vượt trần **`46 SP` ở `Lv 40` đúng `12 SP`**!

#### Bảng Chứng minh Chi phí Cơ hội Thực: Build Thuần vs. Build Lai theo Mốc Cấp
| Mốc cấp (`SP` Trước / Sau cao trào) | **Build Thuần** *(tập trung Nhánh A)* | **Build Lai** *(đầu tư song song A + B)* | **Chi phí cơ hội & Đánh đổi hữu hình** |
|---|---|---|---|
| **`Lv 10`** (`11 / 12 SP`) | **A-T1–T2 (`8 SP`)** + B-T1 (`2 SP`) = `10 SP` *(dư `1–2 SP`)* | A-T1 (`2`) + **1 nút A-T2 (`3`)** + B-T1 (`2`) + **1 nút B-T2 (`3`)** = `10 SP` | Build Lai **không đủ `16 SP`** để lấy đủ cả 4 nút T2 ở `Lv 10` — phải bỏ 1 nút T2 mỗi nhánh! |
| **`Lv 20`** (`23 / 24 SP`) | **Full A-T1–T3 (`16 SP`)** + B-T1 (`2`) + 1 nút B-T2 (`3`) = `21 SP` *(tích sẵn `2–3 SP` cho T4)* | A-T1–T2 (`8`) + **1 nút A-T3 (`4`)** + B-T1–T2 (`8`) + **1 nút B-T3 (`4`)** = **`24 SP`** *(sau Arc IV)* | Build Lai có **cả 2 kỹ năng Đổi Luật T3**, nhưng **trước Corvus (`23 SP`) chưa mở được nút T3 thứ hai** và phải bỏ sạch nút nâng cao T3 kia! |
| **`Lv 30`** (`35 / 36 SP`) | **Full A + Đỉnh nhánh T4 (`23 SP`)** + B-T1 (`2`) + 1 nút B-T2 (`3`) + Tuyến phụ trợ (`6`) = **`34 SP`** | **A-T1–T3 (`16`) + B-T1–T3 (`16`)** + Tuyến phụ Bậc 1–2 (`3`) = **`35 SP`** *(**`0` Đỉnh nhánh T4!**)* | **Đánh đổi lớn nhất của game:** Build Thuần mở **Đỉnh nhánh T4 ngay `Lv 28`** + trọn 1 tuyến phụ trợ `6 SP`; Build Lai giữ đủ 4 nút T3 (`32 SP`) cần tổng `39 SP` để lấy Đỉnh nhánh T4 đầu tiên → chỉ mở sớm nhất từ **`Lv 33` (`39 SP` sau cao trào Arc VI) nếu bỏ trống hoàn toàn tuyến phụ trợ (`0 SP`)**, hoặc chậm tới **`Lv 35–36` (`41–42 SP`)** nếu đầu tư Bậc 1–2 tuyến phụ trợ! |
| **`Lv 40`** (`46 / 46 SP`) | **Full A (`23`)** + B-T1–T2 (`8`) + 1 nút B-T3 (`4`) + Tuyến chính (`6`) + Tuyến phụ B1–2 (`3`) = `44 SP` *(dư `2`)* | **A-T1–T3 (`16`) + B-T1–T3 (`16`)** + `1` Đỉnh nhánh T4 (`7`) + Tuyến chính (`6`) + B1 tuyến kia (`1`) = **`46/46 SP`** | Kể cả chạm trần `Lv 40`, người chơi **bắt buộc bỏ ít nhất `12 SP`** (1 Đỉnh nhánh `7 SP` + tối thiểu `5 SP` ở nhánh phụ hoặc tuyến phụ trợ còn lại). |

---

### 4.2. Kael Ryn — `Counter-Break` (Nhánh A · `23 SP`) vs. `Anchor Brace` (Nhánh B · `23 SP`)

| Tầng (`SP` · Yêu cầu) | Nhánh A · **`Counter-Break`** *(Phản Công Mở Chốt)* | Nhánh B · **`Anchor Brace`** *(Giữ Tải & Bảo Toàn)* |
|---|---|---|
| **T1 · Chủ động** (`1 SP · Lv 1`) | **Thế Phản Công (`20 TP`):** Đỡ đòn đầu tiên `0.65×` và bật `Reaction` phản công `0.95×` × `(1+FOC×0.01)`, `STB ×1.5` (`BaseSTB 24`), **`[PHI PHÁ HỦY]`**, `+1 Chain`. | **San Tải Đồng Đội (`20 TP`):** Chắn 1 đồng đội cùng/kề vùng; dùng `Reaction` chia đôi đòn nặng thành `0.50×` mỗi người (hoặc hứng đơn `0.65×`), `1 vòng`. |
| **T1 · Bị động** (`1 SP · Lv 1`) | **Đọc Nhịp Trễ *(Bị động)*:** Khi Kael kích *Phản công* thành công, nhận thêm `+10 TP` và tăng `+15%` sát thương cho kỹ năng kế tiếp của chính anh. | **Vai Chịu Áp *(Bị động)*:** Khi ở trạng thái *Priority Guard* hoặc *San Tải*, tăng `+15%` `PDEF` hiệu dụng và miễn nhiễm đẩy lùi vùng. |
| **T2 · Chủ động** (`3 SP · Lv 8`) | **Xung Chấn Mở Khớp (`25 TP`):** Đánh đơn `1.30×`, `BaseSTB 22`, **`[TÁCH SẠCH]`** khi mục tiêu đang *Lộ Chốt* (`Part HP` nguyên vẹn), `+1 Chain` nếu vỡ `STB`. | **Lá Chắn Vách Đôi (`25 TP`):** Che chắn đồng thời toàn bộ đồng đội ở **2 vùng liền kề** trước đòn AoE/quét (giảm `30%` sát thương cho họ, Kael nhận `0.50×`), `1 vòng`. |
| **T2 · Trang bị** (`3 SP · Lv 8`) | **Chốt Chuyển Phản Ứng *(Bị động · `UTOPIA`/Chốt)*:** Khi dùng đồ `UTOPIA` có gắn chốt cơ học dưới *Khóa Xác Thực*, giữ **`85% WpnATK`** (thay vì `75%`) và không bị tắt *Thế Phản Công*. | **Giáp Ngoại Tuyến Cố Định *(Bị động · `Ngoại tuyến`)*:** Khi mặc Khung `Ngoại tuyến` (Khe 2), bỏ hình phạt `-3 AGI` và hồi `5% Max HP` mỗi vòng Kael không bị đẩy lùi. |
| **T3 · Đổi luật** (`4 SP · Lv 18`) | **Phản Đòn Kép Vùng *(Đổi luật · Bị động)*:** *Thế Phản Công* kích hoạt được ngay cả khi địch đánh **bất kỳ đồng đội nào trong cùng vùng**. | **Hấp Thụ Tải Khớp *(Đổi luật · Bị động)*:** Mỗi khi *San Tải Đồng Đội* hoặc *Lá Chắn Vách Đôi* kích hoạt, tự hạ **`-1 Tải Khớp`** của Orin và **`-15% Nhiệt Tụ`** cho đồng đội cùng vùng *(tuân thủ trần §6.2)*. |
| **T3 · Nâng cao** (`4 SP · Lv 18`) | **Mồi Lộ Chốt (`30 TP` · CD `2 vòng`):** Khiêu khích bắt buộc 1 mục tiêu đánh Kael vòng tới + vào sẵn *Thế Phản Công* `1.15×` và áp *Lộ Chốt* tức thì nếu phản công trúng. | **Chốt Giữ Mục Tiêu Sống (`30 TP` · CD `2 vòng`):** Dựng hàng rào bảo hộ quanh 1 mục tiêu sống/hạ tầng (máy tim Nia, Rin, van lạnh): hấp thụ `60%` sát thương nhắm vào mục tiêu trong `2 vòng`. |
| **T4 · Đỉnh nhánh** (`7 SP · Lv 28`) | **Đảo Thế Phán Quyết (`35 TP` · CD `3 vòng`):** *Thế Phản Công* tối thượng — đòn phản công phá thẳng `100% STB` địch thường/elite (hoặc `-60% STB` boss), nạp **`+2 Chain`** (tôn trọng trần `Chain 3`) và cho phép 1 đồng đội tung *Đòn Phối hợp* miễn phí `Chain`. | **Trụ Không Rời Vị Trí (`35 TP` · CD `3 vòng`):** Trong **`2 vòng`**, Kael giữ thế bất động: giảm **`50%`** sát thương lên bản thân & đồng đội được che, miễn nhiễm khống chế, và nâng trần `Reaction` phòng thủ lên **`2 Reaction/vòng`** (chỉ cho San tải/Che chắn). |

---

### 4.3. Lyra Voss — `Circuit Isolate` (Nhánh A · `23 SP`) vs. `Pulse Anchor` (Nhánh B · `23 SP`)

| Tầng (`SP` · Yêu cầu) | Nhánh A · **`Circuit Isolate`** *(Cô Lập Mạch)* | Nhánh B · **`Pulse Anchor`** *(Nhịp Đồng Chứng)* |
|---|---|---|
| **T1 · Chủ động** (`1 SP · Lv 1`) | **Cô Lập Mạch (`20 TP`):** Kỹ thuật `1.35–1.40×`, `BaseSTB 20`, áp **`Lộ Mạch`** (`-25% TDEF`, `2 vòng`) và cộng `+10 TP` nếu trúng máy móc/mạch điện. | **Ổn Định Xung Nhịp (`25 TP`):** Hồi phục đơn mục tiêu `Base 100 + TEC×1.8` và giải sạch `1` trạng thái bất lợi (`Quá Nhiệt`, `Trói Chốt`, `Lộ Mạch`). |
| **T1 · Bị động** (`1 SP · Lv 1`) | **Đọc Sai Lệch Dấu Giờ *(Bị động)*:** Mọi đòn kỹ thuật của Lyra tăng `+10 STB_DMG` và hiển thị vĩnh viễn toàn bộ thanh `Part HP`/`STB` ngay từ V1 không cần quét. | **Băng Từ Phút Thứ Bảy *(Bị động)*:** Đồng đội cùng vùng với Lyra nhận **`+15% StatusRES`** và `+10% TDEF` (nhân đôi trong `DREAM`, vẫn tuân trần `StatusRES 85%`). |
| **T2 · Chủ động** (`3 SP · Lv 8`) | **Đánh Dấu Điểm Ngắt (`20 TP`):** Nâng bộ phận đang *Lộ Chốt* thành **`Điểm Ngắt Đã Khóa Dấu` tồn tại `3 vòng`** (`[TÁCH SẠCH]`, `0` sát thương `Part HP`), `+1 Chain`. | **Sóng Cân Áp Hạ Tầng (`30 TP`):** Hồi phục toàn đội (`Base 70 + TEC×1.4`) và phục hồi `+15%` thanh *Tải Hạ Tầng* (độ kín ống, áp suất dàn lạnh, máy tim). |
| **T2 · Trang bị** (`3 SP · Lv 8`) | **Ngắt Tụ Không Quá Nhiệt *(Bị động · `Tiền chiến`/`UTOPIA`)*:** Giảm thêm `-8% Nhiệt Tụ` mỗi lần xả Tiền chiến của đồng đội được đánh dấu *(tôn trọng trần `-20%` §6.2)*, và giảm `-5 TP` cho kỹ năng Đầu dò `UTOPIA` *(sàn `10 TP`)*. | **Khuếch Đại Ngoại Tuyến *(Bị động · `Ngoại tuyến`)*:** Khi dùng Đầu dò/Phụ kiện `Ngoại tuyến`, toàn bộ hồi phục & giải trạng thái tăng `+20%` hiệu lực và không bị treo dưới *Khóa Xác Thực*. |
| **T3 · Đổi luật** (`4 SP · Lv 18`) | **Cắt Xích Tiếp Viện *(Đổi luật · Bị động)*:** Kẻ địch đang dính *Lộ Mạch* do Lyra áp bị **chặn hoàn toàn gọi chi viện, hồi giáp và chia sẻ buff** trong `2 vòng`. | **Hồi Sinh Cấp Cứu Tức Thời *(Đổi luật · Chủ động · `35 TP` · CD `3 vòng`)*:** Nâng 1 đồng đội gục dậy ở **`50% Max HP` + `20 TP`** **không tốn vật tư**, và cho phép người đó hành động ngay ở cuối vòng hiện tại. |
| **T3 · Nâng cao** (`4 SP · Lv 18`) | **Tách Mạch Sạch (`25 TP`):** Kích hoạt tức thì **`[TÁCH SẠCH]`** trên mục tiêu có *Lộ Chốt* hoặc *Điểm Ngắt Khóa Dấu* (giữ `Part HP` `100%`, `+1 Chain`). | **Mỏ Neo Chống Trôi Biên (`30 TP` · `2 vòng`):** Giải sạch *Êm Dịu Nhân Tạo* & *Mờ Kỹ Năng* cho toàn đội cùng lúc, nâng `+25% TDEF` toàn đội trong `2 vòng` (`100%` hiệu lực tại `DREAM`). |
| **T4 · Đỉnh nhánh** (`7 SP · Lv 28`) | **Đứt Gãy Thời Gian Hệ Thống (`45 TP` · CD `3 vòng`):** Xóa sạch buff hệ thống trên mọi địch, áp *Lộ Mạch* diện rộng (`2 vòng`, `1.50×` Tech DMG) và **đặt lại ngay `1 vòng` hồi chiêu** cho 1 đồng đội chỉ định. | **Trường Đồng Chứng Tuyệt Đối (`45 TP` · CD `4 vòng`):** Trong **`2 vòng`**, toàn đội miễn nhiễm `100%` trạng thái bất lợi, mọi lần hồi phục/cứu hộ tặng thêm `+20 TP`, và mỗi người được **1 lần giữ `1 HP` trước đòn chí tử**. |

---

### 4.4. Orin Kade — `Hydraulic Shatter` (Nhánh A · `23 SP`) vs. `Load Rigging` (Nhánh B · `23 SP`)

| Tầng (`SP` · Yêu cầu) | Nhánh A · **`Hydraulic Shatter`** *(Xung Lực Ép & Phá Giáp)* | Nhánh B · **`Load Rigging`** *(Chia Tải Cơ Khí)* |
|---|---|---|
| **T1 · Chủ động** (`1 SP · Lv 1`) | **Piston Nặng (`25–30 TP` · `JS +1`):** Đòn vật lý `1.50×` (đầu Piston Khe 1), `BaseSTB 22`; tăng thêm `+15%` sát thương lên máy móc/giáp nặng. | **Kẹp Khóa Trục (`20–25 TP` · `JS +1`):** Đòn **`[TÁCH SẠCH / PHI PHÁ HỦY]`** (`0` sát thương `Part HP`, `BaseSTB 24`), áp **`Trói Chốt` (`1 vòng`)** ngăn địch đổi vùng/lao tới. |
| **T1 · Bị động** (`1 SP · Lv 1`) | **Đòn Tựa Khối Lượng *(Bị động)*:** Khi Orin hành động **sau mục tiêu trên thanh `INIT`**, đòn tấn công vật lý nhận **`+15%` sát thương & `+6 STB_DMG`**. | **Chốt Khớp Bền Bỉ *(Bị động)*:** Giảm `-5 TP` cho mọi kỹ năng giữ tải (*Chắn Khung Thép, Giữ Nhiệt, Đỡ Móc, Kẹp Khóa Trục*; sàn `10 TP`) và tăng `+10% Max HP` khi lắp **Kẹp** hoặc **Cáp**. |
| **T2 · Chủ động** (`3 SP · Lv 8`) | **Xả Tụ Xuyên Giáp (`35 TP` · `JS +1` · kích Khe 3 Tiền chiến):** Đòn `1.60–1.65×`, **`35% Xuyên giáp`**, kích hoạt trực tiếp Khe 3 Tiền chiến (`+45% Heat` trừ `TEC`) không tốn lượt đổi vũ khí. | **Cáp Kéo Cứu Hộ (`20 TP` · không tăng `JS`):** Kéo 1 đồng đội/NPC về vùng an toàn kèm lá chắn `15% Max HP`, HOẶC kéo kẻ địch tuyến sau về Tuyến Đầu gây `BaseSTB 20`. |
| **T2 · Trang bị** (`3 SP · Lv 8`) | **Tiện Gioăng Chịu Nhiệt *(Bị động · `Tiền chiến`)*:** Giảm thêm `-10% Nhiệt Tụ` mỗi lần xả Tiền chiến *(tôn trọng trần `-20%` §6.2)*, nâng trần trước `Quá Nhiệt` lên **`110%`** và giảm phản chấn còn `8% HP`. | **Khung Thép Tự Chủ *(Bị động · `Ngoại tuyến`)*:** Khi mặc giáp & tay `Ngoại tuyến`, tăng **`+15% PDEF`**, giảm `50%` tốc độ mòn thiết bị và tăng `+20%` hiệu quả thao tác cơ học môi trường. |
| **T3 · Đổi luật** (`4 SP · Lv 18`) | **Xả Áp Xung Kích *(Đổi luật · Chủ động · `0 TP → +20 TP`)*:** Biến lượt *Xả Áp Khớp* (`JS → 0/2`) thành đòn quét cơ khí `1.05×` đẩy lùi địch 1 vùng và làm nguội thêm `-15% Nhiệt Tụ`. | **Thay Đầu Công Tác Nhanh *(Đổi luật · Bị động · CD `2 vòng`)*:** Mỗi `2 vòng`, Orin đổi đầu công tác Khe 1 (`Piston ↔ Kẹp ↔ Cáp`) **miễn phí ngay đầu lượt** không tốn Hành động Chính. |
| **T3 · Nâng cao** (`4 SP · Lv 18`) | **Ép Vỡ Khớp Một Nhịp (`30 TP` · `JS +1`):** Khi Orin ở chính xác `1/2 Tải Khớp`, đòn kế nhận `+35% STB_DMG`; nếu mục tiêu đang *Lộ Chốt*, tự chuyển thành **`[TÁCH SẠCH]`** giữ `Part HP` nguyên vẹn. | **Chèn Trục Bảo Toàn (`25 TP` · `JS +1` · CD `2 vòng`):** Khóa cứng `1` mục tiêu hạ tầng (ống lạnh, van áp suất, cửa khoang) giúp *Tải Hạ Tầng* **không tụt trong `1 vòng`**, đồng thời bảo vệ bản thân ở `0.65×`. |
| **T4 · Đỉnh nhánh** (`7 SP · Lv 28`) | **Búa Thủy Lực Toàn Phần (`45 TP` · `JS +2` · CD `3 vòng`):** Đòn **`2.10×`, `40% Xuyên giáp`** (`+30%` lên máy móc/elite; có hộp cảnh báo đỏ nếu nhắm người sống/máy nối sinh mệnh), phá thẳng giáp nặng & mở `Stagger`. | **Đòn Bẩy Hai Vai (`35 TP` · CD `3 vòng`):** Trong **`2 vòng`**, các thao tác phòng ngự/giữ tải **không tăng `Tải Khớp`**, đồng đội đánh vào bộ phận địch nhận **`+25% STB_DMG`** và Orin nhận trần **`2 Reaction/vòng`** (chỉ thêm `1` Reaction chắn cho tuyến sau). |

---

### 4.5. Seraphine Dune — `Turn Reallocate` (Nhánh A · `23 SP`) vs. `Contingency Reserve` (Nhánh B · `23 SP`) *(Gia nhập Arc IV)*

*(Lưu ý Phần A #4: Các nút **Đóng Băng Bảo Lãnh Nâng cao** [B-T1] và **Cầu Chuyển Mạch Nâng cao** [B-T2] là bản cường hóa mua bằng `SP`, **tách rõ** với 2 kỹ năng nền miễn phí `0 SP` tại §3 chỉ kéo dài `1 vòng` / `0 DMG` / lá chắn `15%`!)*

| Tầng (`SP` · Yêu cầu) | Nhánh A · **`Turn Reallocate`** *(Đảo Nhịp Đối Soát)* | Nhánh B · **`Contingency Reserve`** *(Cầu Dự Phòng)* |
|---|---|---|
| **T1 · Chủ động** (`1 SP · Lv 1`) | **Tái Phân Bổ Nhịp (`20 TP`):** Nâng cấp *Chuyển Nhịp Cơ Bản* — đẩy 1 đồng đội chưa đi trong vòng (hoặc đầu vòng kế) lên đi **ngay sau Seraphine**, cộng `+10 TP` cho họ và `+1 Chain`. | **Đóng Băng Bảo Lãnh Nâng Cao (`20 TP`):** Nâng cấp bản nền `0 SP` — tăng khóa hồi giáp/buff/chi viện từ `1` lên **`2 vòng`** và gây thêm **`1.10×` Tech DMG (`BaseSTB 16`)**. |
| **T1 · Bị động** (`1 SP · Lv 1`) | **Đòn Bẩy Đối Soát *(Bị động)*:** Đánh trúng mục tiêu đã bị Seraphine quét lộ phụ thuộc hồi `+10 TP` cho người đánh (tối đa 1 lần/vòng/người). | **Quỹ Dự Trữ `TP` *(Bị động)*:** Cuối mỗi vòng, phần `TP` vượt `60` của đồng đội chuyển thành **Lá Chắn Tạm** (`1 TP = 1.5 Shield`, tối đa `15% Max HP`) không mất `TP`. |
| **T2 · Chủ động** (`3 SP · Lv 8`) | **Kiểm Toán Sai Lệch (`25 TP`):** Kỹ thuật `1.30×`, giảm `-20% PDEF` & `-20% TDEF` của đối thủ con người/tập đoàn trong `2 vòng`, nhân đôi hiệu quả đối thoại/đối chứng. | **Cầu Chuyển Mạch Nâng Cao (`25 TP`):** Nâng cấp bản nền `0 SP` — tăng giữ thiết bị dân sự từ `1` lên **`2 vòng`** và nâng lá chắn kỹ thuật từ `15%` lên **`25% Max HP`**. |
| **T2 · Trang bị** (`3 SP · Lv 8`) | **Tối Ưu Giao Thức `UTOPIA` *(Bị động · `UTOPIA`)*:** Khi mặc đồ `UTOPIA`, nhận thêm **`INIT +4`**, giảm thêm `-5 TP` *(cộng dồn tối đa `-10 TP`, sàn `10 TP` theo §6.2)*. | **Vỏ Bọc Chuyển Mạch *(Bị động · Bảo vệ Đội)*:** Khi Seraphine đứng trong đội, đồng đội mặc đồ `UTOPIA` dưới *Khóa Xác Thực* vẫn giữ **`75% WpnATK`** dù không gắn chốt Khe 3 (`90%` nếu có chốt). |
| **T3 · Đổi luật** (`4 SP · Lv 18`) | **Chuỗi Ghi Nợ Nhịp *(Đổi luật · Bị động · CD `3 vòng`)*:** Khi đồng đội vừa được *Tái Phân Bổ Nhịp* tiêu `Chain` (Đòn Phối hợp hoặc Overdrive), hoàn lại ngay **`1 nấc Chain`**. | **Tài Khoản Ký Quỹ Lượt *(Đổi luật · Chủ động · `0 TP → +20 TP` · CD `3 vòng`)*:** Ký gửi Hành động Chính vòng này vào quỹ; vòng kế tung **2 kỹ năng hỗ trợ liên tiếp trong cùng 1 lượt** (không trùng mục tiêu). |
| **T3 · Nâng cao** (`4 SP · Lv 18`) | **Cắt Kênh Chi Viện (`30 TP` · CD `2 vòng`):** Đẩy lùi toàn bộ đối thủ xuống cuối thanh `INIT` vòng hiện tại (`INIT -15`) và giảm `-20%` sát thương đòn báo trước. | **Bảo Hiểm Hạ Tầng (`30 TP` · CD `2 vòng`):** Liên kết 2 đồng đội trong `2 vòng`: nếu một người tụt dưới `30% HP`, tự kích hồi `15% Max HP` + `Guard` tức thời (`0` lượt). |
| **T4 · Đỉnh nhánh** (`7 SP · Lv 28`) | **Tổng Sổ Điều Phối (`40 TP` · CD `3 vòng`):** Đầu vòng kế, người chơi được **sắp xếp tùy ý thứ tự `INIT` của toàn bộ 4 thành viên lên TRƯỚC mọi kẻ địch**, nạp `+1 Chain` và `+15% CRIT` toàn đội. | **Hợp Đồng Đối Ứng Toàn Diện (`45 TP` · CD `4 vòng`):** Trong **`2 vòng`**, giảm **`50%` chi phí `TP`** mọi kỹ năng toàn đội *(vẫn tuân sàn `10 TP` §6.2)*, giữ đồ `UTOPIA` `100%` công suất trước mọi trường khóa sóng, và tự giải `1` trạng thái bất lợi mỗi cuối vòng. |

---

## 5. XỬ LÝ SERAPHINE GIA NHẬP MUỘN, SỐNG RỜI ĐỘI HOẶC TỬ VONG (`[ĐỀ XUẤT 0.1.1]`)

1. **Gia nhập muộn (đầu Arc IV — `AURUM`):** Seraphine vào đội ở cấp **`max(17, AvgPartyLv)`**, nhận đủ **`AP` và `SP` truy hồi** (ví dụ ở `Lv 17`: `24 AP` + `20 SP` sẵn sàng phân bổ) kèm bộ trang bị chuẩn giữa game (`Thiết bị Đối soát UTOPIA` + `Cuốn sổ bìa xám`).
2. **Khi Seraphine sống rời đội làm hậu phương HOẶC tử vong sau Arc IV (đồng bộ `Hồ sơ 02 §5.2` & Arc VII `0.2.1`):**
   - **Ô vị trí chiến đấu thứ 4 để trống thật xuyên Arc V–VII** (kể cả khi cô sống làm phản biện độc lập ở Arc VII — không trả slot combat hay dựng bóng ảo).
   - **Bảo toàn đầu tư trang bị:** Phụ kiện/mô-đun không gắn riêng (`Khe 2`, `Khe 3`, vật tư) trả về kho chung cùng **cuốn sổ bìa xám** qua đường bàn giao Marcus.
   - **Thiết bị Đối soát Cầm tay Kế thừa (`0 SP`, gắn ở Khe 3 ngoài trận cho đúng `1` thành viên còn lại — Kael, Lyra hoặc Orin; không có luật chuyển tay giữa trận nên tuyệt đối không để 2 người cùng dùng trong 1 trận: Lyra cầm xuyên trận `ARGUS §8.4`, Orin cầm xuyên trận `DREAM §8.5`):**
     - Mở đúng 2 kỹ năng nền rút gọn (giống bản `0 SP` của Seraphine tại §3): **`Đóng Băng Bảo Lãnh (rút gọn · 20 TP · 1 vòng, 0 DMG)`** và **`Cầu Chuyển Mạch (rút gọn · 25 TP · 1 vòng, lá chắn 15% Max HP)`**.
     - Kèm 1 bị động kế thừa (*Ghi Chú Bút Chì Kim*): đồng đội đi ngay sau người kích hoạt thiết bị được giảm `-5 TP` cho kỹ năng đầu tiên *(sàn `10 TP`)* — nhưng vẫn **mất hoàn toàn *Tái Phân Bổ Nhịp*, *Tài Khoản Ký Quỹ Lượt* và *Tổng Sổ Điều Phối*** nên thiếu Seraphine luôn có cái giá chiến thuật thực.

---

## 6. TUYẾN PHỤ TRỢ: ĐỘC LẬP NGOẠI TUYẾN VS. ĐỒNG NHỊP (`SP` CÁ NHÂN & TRẦN CỘNG DỒN) `[ĐỀ XUẤT 0.1.1]`

### 6.1. Quy tắc `SP` Cá nhân & Bảng 6 Nút Phụ Trợ (Tăng mạnh giá trị Nấc 1, giữ Nấc 2 chỉ mở Arc VII)
- **Nguồn `SP`:** Tuyến phụ trợ tiêu **`SP cá nhân` của từng nhân vật** (KHÔNG dùng quỹ chung đội), cạnh tranh trực tiếp với ngân sách `46 SP` của hai nhánh chính A/B.
- **Quy tắc chống nhân đôi hiệu ứng cặp:** Khi 2 nhân vật bật *Đồng nhịp Nấc 1*, hiệu ứng chung trên cặp (ví dụ hệ số đỡ `0.62×` hoặc `+10 TP` khi `Break Sync`) chỉ lấy **mức cao nhất trong 2 người** — **không cộng dồn gấp đôi** nếu cả 2 cùng mua cùng một nút (khuyến khích phân vai: ví dụ chỉ 1 người lấy Bậc 1–2 Đồng nhịp, người kia giữ `SP` cho nhánh chính hoặc Độc lập!). **Tuyệt đối không gắn thanh tha hóa hay phạt đạo đức trực tiếp.**

| Cấp nút (`SP` cá nhân) | Tuyến **`Độc Lập Ngoại Tuyến`** *(Hiệu lực mọi nơi · Tối ưu `Nấc 0`)* | Tuyến **`Kỹ Thuật Đồng Nhịp`** *(Hiệu lực mạnh ngay Nấc 1 Arc VI–VII; phần Nấc 2 chỉ mở Arc VII `A03`)* |
|---|---|---|
| **Bậc 1 (`1 SP`)** | **Ý Chí Tách Biệt *(Bị động)*:** Ở `Nấc 0` (hoặc ngoài `DREAM`), tăng **`+10% StatusRES`** và nhận **`+10 TP`** ở đầu vòng 2 nếu không bật Đồng nhịp. | **Mở Rộng Liên Kết *(Bị động · Nấc 1)*:** Hạ sát thương nhận của phản ứng chung *Đồng nhịp Nấc 1* từ **`0.70×` xuống `0.62×`** và mở rộng thêm **`+10%` sát thương / hồi phục** cho đòn đầu tiên của người đi sau trong cặp đang Đồng nhịp. |
| **Bậc 2 (`2 SP`)** | **Khớp Tự Chủ *(Bị động)*:** Tăng `+10%` sát thương & `+10%` hồi phục/che chắn cho mọi lượt hành động độc lập (không tiêu `Chain`, không bật Đồng nhịp). | **Dẫn Nhịp Không Trễ *(Bị động · Nấc 1)*:** Trong *Nấc 1*, đòn phối hợp của cặp được giảm **`-5 TP`** *(sàn `10 TP`)*; đồng thời khi bấm **`Break Sync`** rút về `Nấc 0`, cả cặp giữ **`+10 TP` đệm nhịp** & `+10%` sát thương đòn độc lập kế tiếp *(vẫn giữ nguyên cooldown `1 vòng` sau `Break Sync`)*. |
| **Bậc 3 (`3 SP`)** | **Mỏ Neo Ký Ức Vững *(Bị động · Đổi luật Nấc 0)*:** Mỗi khi cả đội hoàn tất trọn 1 vòng ở `Nấc 0` không ai Gục hay dính khống chế, tự động nạp **`+1 Chain`** *(tuân trần `+2 Chain/vòng` §6.2)*. | **Cộng Hưởng Hợp Lệnh *(Bị động · Nấc 1 + Nấc 2 Arc VII)*:** **(a) Tại Nấc 1 (Arc VI–VII):** Cặp đang Đồng nhịp được miễn nhiễm hiệu ứng *Mờ Kỹ Năng / Trễ Nhịp* và nạp **`+1 Chain`** mỗi khi cả 2 cùng đánh trúng cùng 1 mục tiêu trong 1 vòng (`1 lần/2 vòng`). **(b) Chỉ tại Nấc 2 (`Arc VII A03`):** Hạ chi phí *Overdrive* từ `3 Chain` xuống **`2 Chain`** và miễn phí `TP` cho người hỗ trợ! |

### 6.2. Bảng Trần Cộng Dồn Cứng (`Hard Stacking Caps` — Chống phá công thức cuối game)
| Thông số | Trần cứng toàn cục | Quy tắc áp dụng khi có nhiều kỹ năng / trang bị cùng kích hoạt |
|---|---|---|
| **`Chain` nạp / tối đa** | **Tối đa `+2 Chain / vòng` · Trần tuyệt đối `3 Chain`** | Mọi nguồn cộng `Chain` trong 1 vòng (*Phản công*, *Đánh dấu*, *Mỏ Neo Ký Ức*, *Đảo Thế Phán Quyết*) đều bị cắt tại tổng `+2`/vòng (chỉ riêng *Đảo Thế Phán Quyết* được phép chạm thẳng `+2` ngay trong 1 đòn) và không bao giờ vượt `3`. |
| **Chi phí `TP` kỹ năng** | **Sàn tối thiểu `10 TP` · Giảm cộng thẳng tối đa `-10 TP`** | Các bị động giảm thẳng `-5 TP` (*UTOPIA*, *Chốt Khớp*, *Bút Chì Kim*, *Dẫn Nhịp*) cộng tối đa `-10 TP`; hiệu ứng giảm theo `%` (*Hợp Đồng Đối Ứng `-50%`*) tính sau nhưng **không bao giờ đẩy kỹ năng có phí gốc xuống dưới `10 TP`** (trừ kỹ năng có phí gốc `0 TP` hoặc phần hỗ trợ *Overdrive Nấc 2*). |
| **`Reaction` / nhân vật / vòng** | **Chuẩn `1 Reaction / vòng` · Trần cứng `2 Reaction / vòng`** | Chỉ được lên `2 Reaction/vòng` khi đang bật **Tầng 4 phòng thủ** (*Trụ Không Rời Vị Trí* của Kael hoặc *Đòn Bẩy Hai Vai* của Orin), và Reaction thứ 2 **chỉ dùng cho Che chắn / San tải**, không được nhân đôi đòn phản công gây sát thương. |
| **Giảm `Nhiệt Tụ` mỗi lần xả Tiền chiến** | **Tối đa `-20% Heat` tổng cộng trước `TEC`** *(cộng với `floor(TEC×0.4)%` không vượt `-35%` tổng)* | Giảm nhiệt từ bị động (*Tiện Gioăng `-10%`*, *Ngắt Tụ `-8%`*) và phụ kiện Khe 3 bị chặn ở `-20%` để mọi đòn xả Tiền chiến luôn tích tối thiểu `+10% Heat`, không thể tạo súng nhiệt vô hạn. |
| **Chi phí `Overdrive`** | **Chuẩn `3 Chain` · Sàn tuyệt đối `2 Chain`** | Chỉ hạ xuống `2 Chain` trong duy nhất mô phỏng **Nấc 2 (`Arc VII A03`)** với Bậc 3 Đồng nhịp; kết hợp *Chuỗi Ghi Nợ Nhịp* của Seraphine cũng chỉ hoàn tối đa `1 Chain` mỗi `3 vòng`. |

---

## 7. MƯỜI HAI BẢNG BUILD MẪU XUYÊN `LV 5 · 10 · 20 · 30 · 40` (ĐÃ TÍNH LẠI `1/3/4/7 SP` & `AP` SỐ NGUYÊN) `[ĐỀ XUẤT 0.1.1]`

*(Đối chiếu chuẩn: **`Lv 5`:** `5/6 SP · 6 AP (trần 2)` · **`Lv 10`:** `11/12 SP · 14 AP (trần 5)` · **`Lv 20`:** `23/24 SP · 29 AP (trần 11)` · **`Lv 30`:** `35/36 SP · 44 AP (trần 17)` · **`Lv 40`:** `46 SP · 59 AP (trần 23)`. Toàn bộ phân bổ `AP` số nguyên và tổng `SP` từng mốc đã được xác minh bằng mã Python — 0 mốc vượt ngân sách hoặc vượt trần `40%`.)*

### 7.1. Kael Ryn (`Lv 5 · 10 · 20 · 30 · 40`)
| Hướng Build | Phân bổ `AP` số nguyên thực tế (`Lv 5 → 10 → 20 → 30 → 40`) | Lộ trình `SP` theo biểu giá `1/3/4/7` (`SP` trước/sau cao trào) | Vai trò thực chiến & Đánh đổi |
|---|---|---|---|
| **Thuần A · *Counter-Break*** | `Lv5`: +2F/+2A/+2P · `Lv10`: +5F/+5A/+4P · `Lv20`: +11F/+11A/+7P · `Lv30`: +17F/+16A/+11P · `Lv40`: +23F/+21A/+15P | `Lv5`(5): A-T1(2), B-T1 San tải(1) [3/5] · `Lv10`(11): A-T1–T2(8), B-T1(2) [10/11] · `Lv20`(23): **A-T1–T3(16)**, B-T1(2), 1 B-T2(3) [21/23] · `Lv30`(35): **Full A+T4(23)** + B-T1(2) + 1 B-T2(3) + Độc lập(6) [34/35] · `Lv40`(46): Thêm 1 B-T2(3) + B-T3 Đổi luật(4) + Đồng nhịp B1–2(3) [44/46]. | Mở **Đảo Thế Phán Quyết** ngay `Lv 28`, mồi đòn phá `STB` cực nhanh. **Đánh đổi:** Bỏ hẳn B-T3 *Chốt Giữ Mục Tiêu* & B-T4 *Trụ Không Rời Vị Trí*. |
| **Thuần B · *Anchor Brace*** | `Lv5`: +2V/+2R/+2P · `Lv10`: +5V/+5R/+4P · `Lv20`: +11V/+11R/+7P · `Lv30`: +17V/+16R/+11P · `Lv40`: +23V/+21R/+15P | `Lv5`(5): B-T1(2), A-T1 Phản công(1) [3/5] · `Lv10`(11): B-T1–T2(8), A-T1(2) [10/11] · `Lv20`(23): **B-T1–T3(16)**, A-T1(2), 1 A-T2(3) [21/23] · `Lv30`(35): **Full B+T4(23)** + A-T1(2) + 1 A-T2(3) + Độc lập(6) [34/35] · `Lv40`(46): Thêm 1 A-T2(3) + A-T3 Phản đòn kép(4) + Đồng nhịp B1–2(3) [44/46]. | Bức tường bảo hộ mục tiêu sống, hạ `-1 Tải Khớp` Orin & nâng trần `2 Reaction/vòng`. **Đánh đổi:** Sát thương cá nhân & `INIT` thấp. |
| **Lai A+B · *Cảnh Vệ Phản Ứng*** | `Lv5`: +2V/+2F/+2A · `Lv10`: +5V/+5F/+4A · `Lv20`: +11V/+10F/+8A · `Lv30`: +16V/+15F/+13A · `Lv40`: +21V/+21F/+17A | `Lv5`(5): A-T1(2)+B-T1(2) [4/5] · `Lv10`(11): A-T1(2)+1 A-T2(3)+B-T1(2)+1 B-T2(3) [10/11] · `Lv20`(24 sau IV): A-T1–T2(8)+1 A-T3(4)+B-T1–T2(8)+1 B-T3(4) [24/24] · `Lv30`(35): **A-T1–T3(16)+B-T1–T3(16)**+Độc lập B1–2(3) [**35/35 · `0` T4!**] · `Lv40`(46): Thêm `1` T4(7)+Độc lập B3(3)+Đồng nhịp B1(1) [**46/46**]. | Sở hữu trọn 4 nút T3 (cả *Phản Đòn Kép* & *Hấp Thụ Tải Khớp*) cho đội 3 người. **Đánh đổi:** Mở T4 sớm nhất ở `Lv 33` nếu bỏ trống tuyến phụ trợ (`0 SP`), hoặc `Lv 36` nếu lấy Độc lập B1–2! |

### 7.2. Lyra Voss (`Lv 5 · 10 · 20 · 30 · 40`)
| Hướng Build | Phân bổ `AP` số nguyên thực tế (`Lv 5 → 10 → 20 → 30 → 40`) | Lộ trình `SP` theo biểu giá `1/3/4/7` (`SP` trước/sau cao trào) | Vai trò thực chiến & Đánh đổi |
|---|---|---|---|
| **Thuần A · *Circuit Isolate*** | `Lv5`: +2T/+2A/+2F · `Lv10`: +5T/+5A/+4F · `Lv20`: +11T/+11A/+7F · `Lv30`: +17T/+16A/+11F · `Lv40`: +23T/+21A/+15F | `Lv5`(5): A-T1(2), B-T1 Ổn định(1) [3/5] · `Lv10`(11): A-T1–T2(8), B-T1(2) [10/11] · `Lv20`(23): **A-T1–T3(16)**, B-T1(2), 1 B-T2(3) [21/23] · `Lv30`(35): **Full A+T4(23)** + B-T1(2) + 1 B-T2(3) + Độc lập(6) [34/35] · `Lv40`(46): Thêm 1 B-T2(3) + B-T3 Hồi sinh(4) + Đồng nhịp B1–2(3) [44/46]. | Phá phân hệ `ARGUS` nhanh nhất đội, cắt chi viện & tách sạch qua *Điểm Ngắt Khóa Dấu*. **Đánh đổi:** Tới tận cuối game mới mở *Hồi Sinh Cấp Cứu*. |
| **Thuần B · *Pulse Anchor*** | `Lv5`: +2R/+2T/+2V · `Lv10`: +5R/+5T/+4V · `Lv20`: +11R/+11T/+7V · `Lv30`: +17R/+16T/+11V · `Lv40`: +23R/+21T/+15V | `Lv5`(5): B-T1(2), A-T1 Cô lập(1) [3/5] · `Lv10`(11): B-T1–T2(8), A-T1(2) [10/11] · `Lv20`(23): **B-T1–T3(16)**, A-T1(2), 1 A-T2(3) [21/23] · `Lv30`(35): **Full B+T4(23)** + A-T1(2) + 1 A-T2(3) + Độc lập(6) [34/35] · `Lv40`(46): Thêm 1 A-T2(3) + A-T3 Cắt xích(4) + Đồng nhịp B1–2(3) [44/46]. | Pháo đài giữ *Tải Hạ Tầng*, miễn nhiễm trạng thái và cứu 1 HP chí tử. **Đánh đổi:** Phá máy móc chậm hơn ~1 vòng. |
| **Lai A+B · *Kỹ Sư Lâm Sàng*** | `Lv5`: +2T/+2R/+2A · `Lv10`: +5T/+5R/+4A · `Lv20`: +11T/+11R/+7A · `Lv30`: +17T/+16R/+11A · `Lv40`: +23T/+21R/+15A | `Lv5`(5): A-T1(2)+B-T1(2) [4/5] · `Lv10`(11): A-T1(2)+1 A-T2(3)+B-T1(2)+1 B-T2(3) [10/11] · `Lv20`(24 sau IV): A-T1–T2(8)+A-T3 Cắt xích(4)+B-T1–T2(8)+B-T3 Hồi sinh(4) [24/24] · `Lv30`(35): **A-T1–T3(16)+B-T1–T3(16)**+Độc lập B1–2(3) [**35/35 · `0` T4!**] · `Lv40`(46): Thêm `1` T4(7)+Độc lập B3(3)+Đồng nhịp B1(1) [**46/46**]. | Vừa *Cắt Xích* vừa *Hồi Sinh* cho đội 3 người. **Đánh đổi:** Trễ T4 tới Arc VII và không đầu tư sâu tuyến Đồng nhịp. |

### 7.3. Orin Kade (`Lv 10 · 20 · 30 · 40` — *gia nhập chính thức từ Arc II*)
| Hướng Build | Phân bổ `AP` số nguyên thực tế (`Lv 10 → 20 → 30 → 40`) | Lộ trình `SP` theo biểu giá `1/3/4/7` (`SP` trước/sau cao trào) | Vai trò thực chiến & Đánh đổi |
|---|---|---|---|
| **Thuần A · *Hydraulic Shatter*** | `Lv10`: +5P/+5F/+4V · `Lv20`: +11P/+11F/+7V · `Lv30`: +17P/+16F/+11V · `Lv40`: +23P/+21F/+15V | `Lv10`(11): A-T1–T2(8), B-T1(2) [10/11] · `Lv20`(23): **A-T1–T3(16)**, B-T1(2), 1 B-T2(3) [21/23] · `Lv30`(35): **Full A+T4(23)** + B-T1(2) + 1 B-T2(3) + Độc lập(6) [34/35] · `Lv40`(46): Thêm 1 B-T2(3) + B-T3 Thay đầu nhanh(4) + Đồng nhịp B1–2(3) [44/46]. | Công phá Tiền chiến & máy móc mạnh nhất game (*Xả Áp Xung Kích* + *Búa Thủy Lực*). **Đánh đổi:** Trước `Lv 38+` phải tốn 1 lượt nếu đổi đầu công tác. |
| **Thuần B · *Load Rigging*** | `Lv10`: +5V/+5R/+4P · `Lv20`: +11V/+11R/+7P · `Lv30`: +17V/+16R/+11P · `Lv40`: +23V/+21R/+15P | `Lv10`(11): B-T1–T2(8), A-T1(2) [10/11] · `Lv20`(23): **B-T1–T3(16)**, A-T1(2), 1 A-T2(3) [21/23] · `Lv30`(35): **Full B+T4(23)** + A-T1(2) + 1 A-T2(3) + Độc lập(6) [34/35] · `Lv40`(46): Thêm 1 A-T2(3) + A-T3 Xả áp xung kích(4) + Đồng nhịp B1–2(3) [44/46]. | Đổi đầu miễn phí mỗi 2 vòng, kéo cứu hộ & khóa *Tải Hạ Tầng* tuyệt đối. **Đánh đổi:** Thiếu cú nổ `2.10×` xuyên giáp. |
| **Lai A+B · *Thợ Cả Đa Đầu*** | `Lv10`: +5P/+5V/+4T · `Lv20`: +11P/+10V/+8T · `Lv30`: +16P/+15V/+13T · `Lv40`: +21P/+21V/+17T | `Lv10`(11): A-T1(2)+1 A-T2(3)+B-T1(2)+1 B-T2(3) [10/11] · `Lv20`(24 sau IV): A-T1–T2(8)+A-T3 Xả áp(4)+B-T1–T2(8)+B-T3 Thay đầu(4) [24/24] · `Lv30`(35): **A-T1–T3(16)+B-T1–T3(16)**+Độc lập B1–2(3) [**35/35 · `0` T4!**] · `Lv40`(46): Thêm `1` T4(7)+Độc lập B3(3)+Đồng nhịp B1(1) [**46/46**]. | Kết hợp *Xả Áp Xung Kích* + *Thay Đầu Công Tác Nhanh* từ cuối Arc IV. **Đánh đổi:** Hy sinh T4 ở toàn bộ Arc VI. |

### 7.4. Seraphine Dune (`Lv 20 · 30 · 40` — *gia nhập chiến đấu từ Arc IV `Lv 17+`*)
| Hướng Build | Phân bổ `AP` số nguyên thực tế (`Lv 20 → 30 → 40`) | Lộ trình `SP` theo biểu giá `1/3/4/7` (`SP` trước/sau cao trào) | Vai trò thực chiến & Đánh đổi |
|---|---|---|---|
| **Thuần A · *Turn Reallocate*** | `Lv20`: +11A/+11F/+7T · `Lv30`: +17A/+16F/+11T · `Lv40`: +23A/+21F/+15T | `Lv20`(23): **A-T1–T3(16)**, B-T1(2), 1 B-T2(3) [21/23] · `Lv30`(35): **Full A+T4(23)** + B-T1(2) + 1 B-T2(3) + Đồng nhịp/Độc lập(6) [34/35] · `Lv40`(46): Thêm 1 B-T2(3) + B-T3 Ký quỹ lượt(4) + tuyến phụ B1–2(3) [44/46]. | Xếp lại toàn bộ `INIT` lên trước boss ở `Lv 28`, xoay `Chain` liên hoàn. **Đánh đổi:** HP mỏng, không mở *Vỏ Bọc Chuyển Mạch* sớm nếu bỏ B-T2 trang bị. |
| **Thuần B · *Contingency Reserve*** | `Lv20`: +11T/+11R/+7V · `Lv30`: +17T/+16R/+11V · `Lv40`: +23T/+21R/+15V | `Lv20`(23): **B-T1–T3(16)**, A-T1(2), 1 A-T2(3) [21/23] · `Lv30`(35): **Full B+T4(23)** + A-T1(2) + 1 A-T2(3) + Độc lập(6) [34/35] · `Lv40`(46): Thêm 1 A-T2(3) + A-T3 Chuỗi ghi nợ(4) + Đồng nhịp B1–2(3) [44/46]. | Giữ đồ `UTOPIA` toàn đội xuyên *Khóa Xác Thực* (`75–100%`) và tung 2 hỗ trợ/lượt. **Đánh đổi:** Không đảo toàn bộ `INIT` lên đầu vòng. |
| **Lai A+B · *Kiểm Toán Chiến Trường*** | `Lv20`: +11A/+10T/+8F · `Lv30`: +16A/+15T/+13F · `Lv40`: +21A/+21T/+17F | `Lv20`(24 sau IV): A-T1–T2(8)+A-T3 Chuỗi ghi nợ(4)+B-T1–T2(8)+B-T3 Ký quỹ lượt(4) [24/24] · `Lv30`(35): **A-T1–T3(16)+B-T1–T3(16)**+tuyến phụ B1–2(3) [**35/35 · `0` T4!**] · `Lv40`(46): Thêm `1` T4(7)+B3 tuyến chính(3)+B1 tuyến kia(1) [**46/46**]. | Chuỗi `Chain` + `Ký Quỹ Lượt` mượt nhất đội 4 người. **Đánh đổi:** Không có *Tổng Sổ* hay *Hợp Đồng Đối Ứng* tại Arc VI. |

---

## 8. KIỂM TRA MỞ KỸ NĂNG ĐÚNG THỜI ĐIỂM TRÊN 5 TRẬN MẪU COMBAT FOUNDATION `0.2.1` `[ĐỀ XUẤT 0.1.1]`

Bảng dưới đối chiếu toàn bộ hành động đã sử dụng trong Mục 8 của [DELUTOPIA_He_thong_Chien_dau_0.2.md](./DELUTOPIA_He_thong_Chien_dau_0.2.md) để bảo đảm **không một hành động nào vượt cấp độ hay vượt ngân sách `SP` tại thời điểm xảy ra trận đấu**, đồng thời phân tách rõ 4 nguồn gốc kỹ năng:

| Trận kiểm chứng (`Lv` · `SP` khả dụng) | **1. Kỹ năng nền (`0 SP`)** | **2. Kỹ năng mua `SP` *(kiểm tra `Lv` & tổng `SP`)* ** | **3. Hiệu ứng trang bị / Thiết bị kế thừa** | **4. Thao tác đặc thù của cảnh** |
|---|---|---|---|---|
| **1. Trận thường Arc I** (`Lv 3` · **`3 SP`**) | Lyra *Đánh thường*, cơ chế *Đòn Phối hợp (`1 Chain`)*. | Lyra *Cô Lập Mạch* (A-T1 `1 SP`, `Lv 1` ✅) · Kael *Thế Phản Công* (A-T1 `1 SP`, `Lv 1` ✅). | Kael *Dùi cui Xung chấn* (`25 TP`, kỹ năng sẵn có của vũ khí Khe 1 `UTOPIA`). | Không có. |
| **2. Elite `L-S03` Arc II** (`Lv 8` · **`9 SP`**) | Kael/Lyra *Đánh thường*, Orin *Xả Áp Khớp*, *Overdrive 2 người (`3 Chain`)*. | Lyra *Cô Lập Mạch* (`1 SP` ✅) · Orin *Piston Nặng* (A-T1 `1 SP` ✅) + *Xả Tụ Xuyên Giáp* (A-T2 `3 SP`, mở đúng `Lv 8`, tổng `2+3=5 ≤ 9 SP` ✅). | Kael *Xả Tụ Tiền chiến* (`30 TP`) & Orin kích Khe 3 *Lõi Tiền chiến* (mô-đun Khe 3, không tốn lượt đổi). | Không có (máy không người lái cho phép bung toàn lực). |
| **3. Kors Venn Arc II** (`Lv 9` · **`10 SP`** trước cao trào) | Kael *Priority Guard*, *Che chắn*, *Giữ tải thay*; Orin *Giữ nhiệt*, *Chắn Khung Thép*, *Đỡ móc*, *Hồi khớp*, *Rút chốt*. | **Build A:** Kael *Thế Phản Công* (`1 SP` ✅), Orin *Piston* (`1 SP` ✅).<br>**Build B:** Kael *San Tải Đồng Đội* (`1 SP` ✅), Orin *Kẹp Khóa Trục* (`1 SP` ✅), Lyra ***Đánh Dấu Điểm Ngắt*** (A-T2 `3 SP`, mở `Lv 8`, tổng `2+3=5 ≤ 10 SP` ✅). | Đầu công tác Khe 1 `Offline Piston / Kẹp` của Orin (tách chốt `[TÁCH SẠCH]`). | Đọc áp suất, khoanh dấu vai, cách ly tủ Edda `1/2–2/2`, trình phiếu định mức, đặt dự thảo, gạt van xả lưng, cắt mạch khung êm. |
| **4. `ARGUS` Đội 3 người Arc V** (`Lv 22` · **`26 SP`**) | Kael *Guard*, *Đánh thường*, *Che chắn*; Orin *Kéo tấm chắn che Rin*, *Xả Áp Khớp*. | Lyra *Cô Lập Mạch* (`1 SP` + nâng cấp A-T1–T3 ≤ `16 SP` ✅) · Kael *Thế Phản Công* (`1 SP` ✅ — dùng ở V4, không dùng thiết bị kế thừa!) · Orin *Piston Nặng* (`1 SP` ✅) + *Xả Tụ Xuyên Giáp* (A-T2 `3 SP` ✅). | **Chỉ Lyra** cầm Thiết bị Đối soát kế thừa (`0 SP`: *Đóng Băng Bảo Lãnh `20 TP`* ở V1) · Kael/Lyra đồ `UTOPIA` bị *Khóa Xác Thực* · Orin Khe 1 `Offline` + Khe 3 `Tiền chiến`. | Cắm đầu dò `1/2–2/2` vào Trạm Áp Chế, quét mã mở chốt cửa thép khoang cuối, hộ tống Rin `1/3–3/3`. |
| **5. Phiên `DREAM` Arc VI** (`Lv 30` · **`35 SP`**) | Lyra *Mỏ Neo Băng Từ*; Kael *Che chắn*, *Priority Guard*, *Đánh thường*; Orin *Đổi đầu công tác* (luật đổi trang bị Khe 1). | Kael *Xung Chấn Mở Khớp* (A-T2 `3 SP`, mở `Lv 8`, `5 ≤ 35 SP` ✅) · Orin *Kẹp Khóa Trục* (B-T1 `1 SP` ✅) · *(Tuyến Đồng nhịp B1–B3 là tùy chọn nâng thêm, không bắt buộc để thắng)*. | Orin cầm **Thiết bị Đối soát kế thừa** (`0 SP`: *Đóng Băng Bảo Lãnh `20 TP`*, nhất quán cả Đường A & B!). | *Tranh luận Đối chứng `1/3–3/3`* của Lyra; cơ chế *Đồng nhịp Nấc 1* & *`Break Sync`* đặc thù phiên `DREAM`. |

---

## 9. PHÂN TÁCH ĐÃ DUYỆT, ĐỀ XUẤT THỬ NGHIỆM & BÀN GIAO SANG ĐỢT 3c

- **Nội dung đã duyệt làm nền bất biến:** Nền tự sự `0.2.1`, kiến trúc Combat Foundation `0.2.1` (`Lv 1–40`, 6 chỉ số, 3 dòng trang bị, vòng lặp lượt, khóa `[TÁCH SẠCH]`, `Đồng nhịp Nấc 1` giải phóng 2 hành động chính & không thanh tha hóa, chi phí thiết bị kế thừa `20/25 TP`), và 7 bản vá Phần A của Character Progression `0.1.1`.
- **Nội dung `[ĐỀ XUẤT 0.1.1 — CHƯA KHÓA CÂN BẰNG]`:** Công thức `EXP`, chu kỳ 4 cấp tăng trưởng tự động, biểu giá `1/3/4/7 SP` (`23 SP/nhánh`, tổng `58 SP` vs. `46 SP`), trần `AP max(1, floor(AP × 40%))`, 56 nút kỹ năng, 6 nút phụ trợ (`SP` cá nhân) và bảng trần cộng dồn §6.2.
- **Chuyển tiếp trực tiếp sang Đợt 3c:** [Trang bị, Chế tạo & Kinh tế Chiến đấu 0.1](./DELUTOPIA_Trang_bi_Che_tao_va_Kinh_te_0.1.md).
