# DELUTOPIA · Hệ Thống Chiến Đấu Nền Tảng (Combat Foundation 0.2)

**Phiên bản:** Hệ thống Chiến đấu 0.2.1 (Đợt 3a.1 — Kiểm toán & Hoàn thiện Combat Foundation) · **Trạng thái:** `[ĐỀ XUẤT 0.2.1]` *(khung kiến trúc đã duyệt; chưa khóa hệ số cân bằng GDD)*  
**Bản đối chiếu lịch sử:** Giữ nguyên [DELUTOPIA_He_thong_Chien_dau_0.1.md](./DELUTOPIA_He_thong_Chien_dau_0.1.md) để so sánh; bản `0.2.1` vá hoàn chỉnh công thức `EVA`/`Hit%`/`StatusRES`/`STB`/`Chain`/`Overdrive`, tách tuyệt đối `Part HP` vs. `STB` kèm khóa bảo vệ chống phá nhầm do `CRIT`/`PWR`, thống nhất `Quá Nhiệt`/`Tải Khớp`/đổi trang bị, và **tính lại toàn bộ 5 trận mẫu bằng bảng nhật ký từng vòng ở cả mốc chuẩn (`1.00`) lẫn biên bất lợi (`0.95` người chơi / `1.05` đối thủ)**.  
**Căn cứ canon & tự sự đã khóa (`0.2.1`):** [Canon tóm tắt](../04_Tong_hop/UTOPIA_Canon_Tom_tat.md), [World Bible Tập 6](../04_Tong_hop/World_Bible/06_Chien_dau_Hiem_nguy_va_Di_san_Chien_tranh.md), [World Bible Tập 7](../04_Tong_hop/World_Bible/07_Ke_dich_va_Dai_canh_7_Arc.md), [Báo cáo kiểm toán 7 Arc 0.2.1 §8.4](../03_Phan_tich_danh_gia/DELUTOPIA_Audit_7_Arc_0.2.1.md) và 7 Scene Outline `0.2` đã khóa nền tự sự.  
**Phạm vi Đợt 3a.1:** Hoàn thiện chắc bộ luật nền và phép tính mẫu trước khi mở cây kỹ năng (**Đợt 3b — Character Progression**), danh mục vũ khí–chế tạo (**Đợt 3c**) và mô phỏng cân bằng đa trận (**Đợt 3d–3f**).

---

## 0. NGUYÊN TẮC THIẾT KẾ & RANH GIỚI CANON

1. **Chống “trận đánh giải đố một đáp án”:** Mọi trận đánh đều có nhiều hướng thắng hợp lệ (phản công mở chốt, giữ tải san áp, xuyên giáp phá bộ phận, cô lập mạch hay bùng nổ `Overdrive`), thay vì buộc người chơi bấm đúng một chuỗi lệnh duy nhất.
2. **Sức mạnh tích lũy thật cho chiến dịch 30–40 giờ:** Lên cấp, chọn nhánh build và đầu tư trang bị tạo chênh lệch hiệu năng rõ rệt — giúp người chơi sống sót, giữ mục tiêu sống, cắt giảm tiêu hao vật tư và thắng các trận cơ khí/elite bằng sức mạnh thật — nhưng **tuyệt đối không thay thế quyền tự quyết của cư dân** hay xóa bỏ vai trò của 8 biến trường tồn.
3. **Minh bạch kiểm chứng:** Mọi thông số dưới đây mang nhãn **`[ĐỀ XUẤT 0.2]`**. Phần **đã kiểm chứng phép tính tay** (Mục 8) chứng minh tính nhất quán đại số và sự khác biệt chiến thuật giữa các build/đội hình; **chưa tuyên bố đã cân bằng hoàn chỉnh toàn game** cho đến khi qua kiểm thử mô phỏng nhiều trận liên tiếp và playtest thực tế.
4. **Bất biến canon giữ nguyên 100%:** Đội hình từng Arc (Arc I: Kael + Lyra + Orin khách; Arc II–III: 3 người; Arc IV–VII: 4 người hoặc 3 người khi Seraphine vắng mặt với ô 4 trống thật), ranh giới vũ lực phi sát thương tập đoàn dân sự vs. đạn thật `SENTINEL`, giới hạn Orin ép lực nặng tối đa 2 lượt liền ở Arc III, và 3 giới hạn cứng của `DREAM` (≤ 12 chủ thể / ≤ 20 phút / trạm có dây đủ điện–làm mát–giám sát–cách ly vật lý, không thể hồi sinh người đã mất).

---

## 1. VÒNG LẶP CHIẾN ĐẤU CỐT LÕI (`[ĐỀ XUẤT 0.2]`)

### 1.1. Cấu trúc Vòng, Lượt và Thứ tự Hành động (*Initiative*)
- **Vòng cố định (*Round-based CTB-lite*):** Mỗi **Vòng (`V`)**, mọi đơn vị còn khả năng chiến đấu hành động **đúng 1 lượt chính** theo thứ tự giảm dần của **`INIT`**. Không dùng cơ chế ATB/lặp lượt vô hạn để ngăn `AGI` trở thành chỉ số áp đảo mọi chỉ số khác.
- **Công thức `INIT` tất định (không tung xúc xắc ngẫu nhiên):**
  $$\text{INIT} = \text{AGI} + \text{Mod\_Trang\_bị} + \text{Mod\_Trạng\_thái}$$
  - *Quy tắc hòa `INIT`:* Ưu tiên phe Người chơi → `FOC` cao hơn → thứ tự vị trí đội hình (`Kael → Lyra → Orin → Seraphine`).
  - *Đảo thứ tự trong vòng:* Các kỹ năng như *Tái Phân Bổ Nhịp* của Seraphine hoặc hiệu ứng *Mất Thăng Bằng* đẩy/lùi vị trí trực tiếp trên thanh lượt hiển thị ngay trên đỉnh màn hình HD-2D.

### 1.2. Ngân sách Hành động mỗi Nhân vật trong 1 Vòng
Khớp tuyệt đối với các bảng mô phỏng xuyên 7 Arc `0.2`:
1. **Đúng 1 Hành động Chính (`Main Action`):** Tấn công thường, dùng Kỹ năng, nhắm Bộ phận, Phòng thủ (`Guard`), dùng Vật tư, thao tác Môi trường (xả van, gạt cầu dao, điều cáng), thay đầu công tác/chốt trang bị trong trận, hoặc Cứu đồng đội gục.
2. **1 Bước Di chuyển Chiến thuật miễn phí (`Tactical Step`):** Chuyển đổi giữa **3 vùng không gian HD-2D** (**Tuyến Đầu · Sườn Trục · Tuyến Sau**) mỗi lượt để che chắn, áp sát chốt hông/lưng đối thủ, né vùng quét AoE hoặc tiếp cận van/cầu dao mà không mất hành động chính. *(Đi vượt 2 vùng trong 1 lượt tốn Hành động Chính hoặc kỹ năng cơ động.)*
3. **Tối đa 1 Phản ứng Ngoài lượt (`Reaction`) mỗi vòng:** Kích hoạt theo điều kiện (ví dụ *Phản công khi đỡ* của Kael, *Che chắn / Chia tải*, *Đòn Phối hợp* tiêu 1 nấc `Chain`, hoặc trợ chiến ngoài lượt của Vela/Solen). **Trần cứng 1 Reaction/người/vòng** chặn mọi vòng lặp phản công vô hạn.

### 1.3. Bảng Chi phí Hành động & Quy tắc Đổi Trang bị thống nhất
| Hành động | Chi phí lượt & `TP` | Hiệu quả chuẩn & Lưu ý |
|---|---|---|
| **Đánh thường (`Basic Attack`)** | 1 Hành động Chính · `0 TP` → **`+20 TP`** | Đánh bằng `Công cụ Chính` (Khe 1), không kích hoạt `Nhiệt Tụ` Tiền chiến và không tăng `Tải Khớp`. |
| **Phòng thủ (`Guard / Brace`)** | 1 Hành động Chính · `0 TP` → **`+20 TP`** *(Ưu tiên đầu vòng)* | **Khai báo quyền ưu tiên đầu vòng (`Priority Guard`):** hiệu lực giảm **`40%`** sát thương (`0.60×`), giảm `50%` xác suất dính trạng thái và chống đẩy lùi kích hoạt ngay từ đầu vòng trước mọi đòn địch có `INIT` cao hơn (phần hồi `+20 TP` cộng khi tới lượt nhân vật). |
| **Kỹ năng Cơ bản / Thế Đỡ / Cô lập** | 1 Hành động Chính · **`20–25 TP`** | Gồm thế *Phản công* (`20 TP`), *San tải / Che chắn* (`20 TP`), *Cô lập Mạch* (`20 TP`), *Đóng Băng Bảo Lãnh* (`20 TP`). |
| **Kỹ năng Nặng / Phá giáp / Xả Tụ Tiền chiến** | 1 Hành động Chính · **`25–35 TP`** | Phải đủ `TP` **trước khi chọn lệnh**. Xả Tụ Tiền chiến kích hoạt **Khe 3 (`Mạch Tiền chiến`)** trực tiếp trên vũ khí Khe 1 mà **không cần tốn lượt đổi vũ khí**! |
| **Tương tác Mục tiêu / Hạ tầng (`Objective`)** | 1 Hành động Chính · **`0 TP` → `+10 TP`** | Xả van, kéo cầu dao cam, cách ly tủ dữ liệu, mở chốt cửa, trình phiếu, đối chứng Trang 4 (`Tranh luận 1/3–3/3`) — **thành công tất định `100%`** nếu đúng vùng và không bị Trói Chốt. |
| **Dùng Vật tư (`Item`)** | 1 Hành động Chính · `0 TP` | **Chính xác `100%`** (không RNG); tiêu hao 1 đơn vị túi đồ chung. |
| **Đổi Đầu Công tác / Bật Chốt Cơ học trong trận** | 1 Hành động Chính · `0 TP` → **`+10 TP`** *(miễn phí ngoài trận)* | Áp dụng khi Orin đổi giữa **Piston / Kẹp / Cáp** (Khe 1) hoặc bật **Chốt Cách Ly Cơ Học** (Khe 3) giữa trận. *(Thay mô-đun Khe 3 chỉ làm ngoài trận; bật/tắt Lõi Tiền chiến đã lắp ở Khe 3 miễn phí `0` lượt; chốt tích hợp sẵn trên vũ khí hoạt động tự động không tốn lượt.)* |
| **Đòn Phối hợp (`1 nấc Chain`)** | `1 Reaction` của đồng đội hỗ trợ · **`0 TP`** | Không tốn Hành động Chính của đồng đội hỗ trợ; kích hoạt ngay sau khi đồng minh tạo mở góc. |
| **Nhịp Bùng Nổ (`Overdrive · 3 nấc Chain`)** | Khởi xướng: **1 Hành động Chính + `30 TP`** · Đồng đội: **`1 Reaction` + `20 TP`** | Yêu cầu cả hai đủ `TP` trước khi kích hoạt và đồng đội còn `1 Reaction` trong vòng. |
| **`Break Sync` (Tách đồng bộ `DREAM`)** | **Miễn phí tức thời (`0` lượt, `0` Reaction, `0 TP`)** | Bấm bất kỳ thời điểm nào trước lệnh; không phạt thua, không thêm thanh tha hóa. |

### 1.4. Luật Ngắt Hành động, Cứu Đồng đội, KO & Thất bại
- **Ngắt Hành động (`Interrupt`):** Phá vỡ thanh **Thế Đứng (`STB`)** làm địch rơi vào *Mất Thăng Bằng*, HOẶC phá/tách đúng **Bộ phận** gắn với đòn báo trước sẽ **hủy ngay đòn nạp lực** của địch trong vòng đó.
- **Gục (`Downed / KO`) & Cứu Đồng đội:** Khi `HP` về `0`, nhân vật rơi vào trạng thái **Gục** (bất tỉnh/mất sức chiến đấu — không phải tử vong theo cốt truyện), mất toàn bộ buff/thế đỡ và dừng che chắn. Bất kỳ đồng đội nào có thể tốn **1 Hành động Chính + 1 Gói Hồi nhịp** (hoặc kỹ năng hồi sinh cấp cứu của Lyra) để nâng dậy ở mức **`30% Max HP`** (hành động lại từ vòng kế tiếp). Ngoại lệ trận Kors Venn: người gục mất lượt vòng kế rồi tự đứng dậy.
- **Điều kiện Thất bại & Chơi lại (`Defeat / Retry`):** Xảy ra khi **(a)** toàn bộ thành viên tham chiến bị Gục, HOẶC **(b)** mục tiêu sống bắt buộc sụp đổ hoàn toàn (tuyến bảo vệ Rin vỡ hoàn toàn ở Pha 2 Arc V). Riêng Arc I `C04`, lỡ cảnh báo máy tim chuyển sang đường cứu hộ bằng nguồn vận chuyển tạm. Riêng Arc II `C04`, lò nguội quá hạn là một kết cục và truyện chạy tiếp. Hệ thống mở nút **Thử lại ngay trước trận** (và cho phép bỏ qua đoạn hội thoại/đọc tên đã xem ở Arc V `C02`) — tuyệt đối không khóa mềm file lưu.

### 1.5. Quy tắc Báo trước Hành động Địch (*Enemy Telegraph*)
- Mọi kẻ địch hiển thị **Biểu tượng Ý định Vòng tới + Vùng/Mục tiêu nhắm tới** ngay từ đầu vòng (Đòn Đơn Nặng · Quét Đa Vùng · Thế Phản Đòn · Nạp Lực Bộ Phận · Khóa Sóng/Hiệu Ứng).
- **Minh bạch hai lớp:** Ý định cơ bản luôn thấy ngay; thông số **Độ bền Bộ phận (`Part HP`), `STB` và điểm yếu** hiện vĩnh viễn sau khi Lyra quét đầu dò, trang bị `UTOPIA` tự đọc ở V1, hoặc sau lần va chạm đầu tiên.

---

## 2. SÁU CHỈ SỐ CỐT LÕI (`VIT · PWR · AGI · TEC · RES · FOC`) `[ĐỀ XUẤT 0.2]`

### 2.1. Vai trò Độc lập & Công thức Chỉ số Dẫn xuất

| Chỉ số | Vai trò độc lập | Công thức dẫn xuất & Giới hạn trần |
|---|---|---|
| **`VIT`** *(Chịu tải)* | Sinh lực, giáp vật lý nền và ngưỡng chịu tải khi che chắn / giữ van–cửa | `Max HP = 80 + (VIT × 12) + (Level × 8)` · `PDEF = floor(VIT × 0.8) + Giáp_Trang_bị` |
| **`PWR`** *(Lực chấn)* | Sức đánh vật lý, phá giáp, phá bộ phận cơ khí và sát thương phản công | `PATK_nền = (PWR × 2) + WpnATK` · Tăng hiệu lực phá thanh Thế Đứng (`STB`) vật lý |
| **`AGI`** *(Nhịp lượt)* | Thứ tự hành động trên thanh lượt, độ chính xác và biên độ né tránh nhẹ | `INIT = AGI + Equip_SPD` · `EVA = min(25%, floor(AGI × 0.35%))` *(trần cứng 25% chống né tuyệt đối)* |
| **`TEC`** *(Kỹ thuật)* | Sát thương kỹ thuật/cô lập mạch, lượng hồi phục, kháng kỹ thuật và kiểm soát nhiệt Tiền chiến | `TATK_nền = (TEC × 2) + ToolPWR` · `TDEF = floor((TEC + RES) × 0.5) + Kháng_Trang_bị` · Giảm `Nhiệt Tụ` Tiền chiến `-3%` mỗi `10 TEC` (tối đa `-15%`) |
| **`RES`** *(Vững nhịp)* | Kháng kỹ thuật, kháng mọi hiệu ứng bất lợi (`Seed` / `DREAM` / Choáng) và độ bền biên trong phiên sâu | Đồng cấu thành `TDEF` · `StatusRES = min(75%, RES × 1.2%)` · Giảm tốc độ rò biên cảm giác ở Arc VI–VII |
| **`FOC`** *(Chuẩn nhịp)* | Tỷ lệ chí mạng, khuếch đại Phản công & Đòn Phối hợp, độ chính xác và chống kẹt khớp | `CRIT% = clamp(5% + FOC × 0.6%, 5%, 45%)` · `Hệ số Phản công/Combo = 1.00 + (FOC × 0.01)` |

### 2.2. Đường Tăng trưởng Đầu · Giữa · Cuối Game (`Lv 1 → Lv 40`)
- **Đầu game (`Arc I–II · Lv 1–10`):** Chỉ số trung bình `10–24` · `Max HP`: `220–450` · Sát thương kỹ năng: `40–115`.
- **Giữa game (`Arc III–V · Lv 15–26`):** Chỉ số trung bình `22–44` · `Max HP`: `500–850` · Sát thương kỹ năng: `110–240`.
- **Cuối game (`Arc VI–VII · Lv 30–40`):** Chỉ số trung bình `36–68` · `Max HP`: `760–1.250` · Sát thương kỹ năng: `200–450`.
- *Nhịp lên cấp theo **Objective EXP*** (giữ nguyên tinh thần `0.1`): Hoàn thành mục tiêu cứu hộ, tách bộ phận sạch và đối chứng sự thật thưởng EXP ngang hoặc cao hơn đập phá cưỡng bức; trận thường và elite vẫn cấp EXP + linh kiện nâng cấp để chiến đấu luôn mang lại sức mạnh tích lũy thật.

### 2.3. Kiểm tra Chống Chỉ số Vô dụng & Chống Chỉ số Quá mạnh
- **Chống `PWR` quá mạnh:** Địch bọc giáp nặng (`PDEF 44+`) và các phân hệ cảm biến/cơ sinh học kháng vật lý trừng phạt lối dồn thuần `PWR` nếu thiếu `TEC` (xuyên mạch/làm lộ `TDEF`) hoặc `FOC` (phản công mở chốt).
- **Chống `AGI` quá mạnh:** Vì cấu trúc **1 lượt chính/vòng** và **`EVA` khóa trần `25%`**, dồn thuần `AGI` không bao giờ tạo vòng lặp hành động vô hạn hay né mọi đòn — `AGI` chỉ giúp chiếm tiên cơ trước đòn báo trước và dẫn nhịp `Chain`.
- **Chống `RES` / `FOC` vô dụng:** `RES` trực tiếp cấu thành `TDEF` (chống đạn xung, hơi lạnh, đòn nhận thức `DREAM`) lẫn kháng `Êm dịu Nhân tạo` và `Khóa Xác Thực`; `FOC` tăng thẳng sát thương Phản công, Đòn Phối hợp (`Chain`) và `CRIT` cho cả đấu sĩ lẫn hỗ trợ.

---

## 3. CÔNG THỨC CHIẾN ĐẤU ĐẦY ĐỦ, TÍNH TAY ĐƯỢC (`[ĐỀ XUẤT 0.2.1]`)

Mọi công thức chỉ dùng nhân/cộng/trừ và làm tròn xuống (`floor`) để kiểm toán minh bạch trên giấy:

1. **Sát thương Vật lý (`DMG_Phys`) & Sát thương Kỹ thuật (`DMG_Tech`):**
   $$\text{DMG}_{\text{Phys}} = \max\!\Big(8,\; \big\lfloor \big((\text{PWR} \times 2 + \text{WpnATK}) \times \text{SkillMult} - \lfloor \text{PDEF} \times (1 - \text{Pen}) \rfloor\big) \times \text{Mods} \times \text{Var} \big\rfloor \Big)$$
   $$\text{DMG}_{\text{Tech}} = \max\!\Big(8,\; \big\lfloor \big((\text{TEC} \times 2 + \text{ToolPWR}) \times \text{SkillMult} - \lfloor \text{TDEF} \times (1 - \text{Pen}) \rfloor\big) \times \text{Mods} \times \text{Var} \big\rfloor \Big)$$
   - Trong đó $\text{Mods} = \text{StaggerMod} \times \text{CritMod} \times \text{GuardMod} \times \text{CounterFOC}$.
   - **Biên độ ngẫu nhiên (`Var`):** Khóa hẹp **`0.95–1.05`** (`±5%`). Kiểm toán mục 8 luôn tính đồng thời **mốc chuẩn (`1.00`)** và **biên bất lợi (`0.95` phe người chơi / `1.05` phe đối thủ)**.
   - **Hệ số chuẩn:** `CritMod = 1.40×` · `StaggerMod = 1.30×` *(kéo dài từ lúc vỡ `STB` tới hết lượt bị hủy của đối thủ — ai có `INIT` cao hơn đối thủ ở vòng kế tiếp vẫn tận dụng được!)* · `GuardMod = 0.60×`.
2. **Thống nhất `EVA` và `Hit%` (không đếm trùng `AGI`):**
   $$\text{EVA}_{\text{thủ}} = \min\!\big(25\%,\; \lfloor \text{AGI}_{\text{thủ}} \times 0.35\% \rfloor\big)$$
   $$\text{Hit\%} = \text{clamp}\!\Big(\text{BaseACC} + \lfloor \text{FOC}_{\text{công}} \times 0.5\% + \text{AGI}_{\text{công}} \times 0.25\% \rfloor - \text{EVA}_{\text{thủ}},\; 75\%,\; 100\%\Big)$$
   - **Luật Chống Thất bại Đạo đức do RNG (Cứng):** **100%** thao tác mục tiêu (`Objective`), cứu hộ, tách sạch (`[TÁCH SẠCH]`), giải cứu ý thức (`Tách Âm Vực` với `The Choir`), đối chứng chứng cứ, gạt cầu dao, xả van, dùng vật tư và `Break Sync` **bỏ qua phép thử `Hit%` và đạt `100%` thành công tất định**.
3. **Thống nhất Kháng Trạng thái (`StatusRES` & `Apply%`):**
   $$\text{StatusRES}_{\text{thủ}} = \min\!\big(75\%,\; \lfloor \text{RES}_{\text{thủ}} \times 1.2\% \rfloor\big)$$
   $$\text{Apply\%} = \text{clamp}\!\Big(\text{BaseStatus\%} + \lfloor \text{TEC}_{\text{công}} \times 0.8\% \rfloor - \text{StatusRES}_{\text{thủ}},\; 10\%,\; 95\%\Big)$$
   - Sau khi hết hiệu lực một trạng thái, mục tiêu nhận **1 vòng Miễn nhiễm Tái áp** (chống khóa cứng bất tận). Nếu mục tiêu đang `Guard`, chia đôi `Apply%`.
   - **Thống nhất quy tắc thời hạn theo 5 nhóm trạng thái (đã xác minh bằng `tools/combat_sim/`):**
     - *Nhóm Cửa sổ / Đánh dấu (`Exposed` 1 vòng, `Điểm Ngắt Khóa Dấu` 3 vòng, `Lộ Mạch` 2 vòng):* Áp ở vòng `R` → **chỉ bắt đầu trừ thời hạn từ cuối vòng `R+1`** (tồn tại đủ `N` vòng trọn vẹn kế tiếp rồi hết và kích `1` vòng miễn nhiễm tái áp).
     - *Nhóm Quá Nhiệt (`Overheat`):* Vượt trần nhiệt ở vòng `R` → lập tức nhận phản chấn `12% Max HP` (giảm còn `8%` nếu có giáp Tiền chiến) & đặt nhiệt về `50%`; **khóa Khe 3 và giảm `-15% PWR/TEC` xuyên trọn vòng `R+1`**, chịu DoT **`8% Max HP`** ở cuối vòng `R+1` rồi giải trừ để dùng lại từ `R+2`.
     - *Nhóm Hồi chiêu (`Break Sync` 1 vòng & `CD` kỹ năng):* Bấm `Break Sync` ở vòng `R` → khóa bật lại Đồng nhịp suốt `R` và `R+1`, mở lại từ `R+2`; kỹ năng `CD k` vòng giảm `1` mỗi cuối vòng.
     - *Nhóm `Stagger` (`Mất Thăng Bằng`):* Vỡ `STB`/giáp ở vòng `R` → hủy lượt gần nhất của đối thủ và duy trì dễ tổn thương `1.30×` cho tới đầu lượt hồi phục kế tiếp của đối thủ đó.
     - *Nhóm Phòng thủ (`Priority Guard`, `Che chắn`, `Thế Phản Công`, `San Tải`):* Chỉ có hiệu lực trong vòng hiện tại `R`, tự đặt lại ở đầu `R+1`.
   - **6 trạng thái chuẩn:** `Mất Thăng Bằng` *(+30% sát thương nhận, hủy đòn nạp lực)* · `Lộ Mạch` *(-25% `TDEF`, 2 vòng)* · `Khóa Xác Thực` *(treo thưởng `UTOPIA`, hạ 50% `WpnATK` nếu không gắn chốt)* · `Êm Dịu Nhân Tạo` *(mờ kỹ năng gắn ký ức đau thương đến khi bật mỏ neo)* · `Quá Nhiệt` *(-15% `PWR`/`TEC` & mất `8% Max HP` cuối vòng trong 1 vòng kế)* · `Trói Chốt` *(không thể đổi vùng vị trí)*.
4. **Tách tuyệt đối `Part HP` vs. `STB` & Khóa Chống Phá Nhầm Đạo Đức (`[TÁCH SẠCH / PHI PHÁ HỦY]`):**
   - **Công thức Sát thương Thế Đứng (`STB_DMG` — tách hoàn toàn khỏi `Part HP`):**
     $$\text{STB\_DMG}_{\text{Phys}} = \lfloor (\text{BaseSTB} + \text{PWR} \times 0.5 + \text{FOC} \times 0.25) \times \text{StaggerSkillMult} \rfloor$$
     $$\text{STB\_DMG}_{\text{Tech}} = \lfloor (\text{BaseSTB} + \text{TEC} \times 0.5 + \text{FOC} \times 0.25) \times \text{StaggerSkillMult} \rfloor$$
     *(Nhãn `BaseSTB` tiêu chuẩn: đòn thường `12`, kỹ năng đánh dấu/cô lập `16–20`, kỹ năng phá thế/khóa trục/phản công `22–24`; `Counter-Break` có `StaggerSkillMult = 1.50×`.)*
   - **Hai kết cục hoàn toàn khác nhau trên cùng một Bộ phận:**
     - **`Part HP → 0` = `Phá Hủy Bộ Phận` (`Broken`):** Gây *Mất Thăng Bằng* ngay và vô hiệu hóa kỹ năng địch, **NHƯNG để lại hậu quả vật lý/đạo đức trong thế giới** (hỏng ray cáng Arc I, gãy trục cột sống Kors Arc II, nứt ống lạnh Arc III).
     - **`STB → 0` = `Lộ Chốt Tạm Thời` (`Exposed`, thời hạn `1 vòng`) → dùng 1 thao tác `[TÁCH SẠCH]` để `Tách Sạch` (`Clean Detach`):** Vô hiệu hóa hoàn toàn bộ phận trong khi **`Part HP` vẫn giữ nguyên `> 0`** (0 thiệt hại vật lý phụ!).
     - **Khóa dấu điểm ngắt dài hạn (`Điểm Ngắt Đã Khóa Dấu`, thời hạn `3 vòng`):** Nếu chưa thể tách ngay trong 1 vòng *Lộ Chốt* (như khi chiến trường bị chia cắt giữa các pha boss), **Lyra** có thể tiêu 1 Hành động Chính (*Đánh Dấu Điểm Ngắt*, `20 TP`) lên bộ phận đang *Lộ Chốt* để nâng cấp thành **`Điểm Ngắt Đã Khóa Dấu` tồn tại trọn `3 vòng`** (chỉ mất sớm nếu đối thủ tốn lượt tự sửa chữa/đặt lại khung) — cho phép giữ cửa sổ `[TÁCH SẠCH]` sạch sẽ sang pha kế tiếp mà không phá luật `Exposed = 1 vòng`.
   - **Cơ chế Khóa Chống Vô Tình Phá Hủy do `CRIT` hoặc `PWR` cao (Bắt buộc):**
     - Mọi kỹ năng mang nhãn **`[TÁCH SẠCH / PHI PHÁ HỦY]`** (*Phản công Mở Chốt*, *Kẹp Khóa Trục*, *Tách Kích Hông*, *Ngắt Mạch Lưng*, *Tách Âm Vực* với `The Choir`, *Rút Chốt Khung*) đều **gây `0` sát thương lên `Part HP`** (chỉ đánh vào `STB` và/hoặc `Body HP` phi sát thương) và **bị khóa trần cứng không bao giờ đưa `Part HP` xuống dưới `1`** ngay cả khi `PWR` đạt trần `Lv 40` hay kích `CRIT 1.40×`! Muốn phá hủy bộ phận có hậu quả (`Part HP → 0`), người chơi phải chủ động chọn kỹ năng đánh phá thông thường / Tiền chiến (và nhận cảnh báo trước với mục tiêu sống).
5. **Công thức `Chain` (`0–3 nấc`) & `Overdrive` (`3 nấc`) chính thức:**
   - **Nạp `Chain` (tối đa `+2 nấc/vòng`, trần `3 nấc`):** `+1 nấc` mỗi lần kích hoạt 1 trong 4 điều kiện: *(a)* `Counter-Break` trúng đòn, *(b)* đưa `STB` mục tiêu về `0`, *(c)* đánh trúng điểm yếu kỹ thuật / áp `Lộ Mạch`, *(d)* hoàn tất *Tái Phân Bổ Nhịp* của Seraphine.
   - **Tiêu `1 nấc Chain` — Đòn Phối hợp (`Combo Follow-up`):** Tốn `1 Reaction` của đồng đội, `0 TP`, gây sát thương theo công thức chuẩn với `SkillMult = 1.00×` nhân thêm `CounterFOC = 1 + FOC × 0.01` (nếu mục tiêu đang *Lộ Chốt* và dùng chiêu `[TÁCH SẠCH]`, tự kích tách sạch không làm giảm `Part HP`).
   - **Tiêu `3 nấc Chain` — Nhịp Bùng Nổ 2 người (`Overdrive`):** Tốn **1 Hành động Chính + `30 TP`** của người khởi xướng và **`1 Reaction` + `20 TP`** của đồng đội (cộng thêm `Nhiệt Tụ` nếu kích hoạt mô-đun Tiền chiến ở Khe 3):
     $$\text{ATK}_{\text{OD}} = (\text{Stat}_1 + \text{Stat}_2) \times 1.6 + (\text{Wpn}_1 + \text{Wpn}_2) \times 0.8$$
     $$\text{DMG}_{\text{OD}} = \max\!\Big(20,\; \big\lfloor (\text{ATK}_{\text{OD}} \times 1.5 - \lfloor \text{DEF} \times (1 - \text{Pen}_{\max}) \rfloor) \times \text{Mods} \times \text{Var} \big\rfloor \Big)$$
6. **Hồi phục, Che chắn / Chia tải (`Anchor Brace`) & Phản công (`Counter-Break`):**
   - **Hồi phục:** $\text{Heal} = \lfloor \text{BaseHeal} + \text{TEC} \times 1.8 \rfloor$ (tất định, không lệch RNG).
   - **Che chắn / Chia tải (`Anchor Brace`):** Hứng đòn đơn thay đồng đội ở hệ số **`0.65×`** (hoặc dùng `1 Reaction` chia đôi đòn nặng giữa 2 người: mỗi người chịu **`0.50×`** sau khi trừ `PDEF` riêng); có thể hấp thụ **`-1` bậc `Tải Khớp`** cho Orin khi đứng cùng vùng.
   - **Phản công (`Counter-Break`):** Trong thế Phản công (`20 TP`), khi trúng đòn đầu tiên của địch trong vòng, giảm sát thương đòn đó còn **`0.65×`** *(các đòn kế tiếp trong cùng vòng sau khi đã xả Reaction trở về `1.00×`)* và tiêu `1 Reaction` phản đòn `0.90–0.95×` nhân `1 + FOC × 0.01`, kèm `STB_DMG × 1.50` *(nhãn `[PHI PHÁ HỦY]` trên bộ phận sống)*.

---

## 4. TÀI NGUYÊN CHIẾN ĐẤU TINH GỌN & THỐNG NHẤT `QUÁ NHIỆT / TẢI KHỚP` `[ĐỀ XUẤT 0.2.1]`

| Tài nguyên | Phạm vi UI | Quy tắc nạp · tiêu · trần thống nhất | Ngoài trận |
|---|---|---|---|
| **`HP` & `TP` (Nhịp Lực)** | 2 thanh gọn/người | Khởi trận `30 TP` (trần `100 TP`). Đánh thường / `Guard`: `+20 TP`; Tương tác Mục tiêu / Đổi đầu công tác: `+10 TP`; Trúng đòn mất HP: `+10 TP`/lần; Đánh trúng điểm yếu kỹ thuật: `+10 TP` (1 lần/lượt). | `TP` đặt lại `30`; **`HP` & vật tư giữ nguyên** xuyên dungeon. |
| **Thanh Cơ chế Riêng *(tối đa 1 ô nhỏ/người)*** | Cạnh chân dung | **1. `Tải Khớp` (Orin `Offline Rig` — thống nhất toàn game):** Tối đa **`2/2`** động tác nặng liên tiếp (*Giữ Nhiệt, Đỡ Móc, Piston Nặng, Chắn Khung Thép*). Chạm `2/2`, mọi động tác nặng **bị khóa cứng cho tới khi xả áp** (chống kẹt khớp bất ngờ và khớp luật cứng Arc II–III); tốn 1 Hành động Chính không nặng (*Xả Áp Khớp*, có thể kèm đánh thường hoặc giữ vị trí) để hồi về `0/2` (hoặc Kael dùng `Anchor Brace` hấp thụ `-1` bậc).<br>**2. `Nhiệt Tụ` (Mô-đun Tiền chiến Khe 3 — thống nhất §3 & §4):** Mỗi lần xả Tiền chiến tăng `+40%` (Kael) hoặc `+45%` (Orin), giảm `-3%` mỗi `10 TEC` (tối đa `-15%`). Mỗi vòng **không** xả Tiền chiến tự nguội `-25%` (hoặc dùng vật tư làm mát `-50%`). **Ngưỡng `Quá Nhiệt` (`> 100%`):** Lập tức mất **`12% Max HP`** phản chấn + **khóa mô-đun Khe 3 trong 1 vòng** + dính trạng thái **`Quá Nhiệt`** (`-15% PWR/TEC` và mất `8% Max HP` cuối vòng trong 1 vòng), sau đó `Nhiệt Tụ` hạ về `50%`. | `Tải Khớp` & `Nhiệt Tụ` tự về `0` sau trận; độ mòn `Ngoại tuyến` bảo trì tại trạm nghỉ. |
| **`Nhịp Tổ Hợp (Chain)`** | 1 thanh chung (`0 → 3 nấc`) | Nạp tối đa `+2 nấc/vòng`. Tiêu `1 nấc` cho **Đòn Phối hợp**; tiêu `3 nấc` cho **Overdrive 2 người** (xem công thức §3.5). | Đặt lại `0` giữa trận (giữ `1 nấc` khi qua pha boss). |
| **`Tải Hạ Tầng (Environment Load)`** | Chỉ hiện ở trận lớn/boss | Thang dây chuyền lò ép, độ kín ống lạnh, đồng hồ `20:00` + nhiệt dàn lạnh. | Ẩn ở trận thường để UI gọn sạch. |

---

## 5. LUẬT GIAO CHIẾN & CƠ CHẾ PHIÊN `DREAM` `[ĐỀ XUẤT 0.2]`

### 5.1. Ba nhóm Đối thủ & Quy tắc Sát thương / Bung Toàn Lực
| Nhóm đối thủ | Ví dụ tiêu biểu | Khi `HP → 0` | Quy tắc bung toàn lực & Cảnh báo đạo đức |
|---|---|---|---|
| **Con người** | Bảo vệ 5 tập đoàn, công nhân khung trợ lực, lính `SENTINEL` | **`Đánh Hạ / Vô Hiệu Hóa`** *(bất tỉnh/mất sức chiến đấu, không tử vong)* | Với công cụ phi sát thương chuẩn, người chơi thoải mái dùng kỹ năng mạnh mà không giết nhầm. Các mục tiêu kẹt trong máy sống (như *Khung Tự Hành Không Phản Hồi* ở Arc II) hiển thị đường nối sinh hiệu màu xanh cảnh báo không được đập vỡ khoang ngực. |
| **Máy móc & Hạ tầng không người lái** | *Máy Kiểm Định Tải Tiền Chiến (`L-S03`)*, *Trụ Escrow*, *Cỗ Trườn Hàn Lạnh*, phân hệ **`ARGUS`**, tay máy VITA | **`Phá Hủy`** *(nổ vỡ linh kiện, rơi phụ tùng)* | **100% tự do bung toàn lực** (tụ nhiệt Tiền chiến, Piston hạng nặng, `Overdrive` 3 nấc!) — mang lại nhịp xả stress và cảm giác sức mạnh JRPG rõ rệt. Chỉ những máy đang nối dây sinh mệnh con người (máy tim Nia, dàn lạnh `Matrix`) mới có đường dây cảnh báo không được đập vỡ bừa. |
| **Cơ sinh học & Thực thể Nhận thức** | Mô sống bỏ ngỏ VITA, `The Unfinished`, `The Echo`, `The Choir`, `The Nameless`, `The Witness` | Tách rạch ròi theo bản thể | **Vô thức / Dữ liệu (`The Unfinished`, `The Echo`, mô tự động VITA):** Bung toàn lực phá hủy tự do. **Ý thức thật có tư cách đạo đức (`The Choir`, `The Nameless`):** Khóa chặn vô tình giết ở `1 HP`; chỉ có thể chủ động phá hủy `The Choir` sau hộp cảnh báo bản thể xác nhận lần hai (hậu quả 4 ghế trống), luôn có đường giải cứu `100% Hit` khả thi cho đội 3 người. |

### 5.2. Luật Riêng trong Phiên `DREAM` (Arc VI–VII)
Mọi trận nhận thức chỉ diễn ra trong **trạm `DREAM` có dây** (kể cả `The Witness` tại Khoang Kiểm định tiền Buồng Lõi `B04` Arc VII), luôn hiện đồng hồ `20:00`, nhiệt dàn lạnh và người giám sát ngoài kính.
- **Nấc 0 — Tách biệt (Mặc định):** Ra lệnh riêng từng thành viên (3 hoặc 4 người); **mọi trận đều được thiết kế thắng sạch ở Nấc 0 mà không cần đồng bộ**.
- **Nấc 1 — Đồng nhịp (`Sync Link`, Arc VI — đã duyệt hướng giải phóng cả 2 Hành động Chính):**
  - *Cơ chế & Giới hạn:* Tự nguyện kích hoạt giữa **2 nhân vật** (`0 TP` khi bật, **tối đa 1 lần kích hoạt/vòng**). Khi đòn áp lực kép đánh tới, cặp đôi gộp thành **1 Phản ứng phòng thủ chung** (`0.70×` sát thương mỗi người, tiêu **`1 Reaction` của CẢ HAI nhân vật** trong vòng đó nên không thể đồng thời bật *Phản công* hay *Chain Follow-up* trong cùng vòng), **giải phóng trọn cả 2 Hành động Chính** của cặp đôi để tấn công hoặc thao tác mục tiêu ngay trong vòng.
  - *`TP` ròng:* Khi phản ứng chung kích hoạt, mỗi nhân vật nhận **`+15 TP` ròng từ Đồng nhịp** (cộng thêm `+10 TP` tiêu chuẩn nếu trúng đòn mất HP = `+25 TP` gộp).
- **Nấc 2 — Phối hợp hoàn hảo (`Unified Command`, Arc VII `A03`):** Tự nguyện kích hoạt cho cả đội (`0 TP` khi bật); gộp thành 1 lệnh chung đi đầu vòng (`INIT +99`), tăng `+20%` hiệu quả kỹ năng và miễn phí `1` Đòn Phối hợp mỗi vòng — đổi lại lời thoại chiến đấu bắt đầu lẫn ranh giới cá nhân.
- **Nút `Tách Riêng (Break Sync)` & Chống lạm dụng bật/tắt:** Luôn sáng ở vị trí cố định, **`0 TP`, miễn phí tức thời (`0` Hành động Chính, `0` Reaction)**, không phạt thua và **tuyệt đối không gắn thanh tha hóa hay hình phạt đạo đức trực tiếp khi dùng thử Đồng nhịp**. Để chống lạm dụng bật/tắt liên tục mỗi vòng nhằm bào thưởng `+15 TP`, sau khi bấm `Break Sync`, cặp đôi có **thời gian hồi `1 vòng` trước khi được bật lại `Đồng nhịp`**. Phân biệt tuyệt đối với **`Physical Isolation`** (gạt cầu dao cam ngoài phòng máy cắt 100% tín hiệu Core) và **`Emergency Exit`** (kết thúc hoàn toàn phiên).

---

## 6. BA DÒNG TRANG BỊ NỀN (`UTOPIA · NGOẠI TUYẾN · TIỀN CHIẾN`) `[ĐỀ XUẤT 0.2]`

Mỗi nhân vật có **3 khe trang bị** (*Khe 1: Công cụ Chính · Khe 2: Khung/Phụ kiện Đỡ · Khe 3: Mạch/Chốt Phụ trợ*) cho phép phối hợp lai tự do. **Quy tắc Khe 3 & tương tác Tiền chiến thống nhất:** *(a)* Bật/tắt **Lõi Tiền chiến đã lắp ở Khe 3** miễn phí (`0` lượt đổi vũ khí); *(b)* Bật **Chốt Cách Ly Cơ Học** giữa trận tốn **1 Hành động Chính** (`0 TP → +10 TP`), còn **chốt tích hợp sẵn trên vũ khí** tự động kích hoạt không tốn lượt; *(c)* **Thay mô-đun Khe 3** chỉ thực hiện ngoài trận; *(d)* **Vũ khí Tiền chiến Khe 1** tự sinh nhiệt và tự xuyên giáp — nếu lắp thêm Lõi Tiền chiến Khe 3 và kích *Xả Quá Áp*, `Pen` lấy `max(Pen_Khe1, Pen_Khe3) + 5%` (trần `45%`) và chỉ cộng thêm `+10% Heat` phụ trội thay vì nhân đôi nhiệt. Cả ba dòng đều có vai trò đỉnh cao tới tận Arc VII:

| Dòng trang bị | Hệ số nền so với chuẩn | Lợi thế chiến thuật đặc hữu | Rủi ro & Cái giá thực | Vì sao đáng dùng tới cuối game (Arc VII) |
|---|---|---|---|---|
| **`UTOPIA`** *(Cấp phép)* | `WpnATK 1.00×` · **`+15% AGI & FOC`** · **`-5 TP`** chi phí kỹ năng | Tự động quét điểm yếu/bộ phận V1; tốc độ ra đòn, tỷ lệ `CRIT` và nhịp `Chain` mượt nhất game. | Dưới `Khóa Xác Thực` (`AURUM` Arc IV, `SENTINEL` Arc V, `ARGUS`) mất toàn bộ thưởng và tụt còn **`50% WpnATK`** — trừ khi lắp **Chốt Cách Ly Cơ Học** ở khe 3 (giữ **`75% WpnATK`**) hoặc dùng vũ khí có chốt tích hợp. | Sau khi phá trạm áp chế `ARGUS` hoặc chiến đấu trong `MNEMOS`/`ELYSIUM` (Arc VI–VII), đây vẫn là bộ khung tốc độ–chí mạng–tiết kiệm `TP` mạnh nhất. |
| **`Ngoại tuyến`** *(Tự chủ)* | `WpnATK 1.00×` · **`+15% VIT & RES`** · **`-3 AGI`** | **Miễn nhiễm `100%` `Khóa Xác Thực` hành chính & khóa sóng tập đoàn**; `+20%` hiệu quả giữ tải/khóa trục *(lưu ý: không tự động miễn nhiễm tác động nhận thức `DREAM` — vẫn cần `RES`, Cuộn Băng Analog và kỹ năng Lyra)*. | Hành động chậm hơn trên thanh lượt; tích độ mòn cần bảo trì dầu/gioăng giữa các chặng; phụ thuộc `Tải Khớp` với khung nặng. | Lựa chọn vững chắc nhất cho tuyến đầu che chắn (`Kael` / `Orin`) xuyên mọi vùng phong tỏa, `ARGUS` và trận kéo dài ở Buồng Lõi. |
| **`Tiền chiến`** *(Di sản)* | **`WpnATK 1.25×`** · **`35% Xuyên giáp`** | Xuyên thẳng giáp công nghiệp nặng (`PDEF 40+`), phá vách `ARGUS`, bẻ giáp cơ sinh học dày và tạo những pha dồn sát thương bùng nổ nhất. | Mỗi đòn xả nặng tích **`+40–45% Nhiệt Tụ`** (giảm nhẹ theo `TEC`); vượt `100%` gây **`Quá Nhiệt`** (`-12% Max HP` + khóa mô-đun 1 vòng); rủi ro phá hỏng hạ tầng dân sự gần đó. | Vũ khí diệt máy móc, elite cơ khí và phân hệ giáp dày không thể thay thế từ Arc II tới tận `ARGUS` và Buồng Lõi Arc VII. |

---

## 7. BỘ CHỈ SỐ MẪU 4 NHÂN VẬT & HAI HƯỚNG BUILD/NGƯỜI `[ĐỀ XUẤT 0.2]`

*(Giá trị dưới đây là chỉ số gốc chưa tính trang bị tại 3 mốc: **Đầu game `Lv 5` [Arc I–II]** · **Giữa game `Lv 20` [Arc IV–V]** · **Cuối game `Lv 35` [Arc VI–VII]**. Cây kỹ năng chi tiết triển khai ở **Đợt 3b**.)*

| Nhân vật | Mốc cấp | `VIT` | `PWR` | `AGI` | `TEC` | `RES` | `FOC` | `Max HP` | `PDEF` / `TDEF` nền | Lý do thiết kế & Hai hướng Build khả thi |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **Kael Ryn** *(Vanguard / Counter-Tank)* | `Lv 5` | 16 | 14 | 13 | 10 | 12 | 15 | 312 | 12 / 11 | **Cân bằng `VIT–PWR–FOC`:** Chụm đòn tuyến đầu và đọc nhịp phản kích.<br>• **Build A (*Counter-Break*):** Ưu tiên `FOC + AGI` + đồ `UTOPIA` có chốt cơ học → mồi đòn, bật phản công mở *Lộ Chốt* & nạp `Chain` cực nhanh.<br>• **Build B (*Anchor Brace*):** Ưu tiên `VIT + RES` + đồ `Ngoại tuyến` → che chắn, chia tải giảm `Tải Khớp` cho Orin & giữ mục tiêu sống. |
| | `Lv 20` | 34 | 30 | 28 | 20 | 26 | 32 | 648 | 27 / 23 | |
| | `Lv 35` | 52 | 46 | 43 | 30 | 40 | 49 | 984 | 41 / 35 | |
| **Lyra Voss** *(Tech Breaker / Anchor Support)* | `Lv 5` | 11 | 8 | 14 | 18 | 16 | 13 | 252 | 8 / 17 | **Đỉnh `TEC–RES` + `AGI` tốt:** HP mỏng nhưng là chìa khóa cô lập mạch, hồi phục và trụ vững trong `DREAM`.<br>• **Build A (*Circuit Isolate*):** Ưu tiên `TEC + AGI` → đánh sớm cắt nguồn phụ, áp *Lộ Mạch* và tách bộ phận sạch.<br>• **Build B (*Pulse Anchor*):** Ưu tiên `RES + TEC` → hồi phục/ổn định hạ tầng, giải *Êm Dịu Nhân Tạo* và chống sốc nhiệt/hiệu ứng diện rộng. |
| | `Lv 20` | 24 | 16 | 30 | 38 | 34 | 28 | 528 | 19 / 36 | |
| | `Lv 35` | 36 | 24 | 46 | 58 | 52 | 44 | 792 | 28 / 55 | |
| **Orin Kade** *(Heavy Breaker / Load Rigger)* | `Lv 5` | 19 | 18 | 9 | 10 | 12 | 12 | 348 | 15 / 11 | **Đỉnh `VIT–PWR`, `AGI` thấp:** Cỗ xe tăng cơ khí miễn nhiễm khóa mạng, đánh sau nhưng cực nặng.<br>• **Build A (*Hydraulic / Pre-War Shatter*):** Ưu tiên `PWR + FOC` + đầu **Piston** & lõi `Tiền chiến` → xuyên giáp phá hủy máy móc/elite cực nhanh, quản lý nhịp `Tải Khớp` & `Nhiệt Tụ`.<br>• **Build B (*Load Rigging*):** Ưu tiên `VIT + RES` + đầu **Kẹp / Cáp** `Ngoại tuyến` → ghì khung địch, kéo ngã từ xa và bảo toàn hạ tầng dân sự. |
| | `Lv 20` | 40 | 38 | 19 | 20 | 26 | 27 | 720 | 32 / 23 | |
| | `Lv 35` | 62 | 58 | 29 | 30 | 40 | 41 | 1104 | 49 / 35 | |
| **Seraphine Dune** *(Tactician / Turn Manipulator · Từ Arc IV)* | `Lv 5`* | 10 | 9 | 16 | 16 | 13 | 16 | 240 | 8 / 14 | **Đỉnh `AGI–FOC–TEC`, HP mỏng nhất:** Luôn đi đầu vòng định hình chiến trường *(chỉ số `Lv 5` làm mốc tham chiếu đường cong; gia nhập thực tế từ Arc IV ~`Lv 17–20`)*.<br>• **Build A (*Turn Reallocate*):** Ưu tiên `AGI + FOC` → đảo lượt đẩy Orin/Kael lên trước đòn địch, đóng băng nguồn phụ và xoay `Chain` 3 nấc.<br>• **Build B (*Contingency Reserve*):** Ưu tiên `TEC + RES` → bảo toàn đồ `UTOPIA` trước khóa quyền, cấp lá chắn/cầu chuyển mạch cho hạ tầng dân sự. |
| | `Lv 20` | 22 | 18 | 35 | 34 | 28 | 33 | 504 | 17 / 31 | |
| | `Lv 35` | 34 | 27 | 54 | 52 | 43 | 50 | 768 | 27 / 47 | |

- **Cơ chế Kế thừa khi Seraphine vắng mặt (Arc V–VII — thống nhất 1 người giữ/trận):** Đúng `1` thành viên trong nhóm còn lại (Kael, Lyra hoặc Orin) lắp **Thiết bị Đối soát Cầm tay** ở Khe 3 **ngoài trận** (không có luật chuyển tay giữa trận nên không bao giờ có 2 người cùng kích hoạt thiết bị này trong cùng một trận đấu), mở đúng hai lệnh rút gọn tính theo `TEC` người giữ: **`Đóng Băng Bảo Lãnh` (`20 TP`)** và **`Cầu Chuyển Mạch` (`25 TP`)** — mất *Tái Phân Bổ Nhịp* toàn phần nên mất lợi thế đảo lượt, bù một phần bằng trợ chiến ngoài lượt của Vela/Solen.

---

## 8. KIỂM CHỨNG NỀN BẰNG NĂM BẢNG NHẬT KÝ TỪNG VÒNG (`1.00` VS. BIÊN BẤT LỢI `0.95/1.05`) `[ĐỀ XUẤT 0.2.1]`

*(Tất cả số liệu dưới đây đã được tính và kiểm tra chéo bằng mã Python theo đúng công thức Mục 3–4 ở cả **mốc chuẩn `Var = 1.00`** và **biên bất lợi `0.95` phe người chơi / `1.05` phe đối thủ**, chưa tính `CRIT` ngẫu nhiên. Kết quả chỉ xác minh tính kín kẽ đại số trên giấy của 5 kịch bản mẫu — **không tuyên bố thắng 100%, không tuyên bố miễn nhiễm softlock hay đã cân bằng toàn game** trước khi kiểm thử mô phỏng đa kịch bản ở Đợt 3d–3f.)*

### 8.1. Kiểm chứng 1 — Trận thường đầu game (`Arc I · Lv 3` · Kael + Lyra · Đã đồng bộ `tools/combat_sim` 3d.2a)
- **Đội hình (`Lv 3`):** **Lyra** (`INIT 13`, `HP 224`, `TEC 16`, `FOC 12`, `PDEF 15`, `Tool 16`, `TP 30`) · **Kael** (`INIT 12`, `HP 272`, `PWR 12`, `FOC 13`, `PDEF 21`, `Wpn 18`, `TP 30`).
- **Đối thủ:** `Bảo vệ #1` (`INIT 11`, `HP 110`, `STB 45`, `PDEF 16`, `TDEF 12`, **`PWR 14`, `Wpn 18`** → `PATK 46`) · `Bảo vệ #2` (`INIT 10`, như `#1`) · `Tay máy Khử trùng` (`INIT 9`, `Part HP 90`, `STB 40`, `PDEF 20`, `TDEF 10`, `PWR 18`, `Wpn 18`).

| Vòng | Thứ tự `INIT` & Hành động chính / Phản ứng | `HP` · `TP` (Trước → Sau · Chuẩn `1.00` \| `0.95/1.05`) | `Chain` · `STB` · `Part HP` · Đối thủ |
|---|---|---|---|
| **V1** | **Lyra (13):** *Cô lập Mạch `1.40×`* (`-20 TP`, `+10` yếu) vào Tay máy (`57 \| 54 DMG`, *Lộ Mạch*). **Kael (12):** *Thế Phản công* (`-20 TP`) chắn trước Lyra. **G1 (11):** Đánh Kael (`16 \| 17 DMG`) → **Kael (Reaction):** *Phản công* (`27 \| 25 DMG`, `STB 49/45` → **Mất Thăng Bằng!**). **G2 (10):** Đánh Kael (`25 \| 26 DMG`). **Tay máy (9):** Quét Kael (`49 \| 51 DMG`). | **Kael:** HP `272→182 \| 178` · TP `30→40` *(30−20+10+10+10)*<br>**Lyra:** HP `224→224` · TP `30→20` | `Chain 0→2` · `Tay máy`: `33 \| 36/90 HP` · `G1`: `83 \| 85/110 HP` (**Stagger**) · `G2`: `110/110 HP` |
| **V2** | **Lyra (13):** *Đánh thường* (`+20 TP`) Tay máy (`41 \| 38 DMG` → **Phá hủy Tay máy!**). **Kael (12):** *Dùi cui Xung chấn* (`-25 TP`) vào `G1` đang Stagger (`50 \| 47 DMG`) + **Lyra (Reaction, tiêu `1 Chain`):** *Đòn Phối hợp* (`52 \| 49 DMG` → **Vô hiệu hóa `G1`!**). **G2 (10):** Đánh Kael (`25 \| 26 DMG`). | **Kael:** HP `182→157 \| 178→152` · TP `40→25`<br>**Lyra:** HP `224→224` · TP `20→40` | `Chain 2→1` · `Tay máy`: **Phá hủy (`0`)** · `G1`: **Hạ (`0`)** · `G2`: `110/110 HP` |
| **V3** | **Lyra (13):** *Cô lập Mạch `1.40×`* (`-20 TP`, `+10` yếu) vào `G2` (`55 \| 52 DMG`, *Lộ Mạch*). **Kael (12):** *Dùi cui Xung chấn* (`-25 TP`) vào `G2` (`38 \| 36 DMG`) + **Lyra (Reaction, tiêu `1 Chain`):** *Đòn Phối hợp* (`56 \| 53 DMG` → **Vô hiệu hóa `G2`!**). | **Kael:** HP **`157 \| 152`** · TP `25→0`<br>**Lyra:** HP `224` · TP `40→30` | `Chain 1→2→1` · `G2`: **Hạ (`0`) — THẮNG V3** ở cả `1.00`, `0.95/1.05` & `seeded_rng`! |

- **Rủi ro thất bại & Phục hồi:** Không tốn vật tư nếu che chắn đúng; nếu Kael bỏ che chắn để `2 Bảo vệ` (`31\|32 × 2`) + `Tay máy` (`55\|58`) dồn thẳng Lyra (`224 HP`), Lyra mất **`117 \| 122 DMG` ngay V1** và gục ở V2 nếu không hồi phục. Hồi ngoài trận: 1 kỹ năng hồi của Lyra (`~80 HP`) hoặc 1 gói sơ cứu.

### 8.2. Kiểm chứng 2 — Elite cơ khí bung toàn lực (`Arc II L-S03 · Lv 8` · Đã chốt `Cô Lập Mạch 1.40×` & `Elite PATK 82`)
- **Đội hình (`Lv 8`):** **Lyra** (`INIT 17`, `HP 300`, `TEC 22`, `PDEF 20`, `Tool 24`) · **Kael** (`INIT 16`, `HP 372`, `PWR 17`, `TEC 12`, `PDEF 30`, Khe 1 `Wpn 26` + Khe 3 Tiền chiến `+6 Wpn = 32, Pen 35%, +37% Heat`) · **Orin** (`INIT 11`, `HP 420`, `PWR 22`, `TEC 12`, `PDEF 36`, Khe 1 `Offline Piston Wpn 30` + Khe 3 Tiền chiến `+8 Wpn = 38, Pen 35%, +42% Heat`). *(Bật/tắt Khe 3 miễn phí `0` lượt đổi vũ khí.)*
- **Đối thủ (Máy không người lái):** *Máy Kiểm Định Tải Tiền Chiến* (`INIT 14`, `Lõi HP 580`, **`PWR 25, Wpn 32 → PATK 82`**, `PDEF 30`, `TDEF 26`; `Giáp Trước Part HP 220`, `PDEF 44`, `TDEF 22`, `STB 85`; `AoE Shockwave 1.15×`, `Slam 1.50×`).

| Vòng | Thứ tự `INIT` & Hành động chính / Phản ứng | `HP` · `TP` · `Heat` · `Tải Khớp` (`1.00 \| 0.95/1.05`) | `Chain` · `Part HP` · `Lõi HP` · Địch |
|---|---|---|---|
| **V1** | **Lyra (17):** *Cô lập Mạch `1.40×`* (`-20 TP`, `+10` yếu) vào Lõi (`69 \| 65 DMG`, *Lộ Mạch* `2 vòng`: V2–V3). **Kael (16):** *Xả Tụ Tiền chiến* (`-30 TP`, `+37% Heat`) vào Giáp (`67 \| 63 DMG`). **Elite (14):** *AoE Shockwave* → Kael `-64 \| 67`, Lyra `-74 \| 78`, Orin `-58 \| 61` *(cả 3 `+10 TP`)*. **Orin (11):** *Piston Nhiệt Tiền chiến `1.65×`* (`-35 TP`, `+42% Heat`, `JS 1/2`) vào Giáp (`107 \| 101 DMG`). | **K:** `372→308\|305`, TP `30→10`, H `37%`<br>**L:** `300→226\|222`, TP `30→30`<br>**O:** `420→362\|359`, TP `30→40→5`, H `42%`, JS `1/2` | `Ch 0→1` · `Giáp`: `46 \| 56/220` · `Lõi`: `511 \| 515/580` |
| **V2** | **Lyra (17):** *Cô lập Mạch `1.40×`* (`-20 TP`, `+10` yếu) vào Giáp (`79 \| 75 DMG` → **phá vỡ Giáp Trước ở cả hai mức Variance! Kích `Stagger` hủy `Slam`, `Chain +2 → 3`!**). **Kael (16):** Chuyển mục tiêu sang **Lõi Stagger** bằng *Đánh thường* (`+20 TP`, `39 \| 37 DMG`, cuối vòng nguội `-25% H`). **Elite (14):** *Bị hủy lượt*. **Orin (11):** *Xả Áp Khớp + Đánh thường* (`+20 TP`, `JS→0/2`, `57 \| 54 DMG`, cuối vòng nguội `-25% H`). | **K:** `308\|305`, TP `10→30`, H `12%`<br>**L:** `226\|222`, TP `30→20`<br>**O:** `362\|359`, TP `5→25`, H `17%`, JS `0/2` | `Ch 1→3` · `Giáp`: **Phá hủy (`0`)** · `Lõi`: `415 \| 424/580` (**Stagger**) |
| **V3** | **Lyra (17):** *Đánh thường* (`+20 TP`) vào Lõi Stagger+Lộ Mạch (`63 \| 60 DMG`). **Kael (16) + Orin (Reaction):** Tiêu **`3 Chain` Overdrive** (*Kael `-30 TP, +37% H`* + *Orin `-20 TP, +42% H`*, `Pen 35%`, Stagger `1.3×`) → **`206 \| 195 DMG`**! **Elite (14):** Hồi Stagger, tung *Slam* vào Orin (`-87 \| 91 DMG`, Orin `+10 TP`). **Orin (11):** *Đánh thường Offline* (`+20 TP`, `44 \| 41 DMG`, không nguội V3 vì đã xả Khe 3 trong Overdrive!). *(Cuối V3 hết hạn `Lộ Mạch`.)* | **K:** `308\|305`, TP `30→0`, H `49%`<br>**L:** `226\|222`, TP `20→40`<br>**O:** `362→275\|268`, TP `25→5→15→35`, H `59%`, JS `0/2` | `Ch 3→0` · `Lõi`: `102 \| 128/580` |
| **V4** | **Lyra (17):** *Cô lập Mạch `1.40×`* (`-20 TP`, `+10` yếu) vào Lõi (`69 \| 65 DMG` do `Lộ Mạch` hết hạn cuối V3). **Kael (16):** *Đánh thường* (`+20 TP`, `30 \| 28 DMG` → Lõi còn **`3 \| 35 HP`**). **Elite (14):** Tung *Slam* vào Orin (`-87 \| 91`, `+10 TP`). **Orin (11):** *Piston Ngoại tuyến* Khe 1 (`-30 TP`, `JS 1/2`, **`81 \| 76 DMG`** → **Phá hủy Lõi!** Cuối vòng cả Kael & Orin nguội `-25% H`). | **K:** `308\|305`, TP `20`, H `24%`<br>**L:** `226\|222`, TP `30`<br>**O:** **`188 \| 177 HP`**, TP `15`, H **`34%`** | `Ch 0→1` · **THẮNG V4** ở cả `1.00`, `0.95/1.05` & `seeded_rng`! |

- **Rủi ro quá nhiệt & thất bại:** Nếu V4 Orin tham xả Tiền chiến (`59% + 42% = 101% > 100%`), dính **`Quá Nhiệt`** (`-50 HP` phản chấn + khóa Khe 3 & `-15% PWR/TEC` trọn V5 + `-8% HP` DoT cuối V5); nếu không phá Giáp trước V2, Elite `Slam` nhắm Lyra đẩy cô xuống ngưỡng nguy hiểm.

### 8.3. Kiểm chứng 3 — Trận Kors Venn (`Arc II C02–C04 · Lv 9`) đối chiếu đủ **6 vòng / 18 hành động** (Build A vs. Build B — **Tách Sạch qua `STB = 0`, `Part HP` nguyên vẹn 100%!**)
- **Đội hình (`Lv 9`):** **Lyra** (`INIT 18`, `HP 320`, `TEC 23`, `FOC 17`, `Tool 26`) · **Kael** (`INIT 17`, `HP 392`, `PWR 18`, `FOC 19`, `PDEF 32`, `Wpn 28`) · **Orin** (`INIT 12`, `HP 440`, `PWR 23`, `FOC 16`, `PDEF 37`, `Wpn 32`).
- **Kors Venn (`INIT 15`):** `PDEF 30`, `TDEF 22`, `PWR 28`, `Wpn 32`; **Bộ kích hông** (`Part HP 170` · `STB 55`) · **Van mạch lưng** (`Part HP 150` · `STB 50`); chuẩn hóa hệ số quét nhóm quá khích `C03` = **`0.80×`** trên cả 2 build. **Bảo vệ đạo đức:** Kỹ năng `[TÁCH SẠCH / PHI PHÁ HỦY]` gây `0` sát thương lên `Part HP`.

#### Bảng 8.3a — Build A: *Counter-Break* (Kael) + *Piston* (Orin) *(Đủ 6 vòng khớp Arc II Bảng 3.1a & `ObjectiveState`)*
| Vòng | Hành động chính (`INIT 18 → 17 → 15 → 12`) & Phản ứng | `HP` · `TP` · `Tải Khớp` (`1.00 \| 0.95/1.05`) | `Chain` · `STB` · `Part HP` · Mục tiêu |
|---|---|---|---|
| **`C02` V1** | **L:** Đọc áp suất (`+10 TP`). **K:** Mở đường + dựng *Thế Phản công* (`-20 TP`). **Kors (15):** Quét gậy `1.35×` vào Kael (`-56 \| 59`, `+10 TP`) → **K (Reaction):** *Phản công Mở Chốt* `[PHI PHÁ HỦY]` (`36 \| 34` Body DMG, **`STB 56/55 → 0 LỘ CHỐT`**, **`Part HP 170/170`**). **O:** Dùng Piston đẩy bệ kích phụ (`+10 TP`). | **K:** `392→336\|333`, TP `30→20`<br>**L:** `320`, TP `40` · **O:** `440`, TP `40`, JS `0/2` | `Ch 1` · `Bộ kích`: **`STB 0 (LỘ CHỐT)`**, **`Part HP 170/170`** |
| **`C02` V2** | **L:** Khoanh dấu chốt vai rách (`+10 TP`). **K:** Đẩy thợ kỹ thuật (`+20 TP`). **Kors (15):** Quét nhẹ `1.0×` vào Kael (`-56 \| 59`, `+10 TP`). **O:** **Giữ nhiệt `1/2`** (`-25 TP`, JS `1/2`) + Piston **`[TÁCH SẠCH]`** kích hông đang *Lộ Chốt* (**`Part HP 170/170` nguyên vẹn**). | **K:** `336→280\|274`, TP `20→50`<br>**L:** `320`, TP `50` · **O:** `440`, TP `40→15`, JS `1/2` | `Bộ kích`: **TÁCH SẠCH (`170/170`)** · Giữ nhiệt `1/2` |
| **`C03` V1** | **L:** Cách ly tủ Edda `1/2` (`+10 TP`). **K:** Trình **phiếu định mức** (`+10 TP`). **Cầu trục trượt:** **O** *Chắn Khung Thép* **Đỡ móc** (`-15 TP`, JS `2/2`, `-44 \| 46`, `+10 TP`). | **K:** `280\|274`, TP `60`<br>**L:** `320`, TP `60` · **O:** `440→396\|394`, TP `10`, JS `2/2` | Tủ `1/2` · Phiếu **Đã trình** · Móc **Đã đỡ** |
| **`C03` V2** | **L:** Cách ly tủ Edda `2/2` (`+10 TP`, **khóa sạch Edda!**). **K:** Che chắn nhóm quá khích `0.80×` (`-20 TP`, `-24 \| 25`, `+10 TP`). **O:** **Hồi khớp tay** (`+20 TP`, JS `→0/2`). | **K:** `280→256\|249`, TP `50`<br>**L:** `320`, TP `70` · **O:** `396\|394`, TP `30`, JS `0/2` | Tủ **Khóa sạch (`2/2`)** |
| **`C04` V1** | **L:** Đặt **dự thảo an toàn** (`+10 TP`). **K:** Cắt mạch khung êm (`-20 TP`). **O:** **Giữ nhiệt `2/2`** (`-25 TP`, JS `1/2`). | **K:** `256\|249`, TP `30`<br>**L:** `320`, TP `80` · **O:** `396\|394`, TP `5`, JS `1/2` | Dự thảo + Cắt mạch + Giữ nhiệt `2/2` |
| **`C04` V2** | **K:** **Giữ tải thay** dưới móc (`-20 TP`). **O:** **Rút chốt cứu vai Kors** (`+10 TP`). **L:** Kiểm tra vết rách vai (`+10 TP`). | **K:** `256\|249`, TP `10`<br>**L:** `320`, TP `90` · **O:** `396\|394`, TP `15`, JS `1/2` | **THẮNG SẠCH 6 VÒNG** (`Part HP 170/170`, 0 hậu quả xấu!) |

#### Bảng 8.3b — Build B: *Anchor Brace* (Kael) + *Kẹp Khóa Trục* (Orin) *(Đủ 6 vòng khớp `ObjectiveState` & `Lyra TP 30` cuối V6)*
| Vòng | Hành động chính (`INIT 18 → 17 → 15 → 12`) & Phản ứng | `HP` · `TP` · `Tải Khớp` (`1.00 \| 0.95/1.05`) | `Chain` · `STB` · `Part HP` · Mục tiêu |
|---|---|---|---|
| **`C02` V1** | **L:** Quét chốt vai & mạch lưng (`+10 TP`, `STB 31/50`). **K:** *San tải dự phòng* (`-20 TP`). **Kors (15):** Dồn lực `1.45×` vào Orin → **K (Reaction):** *San tải `0.50×`* (Orin `-45 \| 47`, Kael `-47 \| 50`, cả hai `+10 TP`). **O:** **Giữ nhiệt `1/2` + Kẹp khóa ngang** `[TÁCH SẠCH]` (`-25 TP`, JS `1/2`, **`STB → 0/50 LỘ CHỐT`**, **`Part HP 150/150`**). | **K:** `392→345\|342`, TP `30→20`<br>**L:** `320`, TP `40`<br>**O:** `440→395\|393`, TP `30→15`, JS `1/2` | `Ch 1` · `Van lưng`: **`STB 0 (LỘ CHỐT)`**, **`Part HP 150/150`** |
| **`C02` V2** | **L:** *Đánh Dấu Điểm Ngắt* (`-20 TP`) → **`Điểm Ngắt Khóa Dấu` (`3 vòng`: còn hiệu lực hết `C04` V1!)**. **K:** Trụ giữ trục (`-20 TP`, đỡ Kors `-36 \| 38`, `+10 TP`). **O:** **Hồi khớp sớm** (`+20 TP`, JS `→0/2`). | **K:** `345→309\|304`, TP `10`<br>**L:** `320`, TP `20` · **O:** `395\|393`, TP `35`, JS `0/2` | `Van lưng`: **Khóa Dấu (`3/3 vòng`)** |
| **`C03` V1** | **L:** Cách ly tủ Edda `1/2` (`+10 TP`). **K:** *Canh cầu dao tổng 1/2* (`Priority Guard +20 TP`, mob `0.80×` `-23 \| 24`, `+10 TP`). **O:** **Đỡ móc** (`-15 TP`, JS `1/2`, `-44 \| 46`, `+10 TP`). | **K:** `309→286\|280`, TP `40`<br>**L:** `320`, TP `30` · **O:** `395→351\|347`, TP `30`, JS `1/2` | Tủ `1/2` · Khóa Dấu (`2/3`) · Móc **Đã đỡ** |
| **`C03` V2** | **L:** Cách ly tủ Edda `2/2` (`+10 TP`, **khóa sạch Edda!**). **K:** *Canh cầu dao tổng 2/2* (`Priority Guard +20 TP`, mob `0.80×` `-23 \| 24`, `+10 TP`). **O:** **Trình phiếu định mức** (`+10 TP`, tổ đỡ khung reset JS `→0/2`). | **K:** `286→263\|256`, TP `70`<br>**L:** `320`, TP `40` · **O:** `351\|347`, TP `40`, JS `0/2` | Tủ **Khóa sạch** · Khóa Dấu (`1/3`) · Phiếu **Đã trình** |
| **`C04` V1** | **L:** Đặt **dự thảo** + gạt van xả lưng **`[TÁCH SẠCH]`** (`-20 TP`, **`Part HP 150/150` nguyên vẹn**). **K:** Cắt mạch khung êm (`-20 TP`). **O:** **Giữ nhiệt `2/2`** (`-25 TP`, JS `1/2`). | **K:** `263\|256`, TP `50`<br>**L:** `320`, TP `20` · **O:** `351\|347`, TP `15`, JS `1/2` | `Van lưng`: **TÁCH SẠCH (`150/150`)** · Giữ nhiệt `2/2` |
| **`C04` V2** | **K:** Chốt phụ an toàn (`+10 TP`). **O:** **Rút chốt cứu vai Kors** (`+10 TP`). **L:** Kiểm tra vai (`Objective +10 TP`). | **K:** **`263\|256`**, TP `60`<br>**L:** `320`, TP **`30`** · **O:** `351\|347`, TP `25`, JS `1/2` | **THẮNG SẠCH 6 VÒNG** (`Part HP 150/150`, 0 hậu quả xấu!) |

### 8.4. Kiểm chứng 4 — Đội 3 người yếu nhất ở `ARGUS` đủ **5 vòng** (`Arc V B03 · Lv 22` · Chốt `1.65×` & Sóng Âm `Tech TATK 100`)
- **Điều kiện khắc nghiệt:** Thiếu Seraphine (ô 4 trống thật, **chỉ Lyra** giữ Thiết bị Đối soát kế thừa ở Khe 3 xuyên trận), bỏ `S-S03`, không Vela, Kael & Lyra dùng đồ `UTOPIA` **không gắn chốt cơ học** (`Wpn/Tool 26` khi khóa → `52` khi mở). **Orin** dùng Khe 1 `Offline Piston Wpn 56` + Khe 3 `Lõi Tiền chiến (+8 Wpn = 64, Pen 35%, +39% Heat)`.
- **Phân hệ `ARGUS` (`INIT 26`):** `Nguồn Nâng Vách` (`HP 195`, `PDEF 50`) · `Trạm Áp Chế Seed` (`HP 210`, `TDEF 38`) · **`Súng Sóng Âm`** (`HP 145`, `PDEF 50`, **đòn Kỹ thuật `Tech`, `TATK 100` đối chiếu `TDEF`**: gây **`50 \| 52`** lên Lyra `TDEF 50`, **`62 \| 65`** lên Orin `TDEF 38`) · `Đạn thật Crossfire` (`1.5×, Pen 25%` gây `177\|185` lên Kael thường, `106\|111` khi Guard, `171\|179` lên Orin).

| Vòng | Thứ tự `INIT 32 → 30 → 26 → 20` & Hành động chính | `HP` · `TP` · `Heat` · `Tải Khớp` (`1.00 \| 0.95/1.05`) | Mục tiêu & Phân hệ (`ObjectiveState`) |
|---|---|---|---|
| **V1** | **L (32):** *Đóng Băng Bảo Lãnh* kế thừa (`-20 TP`) ngắt Trụ Dẫn Bắn 1 vòng. **K (30):** *Priority Guard* chắn ô trái (`+20 TP`). **ARGUS (26):** Bắn ghìm Kael Guard (`-106 \| 111`, `+10 TP`); Sóng Âm `Tech` đánh Lyra (`-50 \| 52`, `+10 TP`). **O (20):** Kéo tấm chắn thép che Rin (**`1/3`**, `+10 TP`). | **K:** `688→582\|577`, TP `30→60`<br>**L:** `568→518\|516`, TP `30→20`<br>**O:** `772`, TP `30→40`, H `0%`, JS `0/2` | Rin **`1/3`** · `UTOPIA` đang bị khóa |
| **V2** | **L (32):** *Cắm Đầu Dò 1/2* (`-20 TP`, `+10` yếu) vào Trạm Áp Chế (`116 \| 110 DMG`). **K (30):** Đổi ô phải + *Đánh thường* đẩy lính (`+20 TP`). **ARGUS (26):** Quét trượt ô trái trống! Sóng Âm `Tech` đánh Lyra (`-50 \| 52`, `+10 TP`) & Orin (`-62 \| 65`, `+10 TP`). **O (20):** *Piston Tiền chiến `1.65×`* Khe 1+3 (`-35 TP`, `+39% H`, JS `1/2`) vào Nguồn Nâng Vách (`208 \| 198 DMG` → **Phá hủy ở cả 2 biên!**). | **K:** `582\|577`, TP `60→80`<br>**L:** `518→468\|464`, TP `20→20`<br>**O:** `772→710\|707`, TP `40→50→15`, H `39%`, JS `1/2` | `Nguồn Vách`: **Phá hủy (`0`)** · `Trạm Áp Chế`: `94 \| 100/210` |
| **V3** | **L (32):** *Cắm Đầu Dò 2/2* (`-20 TP`, `+10` yếu) vào Trạm Áp Chế (`116 \| 110 DMG` → **Phá hủy! Mở khóa 100% đồ `UTOPIA`!**). **K (30):** *Che chắn* dẫn Rin qua giữa (**`2/3`**, `-20 TP`). **ARGUS (26):** Đạn thật bắn Kael Che chắn `0.65×` (`-115 \| 120`, `+10 TP`) & Orin (`-171 \| 179`, `+10 TP`). **O (20):** *Piston Ngoại tuyến* Khe 1 (`-25 TP`, JS `2/2`, cuối vòng nguội `-25% H`) vào Súng Sóng Âm (`157 \| 149 DMG` → **Phá hủy!**). | **K:** `582→467\|457`, TP `80→70`<br>**L:** `468\|464`, TP `20→10`<br>**O:** `710→539\|528`, TP `15→25→0`, H `14%`, JS `2/2` | 3/3 Phân hệ **Phá hủy** · Rin **`2/3`** |
| **V4** | **L (32):** Quét mã **mở chốt cửa thép** khoang cuối (`+10 TP`). **K (30):** *Thế Phản Công / Che chắn* (`-20 TP`, không dùng thiết bị kế thừa vì Lyra đang giữ!) hộ tống Rin (**`3/3`**, nhận `-115 \| 120`, `+10 TP`). **O (20):** **Xả Áp Khớp** (`+20 TP`, JS `→0/2`, cuối vòng H `→0%`). | **K:** `467→352\|337`, TP `70→60`<br>**L:** `468\|464`, TP `10→20`<br>**O:** `539\|528`, TP `0→20`, H `0%`, JS `0/2` | Cửa thép **Đã mở** · Rin **`3/3`** |
| **V5** | **L (32):** Đưa Rin qua cửa thép (**Rút nhân chứng hoàn tất**, `+10 TP`). **K (30):** *Priority Guard* chặn hậu (`+20 TP`). **O (20):** Khóa chốt cơ học sau lưng (`+10 TP`). | **K:** **`352\|337`**, TP `80` · **L:** **`468\|464`**, TP `30` · **O:** **`539\|528`**, TP `30` | **THẮNG ĐỦ 5 VÒNG** *(đường phá hủy Nguồn Nâng Vách bằng Piston Tiền chiến, kể cả nhánh ứng biến 4 HP, đã kiểm thử tự động. Với `STB 90`, một lượt Kẹp còn dư `39 STB` nên chưa có đường không phá hủy trong 5 vòng.)* |

- **Rủi ro thất bại thực:** Nếu V2 Kael không đổi ô trái, Kael hứng trọn `Crossfire 177 \| 185 DMG` + bị cắt nhịp V3; nếu Lyra (`568 HP`) bị bỏ che chắn và nhận thẳng `Crossfire (189\|198)` + `Sóng Âm Tech (50\|52)` = **`239 \| 250 DMG/vòng`** ở V1–V2, cô rơi về `90 \| 68 HP` trước V3. Do **`Lyra INIT 32 > ARGUS INIT 26`**, Lyra vẫn kịp tung 1 hành động đầu V3 nhưng nếu không hồi phục hoặc không được che chắn sẽ **gục tại lượt `ARGUS (26)` giữa V3**, mất lượt mở cửa thép V4!

### 8.5. Kiểm chứng 5 — Phiên `DREAM` (`Arc VI C01–C02 · Lv 30`, đội 3 người · Giữ `Stagger` thực tế & `ObjectiveState` bắt buộc)
- **Đội hình (`Lv 30`, thiếu Seraphine):** **Lyra** (`INIT 41`, `HP 704`, `TEC 52`, `TDEF 79`, `Tool 64`) · **Kael** (`INIT 38`, `HP 872`, `PWR 41`, `TDEF 61`, `Wpn 66`) · **Orin** (`INIT 26`, `HP 980`, `PWR 51`, `TDEF 65`, `Offline Wpn 70` → đổi sang **Kẹp** `Wpn 68` ở V1, là **người duy nhất** cầm Thiết bị Đối soát kế thừa `Đóng Băng Bảo Lãnh 20 TP`).
- **Đối thủ:** **Solen Vane** (`INIT 35`, bắt buộc đủ `Mỏ Neo` + `Tranh luận 1/3–3/3` + `Trang 4` + `Emergency Exit`, `TEC 56`, `Tool 60`) + **`The Echo`** (`INIT 34`, `HP 380`, `STB 100`, `PDEF 56`).

| Vòng | **Đường A — Từ chối hoàn toàn (`Nấc 0`)** | **Đường B — Bật `Đồng nhịp Nấc 1` ở V2 rồi bấm `Break Sync` ở V3** | Đồng hồ `20:00` & So sánh (`1.00 \| 0.95/1.05`) |
|---|---|---|---|
| **V1** | **L (41):** *Mỏ neo băng từ* giải *Êm dịu* (`-20 TP → 10`). **K (38):** *Che chắn* (`-20 TP → 10`). **Solen (35):** Áp lực Kael `0.65×` (`-97 \| 102`, `+10 TP → 20`). **Echo (34):** Quét Orin `1.1×` (`-124 \| 130`, `+10 TP → 40`). **O (26):** Đổi đầu sang **Kẹp** (`+10 TP → 50`, `Wpn 68`). | Giống Đường A. | `16:00` · **K:** `775\|770` (`20 TP`) · **O:** `856\|850` (`50 TP`) · **L:** `704` (`10 TP`) · `Echo`: `380/380` |
| **V2** *(Áp lực kép `1.45×`)* | *Khai báo `Priority Guard` đầu vòng cho K & O!* **L (41):** ***Tranh luận `1/3`*** (`+10 TP → 20`). **K (38):** *Guard* (`+20 TP → 40`). **Solen (35) + Echo (34):** Đòn kép gặp *Priority Guard* (`0.60×`) → K `-113 \| 118` (`50 TP`), O `-110 \| 116` (`60 TP`). **O (26):** Hoàn tất *Guard* (`80 TP`). | *K + O bật `Đồng nhịp Nấc 1` (`0 TP`, 1 Reaction chung, giải phóng 2 Hành động Chính!)* **L (41):** ***Tranh luận `1/3`*** (`20 TP`). **K (38):** *Xung Chấn Nhanh* (`-20 TP → 0`, **`136 \| 129 DMG`**, `STB -52`) lên Echo. **Solen (35) + Echo (34):** Reaction chung (`0.70×`, `+15 TP` Sync + `+10` hit) → K `-131 \| 138` (`25 TP`), O `-129 \| 135` (`75 TP`). **O (26):** *Kẹp Nặng* (`-25 TP → 50`, JS `1/2`, **`173 \| 164 DMG`**, **`STB -55 → 0 STAGGER!`**). | `12:00` · **Đường A:** `Echo 380/380` · **Đường B:** `Echo` còn **`71 \| 87/380` (Stagger!)** |
| **V3** | **L (41):** ***Tranh luận `2/3`*** (`30 TP`). **K (38):** *Xung Chấn Nhanh* (`-20 TP → 30`, `136 \| 129 DMG` vào Echo → còn `244 \| 251 HP`). **Echo (34):** Quét Orin (`-124 \| 130`, `90 TP`). **O (26):** *Đóng Băng Bảo Lãnh* kế thừa (`-20 TP → 70`, `JS 0/2`) cắt hồi phục Solen. | *Bấm **`Break Sync`** (`0 TP`, miễn phí tức thời; khóa bật lại xuyên V3–V4, mở lại V5!).* **L (41):** ***Tranh luận `2/3`*** (`30 TP`). **K (38 — đi TRƯỚC Echo 34!):** *Đánh thường* lên Echo đang **Stagger `1.30×`** (`+20 TP → 45`, **`119 \| 113 DMG` → Phá hủy `The Echo` trước lượt `34`!**). **O (26):** *Đóng Băng Bảo Lãnh* kế thừa (`-20 TP → 30`, `JS 0/2`) cắt hồi phục Solen. | `08:00` · **Đường A:** K `662\|652`, O `622\|604` · **Đường B:** K `644\|632` (`-18\|20`), **O `727\|715` (`+105\|111`) → Lãi ròng toàn đội `+87 \| +91 HP`!** |
| **V4** | **L (41):** ***Tranh luận `3/3` (Trang 4) + `Emergency Exit`*** (bắt buộc đủ cả 4 cờ mục tiêu mới được công nhận thắng!). | Giống Đường A (vào `C03` với lợi thế thực `+87\|91 HP` & `JS 0/2`, không thanh tha hóa). | **THẮNG ĐỦ MỤC TIÊU CẢ HAI ĐƯỜNG!** |

---

## 9. PHÂN BIỆT PHẦN ĐÃ XÁC MINH, GIẢ ĐỊNH CHƯA KHÓA & BÀN GIAO SANG ĐỢT 3b

### 9.1. Đã xác minh trên giấy vs. Giả định thiết kế chưa kiểm chứng
- **Đã xác minh đại số bằng bảng từng vòng ở cả `1.00` và `0.95/1.05` (Mục 8):** Không âm `TP` ở bất kỳ lượt nào, đúng thứ tự `INIT`, không cần đổi vũ khí ảo khi dùng Khe 3 Tiền chiến, tách sạch `STB = 0` giữ nguyên `100% Part HP` tại cả 2 build 6 vòng Kors Venn, khớp lịch `1/3–3/3` của Lyra ở Arc VI và đội 3 người yếu nhất 5 vòng ở `ARGUS`.
- **Giả định thiết kế CHƯA kiểm chứng thực tế (chờ Đợt 3b–3f):** Độ cân bằng dài hạn của kinh tế vật tư/`Cred`, sức mạnh tổng thể sau khi lắp đủ cây kỹ năng `Lv 1–40` (Đợt 3b) và toàn bộ vũ khí/crafting (Đợt 3c), xác suất *dominant strategy* qua toàn bộ 18 mẫu kẻ địch World Bible Tập 7, và thử nghiệm chơi lặp lại nhiều lần. **Chưa tuyên bố cân bằng hoàn tất hay miễn nhiễm softlock trên toàn game.**

### 9.2. Danh sách 5 điểm cần tác giả duyệt để khóa Combat Foundation `0.2.1` sang Đợt 3b
1. **Nhịp vòng cố định** (`1 Hành động Chính + 1 bước di chuyển + tối đa 1 Reaction/vòng`, `INIT` tất định) và bảng chi phí hành động/đổi trang bị (§1.3).
2. **Bộ công thức thống nhất `0.2.1`:** `DMG`, `EVA/Hit%`, `StatusRES/Apply%`, `STB_DMG` tách khỏi `Part HP`, công thức `Chain`/`Overdrive` và **khóa bảo vệ `[TÁCH SẠCH / PHI PHÁ HỦY]` chống `CRIT`/`PWR` phá nhầm đạo đức** (§3).
3. **Thống nhất `TP` (`0–100`), `Tải Khớp` (`0/2` khóa đòn nặng khi chạm trần) và `Quá Nhiệt` (`> 100%` phản chấn `12%` + khóa Khe 3 + trạng thái `Quá Nhiệt` 1 vòng)** (§4).
4. **Hệ số nền 3 dòng trang bị** (`UTOPIA` / `Ngoại tuyến` / `Tiền chiến`) và quy tắc bật/tắt Khe 3 không tốn lượt đổi vũ khí (§6).
5. **Mốc `Lv 1–40` & bảng chỉ số mẫu 4 nhân vật (`Lv 5 / 20 / 35`)** + cân bằng lợi ích `Đồng nhịp Nấc 1` vs. `Nấc 0` không gắn thanh tha hóa (§5.2, §7, §8.5).

### 9.3. Bàn giao sang Đợt 3b — *Character Progression & Skill Trees*
Sau khi bạn duyệt Combat Foundation `0.2.1`, Đợt 3b sẽ xây trực tiếp trên đúng bộ công thức này:
- Cây kỹ năng hoàn chỉnh 2 nhánh A/B cho **Kael, Lyra, Orin, Seraphine** (`Lv 1–40`), gắn rõ nhãn `[TÁCH SẠCH / PHI PHÁ HỦY]`, `SkillMult`, `BaseSTB`, `TP`, `Tải Khớp` / `Heat` và danh sách đòn **Overdrive 2 người**.
- Đặc tả chi tiết bộ lệnh rút gọn của **Thiết bị Đối soát Kế thừa** khi Seraphine vắng mặt cùng gói trợ chiến ngoài lượt của **Vela Korr** & **Solen Vane**.
- Đường cong **Objective EXP** & điểm nâng cấp xuyên 7 Arc cho chiến dịch 30–40 giờ.
