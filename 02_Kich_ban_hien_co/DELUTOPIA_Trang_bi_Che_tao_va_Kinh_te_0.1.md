# DELUTOPIA · Trang Bị, Chế Tạo & Kinh Tế Chiến Đấu (Equipment, Crafting & Economy 0.1.1)

**Phiên bản:** Equipment, Crafting & Economy 0.1.1 (Đợt 3c · Đã vá Phần A 3d.1) · **Trạng thái:** `[ĐỀ XUẤT 0.1.1]` *(xây trên nền tự sự `0.2.1` đã khóa, Combat Foundation `0.2.1` và Character Progression `0.1.1`; kiến trúc đã duyệt, chưa khóa hệ số cân bằng GDD)*  
**Căn cứ trực tiếp:** [Hệ thống Chiến đấu 0.2.1](./DELUTOPIA_He_thong_Chien_dau_0.2.md), [Tiến triển Nhân vật & Kỹ năng 0.1.1](./DELUTOPIA_Tien_trien_Nhan_vat_va_Ky_nang_0.1.md), [World Bible Tập 4 — Hội đồng & Kinh tế](../04_Tong_hop/World_Bible/04_Hoi_dong_va_Kinh_te_6_Tap_doan.md), [World Bible Tập 6 — Chiến đấu & Di sản Chiến tranh](../04_Tong_hop/World_Bible/06_Chien_dau_Hiem_nguy_va_Di_san_Chien_tranh.md) và 7 Scene Outline `0.2`.  
**Tông thiết kế:** Heavy Sci-Fi · Industrial Horror · Biopunk · Kinh dị nhận thức phi siêu nhiên — **tuyệt đối không có phép thuật, đá ma thuật hay nguyên liệu fantasy**. Mọi trang bị tuân quy luật vật lý thực (điện áp, nhiệt tụ, mài mòn cơ học, khóa xác thực `Seed`).

---

## 1. KIẾN TRÚC BA KHE TRANG BỊ THỐNG NHẤT (`[ĐỀ XUẤT 0.1.1]`)

Thống nhất 100% giữa Combat Foundation `0.2.1` §1.3 & §6 và Character Progression `0.1.1` §4–5, mỗi nhân vật mang **đúng 3 khe trang bị**:

| Khe trang bị | Vai trò kỹ thuật & Chỉ số chính | Luật thao tác trong / ngoài trận (Thống nhất) | Tương tác đặc biệt |
|---|---|---|---|
| **Khe 1 · Công cụ Chính** *(Vũ khí / Đầu dò / Đầu công tác / Thiết bị Đối soát)* | Cấp `WpnATK` hoặc `ToolTEC` (**phạm vi chuẩn `16–86`**), `BaseSTB` bổ trợ và **1 hiệu ứng đặc trưng**. | Đổi vũ khí Khe 1 hoặc đổi đầu công tác `Offline Rig` của Orin trong trận tốn **1 Hành động Chính** (`0 TP → +10 TP`, xóa `1` dự báo `The Echo`; Orin B-T3 đổi miễn phí mỗi `2 vòng`). | Nâng cấp `+0 → +1 → +2 → +3` theo công thức nội suy tuyến tính không giảm chỉ số; **chốt tích hợp sẵn trên vũ khí (`K6`, `S1+3B`, `O5+3B`, `S6`) hoạt động tự động không tốn lượt bật**. |
| **Khe 2 · Khung & Bảo hộ Đỡ** *(Giáp áp suất / Khung cơ khí / Áo bọc mạch)* | Cấp `PDEF` (`+6 → +38`), `TDEF` (`+6 → +38`), `Max HP` (`+30 → +220`), kháng trạng thái hoặc điều chỉnh `AGI`. | **Chỉ thay ngoài trận** (trạm nghỉ / xưởng). | Quyết định phần lớn khả năng chịu đạn thật Arc V và độ ổn định thân nhiệt Arc III. |
| **Khe 3 · Mạch & Chốt Phụ trợ** *(Lõi Tiền chiến / Chốt Cách Ly / Cuộn Băng Analog / Bộ Tản Nhiệt / Thiết bị Kế thừa)* | Cấp công tắc chiến thuật hoặc tiện ích sinh tồn. | • **Thay mô-đun Khe 3:** chỉ thực hiện **ngoài trận**.<br>• **Bật/tắt Lõi Tiền chiến đã lắp ở Khe 3:** **miễn phí `0` lượt đổi vũ khí** (chọn trực tiếp trong lệnh kỹ năng).<br>• **Bật Chốt Cách Ly Cơ Học giữa trận:** tốn **1 Hành động Chính** (`0 TP → +10 TP`, đồng bộ Combat §1.3). | **Vũ khí Tiền chiến Khe 1 tự sinh nhiệt & tự xuyên giáp** trên kỹ năng của chính nó. Nếu lắp thêm **Lõi Tiền chiến Khe 3** và chọn *Xả Quá Áp*, nhận `+WpnATK` của Lõi, `Pen = min(45%, max(Pen_Khe1, Pen_Khe3) + 5%)`, và chỉ cộng thêm **`+10% Heat` phụ trội** (không cộng dồn gấp đôi nhiệt hay phá trần xuyên giáp). **Thiết bị Đối soát Kế thừa** chỉ gắn cho đúng `1` người ngoài trận, không chuyển tay giữa trận. |

---

## 2. BA DÒNG CÔNG NGHỆ TRANG BỊ (ĐỒNG BỘ WORLD BIBLE TẬP 4 §3.3 & TẬP 6)

| Thuộc tính | Dòng **`UTOPIA`** *(Chuẩn Mạng & Firmware `Seed`)* | Dòng **`Ngoại tuyến`** *(Cơ khí Tự chủ Cấp 0)* | Dòng **`Tiền chiến`** *(Di sản Chiến tranh Tài nguyên)* |
|---|---|---|---|
| **Ưu thế chiến thuật** | Giảm **`-5 TP`** chi phí kỹ năng *(sàn `10 TP`)*, **`+5% Hit`**, nhẹ (`AGI +0~+4`), mua mới rẻ nhờ trợ giá `Cred`. | **Miễn nhiễm `100%` *Khóa Xác Thực* hành chính & khóa sóng tập đoàn** (`AURUM` / `SENTINEL` / `ARGUS`), bền bỉ địa hình khắc nghiệt, sửa bằng vật tư phổ thông. | `WpnATK / ToolTEC` cao nhất (`66–86` cuối game), **`Xuyên giáp 25–40%`**, sát thương phụ `+15–25%` lên máy móc/giáp cứng, không lệ thuộc `Seed`. |
| **Cái giá & Giới hạn thực** | Dưới ***Khóa Xác Thực*** tụt còn **`50%`** sức mạnh (trừ khi bật *Chốt Cách Ly* Khe 3 giữ `75%`, có Seraphine B-T2 giữ `75–90%`, hoặc dùng vũ khí có chốt tích hợp sẵn giữ `85–90%`). | Nặng ở khung giáp (`-2~-3 AGI` trừ khi có B-T2), có **Độ Mòn (`100% → 0%`)** tụt `-15%` nếu dưới `20%` mà không tra dầu. **QUAN TRỌNG:** `Ngoại tuyến` **KHÔNG tự động miễn nhiễm tác động nhận thức `DREAM`** (*Êm Dịu Nhân Tạo*, *Mờ Kỹ Năng*, *Trôi Biên*) — vẫn cần **`RES`**, **`Cuộn Băng Analog`** (Khe 3) và kỹ năng mỏ neo của **Lyra**! | Vũ khí Khe 1 Tiền chiến **tự nạp `+35%–45% Nhiệt Tụ`** ở đòn kỹ năng (giảm theo `TEC` & bị động, trần `-20%` trước `TEC`). Vượt `100%` dính **`Quá Nhiệt`** (`-12% Max HP` phản chấn, khóa xả tụ `1 vòng`, `-8% HP` cuối vòng). |

---

## 3. DANH MỤC 28 VŨ KHÍ ĐẶC TRƯNG (`+0 / +1 / +2 / +3` · PHẠM VI `16–86`) `[ĐỀ XUẤT 0.1.1]`

**Công thức nội suy chuẩn (sửa dứt điểm lỗi tụt chỉ số ở `+2 → +3` trên 10 vũ khí cuối game):**
- **`+0` = `Base`** · **`+1` = `Base + floor((Max - Base) × 0.30)`** *(mở Arc II)* · **`+2` = `Base + floor((Max - Base) × 0.65)`** *(mở Arc IV)* · **`+3` = `Max`** + mở khóa **1 trong 2 nhánh công năng A/B** *(mở Arc V–VI)*.
- *Kiểm chứng chống vượt cấp sớm:* Ở Arc II, `K1+1 = 35` chỉ nhỉnh hơn `K3+0 = 30` nhưng thấp hơn `K3+1 = 43` (`-8`); ở Arc IV, `K1+2 = 55` vẫn thấp hơn `K5+0 = 58` (`-3`) và `K5+1 = 65` (`-10`). Vũ khí khởi đầu **`★`** giữ giá trị tới `Lv 40` nhưng không đè bẹp đồ mới nhặt giữa game!

### 3.1. Kael Ryn — 7 Vũ khí (`Arc I → Arc VII`)
| # | Tên vũ khí · Dòng · Mốc nhận · Giá mua | `+0 / +1 / +2 / +3` | Lịch sử, HD-2D & Hiệu ứng gốc | Rẽ nhánh Công năng (`+3A / +3B`) |
|---|---|---|---|---|
| **K1** | **Dùi cui Xung chấn Cựu Thanh tra** ★ · `UTOPIA` · Arc I · `0` *(Khởi đầu)* | **`18 / 35 / 55 / 76`** | Hợp kim đen trầy xước thời `SENTINEL` · `-5 TP`, `+5% Hit`, `[PHI PHÁ HỦY]` khi phản công (`+6 STB`). | **A:** Phản công `+5 TP` & `+15% STB` · **B:** Gỡ `Seed` thành `Ngoại tuyến` (`78 Wpn`, miễn khóa quyền). |
| **K2** | **Gậy Cách điện Tầng 3** · `Ngoại tuyến` · Arc I · `320 Cred` | **`22 / 35 / 51 / 68`** | Ống sợi thủy tinh vàng gạt cầu dao `VITA` · Miễn khóa quyền, `+20%` DMG/`STB` lên máy y sinh. | **A:** Đánh thường `30%` *Lộ Mạch* · **B:** `+12 PDEF` khi *Guard/San tải*. |
| **K3** | **Xà beng Thủy lực Sàn Ép 4** · `Ngoại tuyến` · Arc II · `520 Cred` | **`30 / 43 / 58 / 74`** | Thép tôi cạy chốt lò `LABORA` · `+10%` DMG sau lượt *San Tải*, giảm `15%` độ mòn đội. | **A:** Đánh vào *Lộ Chốt* kích `[TÁCH SẠCH]` · **B:** `+10%` bảo vệ mục tiêu sống. |
| **K4** | **Lưỡi Ngắt Mạch `DOMUS-7`** · `UTOPIA` · Arc III · `720 Cred` | **`42 / 52 / 65 / 78`** | Dao nhiệt cam cắt cáp băng Khu 7 · `-5 TP`, `+3 AGI`, xóa đóng băng/trói chốt khi trúng. | **A:** `+10% CRIT` lên mục tiêu bị đánh dấu · **B:** Hồi `+5% HP` cuối vòng trong môi trường khắc nghiệt. |
| **K5** | **Rìu Phá Chốt Tàu Quặng `M-14`** · `Tiền chiến` · Arc IV · `1.450 Cred` | **`58 / 65 / 74 / 84`** | Lưỡi hợp kim kèm ống xả nhiệt tàu quặng · Tự **`Pen 30%`**, `+20%` máy móc; kỹ năng tự nạp `+35% Heat`. | **A:** `Pen 40%` + `+20%` DMG `Stagger` · **B:** Hạ nhiệt kỹ năng xuống `+25% Heat`. |
| **K6** | **Trượng Hai Chữ Ký** *(Độc bản)* · `UTOPIA` · Arc V · `0` *(Vela / Hộp chứng cứ)* | **`66 / 70 / 76 / 82`** | Trượng titan hai khe thẻ `SENTINEL` · `-5 TP`, `+6 FOC`; **chốt tích hợp tự động giữ `85%`** dưới *Khóa Xác Thực*. | **A:** Phản công `1.15×` & `+1 Chain` · **B:** *Che chắn/San tải* giảm thêm `-10%` sát thương nhận. |
| **K7** | **Thanh Cân Bằng `Zero-Link`** *(Độc bản)* · `Ngoại tuyến` · Arc VI–VII · `0` *(Hầm kỹ thuật)* | **`72 / 75 / 78 / 82`** | Thanh đối trọng chống từ tính không mã tập đoàn · Miễn khóa quyền, `+15% StatusRES` *(hữu ích `DREAM`)*, `+10%` hiệu quả `Nấc 0/1`. | **A:** `+20%` DMG lên thực thể dữ liệu · **B:** Giữ vị trí tặng `+5 TP` đồng đội cùng vùng. |

### 3.2. Lyra Voss — 7 Vũ khí (`Arc I → Arc VII`)
| # | Tên vũ khí · Dòng · Mốc nhận · Giá mua | `+0 / +1 / +2 / +3` | Lịch sử, HD-2D & Hiệu ứng gốc | Rẽ nhánh Công năng (`+3A / +3B`) |
|---|---|---|---|---|
| **L1** | **Đầu dò Băng từ Dr. Voss** ★ · `Ngoại tuyến` · Arc I · `0` *(Khởi đầu)* | **`16 / 34 / 55 / 76`** | Hộp đầu đọc băng từ cũ của cha Lyra · Miễn khóa quyền, `+15% StatusRES` trong `DREAM` *(đặc chế analog)*, `+8 STB`. | **A:** `+15%` DMG lên thực thể dữ liệu · **B:** `+20%` hiệu lực *Mỏ Neo* & *Sơ Cứu*. |
| **L2** | **Kim Định Chuẩn `VITA-M2`** · `UTOPIA` · Arc I · `300 Cred` | **`22 / 35 / 51 / 68`** | Bút quang học kiểm định mô `VITA` · `-5 TP`, `+15%` hồi phục HP & `+10%` hồi *Tải Hạ Tầng*. | **A:** `[TÁCH SẠCH]` thêm `+10 STB` · **B:** Hồi phục xóa thêm `1` hiệu ứng độc/chảy máu. |
| **L3** | **Bộ Đo Áp Suất Đồng Vận** · `Ngoại tuyến` · Arc II · `500 Cred` | **`30 / 43 / 58 / 74`** | Đồng hồ kim cơ khí nối ống đồng `LABORA` · `+12 STB` lên khung máy, kháng nhiễu điện từ xưởng. | **A:** *Cô Lập Mạch* kéo dài *Lộ Mạch* `+1 vòng` · **B:** Dùng lên đồng đội hạ `-15% Heat`. |
| **L4** | **Đầu Cắt Băng Vực Lọc** · `UTOPIA` · Arc III · `700 Cred` | **`42 / 52 / 65 / 78`** | Ống xung nhiệt thông van `LEVIATHAN` · `-5 TP`, `+4 AGI`, `+15%` Tech DMG lên thiết bị lạnh. | **A:** Bỏ qua `20% TDEF` mục tiêu *Lộ Mạch* · **B:** Hồi phục diện rộng tặng lá chắn `8% Max HP`. |
| **L5** | **Máy Giải Mã Sổ Ngầm** · `Ngoại tuyến` · Arc IV · `950 Cred` | **`54 / 61 / 70 / 80`** | Khung đọc mạch màn hổ phách tiệm Marcus · Miễn khóa quyền, `+10 TP` khi quét/áp *Lộ Mạch* đối thủ tập đoàn. | **A:** Giảm thêm `-10% TDEF` khi *Cô Lập Mạch* · **B:** Hỗ trợ tặng `+5 TP` người đi kế. |
| **L6** | **Súng Xung `CR-09`** *(Độc bản)* · `Tiền chiến` · Arc V · `0` *(Kho niêm phong)* | **`66 / 71 / 77 / 84`** | Ống xung EMP quân sự cũ · Tự **`Pen 30% TDEF`**, `+25%` lên `ARGUS`/máy móc; kỹ năng công kích tự nạp `+35% Heat` *(hồi phục `0` Heat)*. | **A:** Đánh *Lộ Mạch* thêm `+15 STB` · **B:** Hạ nhiệt công kích xuống `+25% Heat` & `+10 TDEF`. |
| **L7** | **Cầu Điều Tần Phút Thứ Bảy** *(Độc bản)* · `Ngoại tuyến` · Arc VI–VII · `0` *(Kho băng `MNEMOS`)* | **`72 / 75 / 78 / 82`** | Khung analog kép giữ biên `DREAM` · Miễn khóa quyền, `+25% StatusRES` & `+20%` *Mỏ Neo*/hồi phục trong `DREAM`, `+4 AGI`. | **A:** `[TÁCH SẠCH]` nạp `+1 Chain` (1/2 vòng) · **B:** Toàn đội cùng vùng `+10% TDEF` & `+10% StatusRES`. |

### 3.3. Orin Kade — 8 Vũ khí & Đầu Công Tác (`Arc II → Arc VII`)
| # | Tên vũ khí · Dòng · Mốc nhận · Giá mua | `+0 / +1 / +2 / +3` | Lịch sử, HD-2D & Hiệu ứng gốc | Rẽ nhánh Công năng (`+3A / +3B`) |
|---|---|---|---|---|
| **O1** | **Khung `Offline Rig` Gốc Cấp 0** ★ · `Ngoại tuyến` · Arc II · `0` *(Khởi đầu)* | **`28 / 43 / 60 / 78`** | Tay thép hàn phế liệu xoay 3 đầu `Piston/Kẹp/Cáp` · Miễn khóa quyền, độ mòn chậm `50%`. | **A:** `+15%` DMG & `+8 STB` cho *Piston* · **B:** `-5 TP` *Kẹp/Cáp* & `+15%` lá chắn kéo cứu hộ. |
| **O2** | **Đầu Piston Dây Chuyền 4** · `Ngoại tuyến` · Arc II · `540 Cred` | **`32 / 44 / 59 / 74`** | Búa trụ tháo máy dập `LABORA` · `+15%` lên giáp nặng/máy móc, đòn nặng `+6 STB`. | **A:** `Pen 20%` khi ở `1/2 Tải Khớp` · **B:** *Xả Áp Khớp* hồi `+10% Max HP`. |
| **O3** | **Búa Nhiệt `PRE-41`** *(Độc bản)* · `Tiền chiến` · Arc II (`L-S03`) · `0` *(Thưởng thử tải)* | **`38 / 51 / 67 / 84`** | Đầu đập tungsten kiểm định vỏ hầm tiền chiến · Tự **`Pen 35%`**, `+25%` máy móc; đòn nặng tự nạp `+40% Heat`. | **A:** `Pen 40%` & `+25%` DMG lên `Stagger` · **B:** Hạ nhiệt xuống `+30% Heat`. |
| **O4** | **Ngàm Kẹp Cáp `LEVIATHAN`** · `Ngoại tuyến` · Arc III · `760 Cred` | **`44 / 54 / 66 / 78`** | Kìm hai chấu phủ chống băng `DOMUS` · `[TÁCH SẠCH]` cho *Kẹp*, `+20%` vá ống/giữ *Tải Hạ Tầng*. | **A:** *Trói Chốt* giảm `-15%` DMG đòn kế địch · **B:** *Cáp Kéo* tăng lá chắn `20% Max HP`. |
| **O5** | **Tay Máy Chợ Đêm `AURUM`** · `UTOPIA` cải biến · Arc IV · `880 Cred` | **`56 / 63 / 71 / 80`** | Cánh tay servo cưa tem · `-5 TP`, `+6 AGI`, `+5% Hit`; chịu rủi ro *Khóa Xác Thực*. | **A:** `+10% CRIT`, xóa trễ đổi mục tiêu · **B:** **Chốt tích hợp tự động giữ `85%`** dưới *Khóa Xác Thực*. |
| **O6** | **Mỏ Phá Giáp `K-88`** · `Tiền chiến` · Arc V · `1.750 Cred` | **`68 / 73 / 79 / 86`** | Khoan xung động công binh tiền chiến · Tự **`Pen 40%`** *(đỉnh game)*, `+25%` `ARGUS`; đòn nặng tự nạp `+45% Heat`. | **A:** Bỏ qua lá chắn kỹ thuật của trụ/máy · **B:** *Guard* xả thêm `-20% Heat`. |
| **O7** | **Bộ Cân Tải `Cựu Đấu Sĩ`** *(Độc bản)* · `Ngoại tuyến` · Arc V–VI · `0` *(Nhiệm vụ Orin/Kors)* | **`66 / 70 / 76 / 82`** | Đôi thanh giằng vai sàn đấu cũ · Miễn khóa quyền, `+120 Max HP`, tại `2/2 Tải Khớp` tự tăng `+20% PDEF`. | **A:** *Xả Áp Xung Kích* lên `1.30×` · **B:** *Chắn Khung Thép* giảm sát thương nhận còn `0.55×`. |
| **O8** | **Chốt Gối Quán Tính Lõi** *(Độc bản)* · `Tiền chiến / NT` · Arc VII · `0` *(Hầm lạnh lõi)* | **`74 / 77 / 80 / 84`** | Búa kẹp con quay cơ học không cần điện · Miễn khóa quyền, tự **`Pen 25%` với `0% Heat`**, `+15%` thao tác hạ tầng. | **A:** `+20% STB` lên mọi boss/phân hệ · **B:** Vòng không đánh nặng tự hồi `8% Max HP`. |

### 3.4. Seraphine Dune — 6 Vũ khí (`Arc IV → Arc VII`)
| # | Tên vũ khí · Dòng · Mốc nhận · Giá mua | `+0 / +1 / +2 / +3` | Lịch sử, HD-2D & Hiệu ứng gốc | Rẽ nhánh Công năng (`+3A / +3B`) |
|---|---|---|---|---|
| **S1** | **Thiết bị Đối soát `AURUM-S4`** ★ · `UTOPIA` · Arc IV · `0` *(Khởi đầu)* | **`48 / 57 / 67 / 78`** | Bản cầm tay khung bạc kẹp sổ bìa xám · `-5 TP`, `+4 AGI`, `+10%` *Tái Phân Bổ Nhịp*. | **A:** Đồng đội được đảo lượt thêm `+5 TP` · **B:** **Chốt tích hợp tự động giữ `85%`** dưới khóa quyền. |
| **S2** | **Bút Đọc Cơ Học Không Mạng** · `Ngoại tuyến` · Arc IV · `860 Cred` | **`50 / 57 / 66 / 76`** | Máy quét pin rời in giấy nhiệt tiệm Marcus · Miễn khóa quyền, `+15%` lá chắn *Cầu Chuyển Mạch*. | **A:** *Đóng Băng* chặn thêm `+1` lần buff · **B:** Cuối vòng hồi `+5 TP` đồng đội thấp `TP` nhất. |
| **S3** | **Máy Xung Thanh Khoản `V2.4`** · `UTOPIA` · Arc IV · `0` *(Sau Corvus)* | **`58 / 64 / 72 / 80`** | Khối phát hổ phách mã `CAP-V2.4-CROSS` · `-5 TP`, `+5 FOC`, `+15%` *Kiểm Toán Sai Lệch*. | **A:** *Đòn Bẩy Đối Soát* thêm `+5 TP` · **B:** Trần lá chắn *Quỹ TP* lên `20% Max HP`. |
| **S4** | **Bộ Cắt Tín Hiệu `A-07`** *(Độc bản)* · `Tiền chiến` · Arc V · `0` *(Kho `SENTINEL`)* | **`66 / 71 / 77 / 84`** | Hộp nhiễu trắng lưới đồng tiền chiến · Tự **`Pen 30% TDEF`**, `+20%` cắt chi viện; công kích tự nạp `+35% Heat` *(hỗ trợ `0` Heat)*. | **A:** *Cắt Kênh* đẩy lùi thêm `-5 INIT` · **B:** Hạ nhiệt xuống `+25%` & `+15% StatusRES`. |
| **S5** | **Bàn Điều Tần Ranh Giới** · `Ngoại tuyến` · Arc VI · `1.250 Cred` | **`70 / 73 / 76 / 80`** | Công tắc gạt tay bakelite trạm `DREAM` · Miễn khóa quyền, `+20% StatusRES` cho đồng đội trong `DREAM`. | **A:** `+15%` DMG lên thực thể dữ liệu · **B:** *Bảo Hiểm Hạ Tầng* hồi lên `20% Max HP`. |
| **S6** | **Chìa Khóa Tổng Sổ `Six-Seal`** *(Độc bản)* · `UTOPIA` · Arc VII · `0` *(Sảnh Hội đồng)* | **`74 / 76 / 79 / 82`** | Khối chuẩn sáu rãnh Hội đồng · `-5 TP`, `+6 AGI`, `+6 FOC`; **chốt tích hợp tự động giữ `90%`** dưới khóa quyền. | **A:** CD *Tổng Sổ* giảm còn `2 vòng` · **B:** Kỹ năng hỗ trợ tự xóa `1` trạng thái bất lợi. |

### 3.5. Biểu Giá Khung Bảo Hộ (`Khe 2`) & Mô-đun Phụ Trợ (`Khe 3`)
- **Khe 2 — Khung Bảo hộ (giá chuẩn theo bậc Arc):** Arc I `300 Cred` · Arc II `500 Cred` · Arc III `750 Cred` · Arc IV `950 Cred` · Arc V `1.200 Cred` · Arc VI `1.450 Cred` · Arc VII `1.700 Cred`. *(Dòng `UTOPIA` nhẹ `AGI +2~4`, `TDEF` cao; dòng `Ngoại tuyến` `PDEF`/`HP` cao, miễn khóa quyền, `-2~3 AGI`; dòng `Tiền chiến` cân bằng `PDEF/TDEF` & giảm phản chấn Quá Nhiệt `-4% HP`.)*
- **Khe 3 — Mô-đun Phụ trợ (thay ngoài trận):** **`Chốt Cách Ly Cơ Học`** (`400 Cred`, giữ `75%` `UTOPIA` khi bật giữa trận bằng 1 Hành động Chính) · **`Lõi Tụ Nhiệt Tiền chiến Cấp I / II / III`** (`450 / 900 / 1.400 Cred`, `+6/+8/+12 Wpn`, bật/tắt `0` lượt) · **`Cuộn Băng Analog Cấp I / II`** (`450 / 950 Cred`, `+15%/+25% StatusRES` chống hiệu ứng nhận thức `DREAM`) · **`Bộ Tản Nhiệt Dầu Kép Cấp I / II`** (`420 / 880 Cred`, `-8%/-12% Heat` tuân trần `-20%`) · **`Thiết bị Đối soát Kế thừa`** (`0 Cred`, gắn duy nhất `1` người ngoài trận khi Seraphine vắng mặt).

---

## 4. BIỂU GIÁ NÂNG CẤP THEO DÒNG, NGUỒN NGUYÊN LIỆU CỐ ĐỊNH & THÁO DỠ (`[ĐỀ XUẤT 0.1.1]`)

### 4.1. Chi phí Nâng cấp Cụ thể Theo Dòng Công Nghệ & Tháo dỡ (`Salvage`)
| Dòng công nghệ | **`+1`** *(Mở Arc II)* | **`+2`** *(Mở Arc IV)* | **`+3` Rẽ nhánh A/B** *(Mở Arc V–VI)* | Đổi nhánh `A ↔ B` | Tháo dỡ (`Salvage`) |
|---|---|---|---|---|---|
| **`UTOPIA`** | `300 Cred` · `2 Hợp kim + 1 Mạch Cấp phép` | `650 Cred` · `3 Hợp kim + 2 Mạch Cấp phép` | `1.300 Cred` · `4 Hợp kim + 3 Mạch + 2 Lõi Analog` | `400 Cred + 1 Mạch` | Hoàn **`65%`** nguyên liệu *(làm tròn lên cho nguyên liệu hiếm)* + **`50%` `Cred` nâng cấp** *(không tháo đồ độc bản)*. |
| **`Ngoại tuyến`** | `320 Cred` · `2 Hợp kim + 1 Gioăng` | `700 Cred` · `3 Hợp kim + 2 Gioăng` | `1.350 Cred` · `4 Hợp kim + 3 Gioăng + 2 Lõi Analog` | `400 Cred + 1 Gioăng` | Như trên. |
| **`Tiền chiến`** | `420 Cred` · `2 Hợp kim + 1 Tụ Nhiệt` | `880 Cred` · `3 Hợp kim + 2 Tụ Nhiệt` | `1.600 Cred` · `4 Hợp kim + 2 Gioăng + 2 Tụ Nhiệt` | `450 Cred + 1 Tụ Nhiệt` | Như trên. |

### 4.2. Nguồn Cung Nguyên Liệu Cố Định Theo Arc (`Mạch chính tối thiểu` / `Khám phá đầy đủ`)
| Arc | `Hợp kim` | `Mạch Cấp phép` | `Gioăng & Cáp` | `Tụ Nhiệt` *(Hiếm)* | `Mô-đun VITA` | `Lõi Analog` *(Hiếm)* | Nguồn cố định tiêu biểu trên bản đồ |
|---|---:|---:|---:|---:|---:|---:|---|
| **Arc I (`VITA`)** | `6 / 9` | `3 / 5` | `4 / 6` | `0 / 0` | `3 / 5` | `0 / 1` | Kho bảo trì tầng 3, Giếng Nuôi Tạng Sâu, thưởng `V-S`. |
| **Arc II (`LABORA`)** | `8 / 13` | `3 / 5` | `6 / 9` | `1 / 3` | `2 / 3` | `1 / 2` | Xưởng Orin, dây chuyền 4, thử tải `L-S03` (`+2 Tụ`). |
| **Arc III (`DOMUS`)** | `8 / 13` | `3 / 5` | `7 / 11` | `1 / 2` | `4 / 6` | `1 / 2` | Kho thợ Khu 7–9, bơm lọc `LEVIATHAN`, rương cứu hộ. |
| **Arc IV (`AURUM`)** | `10 / 16` | `6 / 10` | `6 / 10` | `2 / 4` | `2 / 4` | `2 / 4` | Tiệm Marcus, chợ cải tạo, 3 Trụ Corvus, việc phụ `A-S`. |
| **Arc V (`SENTINEL`)** | `10 / 16` | `5 / 8` | `7 / 11` | `2 / 5` | `2 / 4` | `3 / 5` | Phân hệ `ARGUS`, kho vũ khí cũ, lối thông gió `D01`. |
| **Arc VI (`MNEMOS`)** | `10 / 15` | `4 / 7` | `6 / 10` | `2 / 4` | `4 / 6` | `4 / 7` | Phòng lạnh `DREAM`, kho băng cũ, việc phụ `M-S`. |
| **Arc VII (`Trung tâm`)** | `8 / 12` | `4 / 6` | `6 / 9` | `2 / 4` | `3 / 5` | `3 / 5` | Hầm kỹ thuật Lõi, kho Hội đồng, rương trước cao trào. |
| **TỔNG 7 ARC** | **`60 / 94`** | **`28 / 46`** | **`42 / 66`** | **`10 / 22`** | **`20 / 33`** | **`14 / 26`** | **Mạch chính cần nâng 4 vũ khí lên `+3`: `36 Hợp kim, 12 Mạch, 12 Gioăng, 8 Analog` → Tồn kho dư `24 / 16 / 30 / 10 / 20 / 6` cho đổi đồ phong tỏa & bảo trì (`0` grind)!** |

---

## 5. KINH TẾ `CRED`, SINH TỒN PHONG TỎA & BẢNG THU – CHI THỰC TẾ 7 ARC (`[ĐỀ XUẤT 0.1.1]`)

### 5.1. Vật tư Chiến đấu, `Calibration Kit` & Sinh tồn Phong tỏa (Arc IV–V)
- **Giá chuẩn `Cred` / Đổi Ngoại tuyến khi phong tỏa:** Gói Sơ cứu I/II (`80/220 Cred` hoặc `1 Hợp kim / 1 Mô-đun VITA`) · Ống Hồi Nhịp (`300 Cred` hoặc `1 VITA + 1 Gioăng`) · Bình Xả Nhiệt (`120 Cred` hoặc `1 Gioăng`) · Ống Giải Làm Dịu (`160 Cred` hoặc `1 VITA`) · Bộ Bảo Trì Độ Mòn (`60 Cred` hoặc miễn phí `1 lần/mốc` tại Xưởng Orin) · **`Calibration Kit`** (`450 Cred` hoặc `3 Gioăng + 2 Hợp kim`).
- **Bảo đảm không softlock khi `AURUM` đóng băng / `SENTINEL` thu hồi quyền:** (1) Xưởng Cấp 0 Orin bảo trì miễn phí & đổi nguyên liệu lấy thuốc/`Chốt`/`Cal Kit`; (2) Sổ giấy Marcus cấp phiếu đối ứng ghi sổ không lãi (`CLEARING_BRIDGE ≥ Đủ cục bộ`) hoặc đổi phụ tùng (`Thiếu`); (3) Thu hồi thực địa rương cố định; (4) **2 rương `Calibration Kit` miễn phí cố định** trước Corvus (Arc IV) và trước `ARGUS`/Thane (Arc V), cộng 3 mốc hoàn điểm miễn phí đầu Arc II, IV, VI.

### 5.2. Bảng Thu – Chi Thực Tế Từng Khoản 7 Arc *(Số dư cuối mỗi Arc luôn `> 0` · 0 giai đoạn âm tiền)*

#### Bảng 5.2a — Người chơi đi **Mạch chính thuần** *(Đã duyệt ngân sách thử nghiệm **`29.000 Cred`** gồm đệm `+2.000 Cred` chống âm tiền khi tiêu hao thêm vật tư/hoàn điểm; giữ đối chiếu gốc `27.000 Cred`)*
| Arc | Thu `Cred` *(Gốc `27k` → Thử nghiệm `29k`)* | Vũ khí & Nâng cấp | Giáp (Khe 2) | Mô-đun (Khe 3) | Vật tư & Bảo trì | `Cal Kit` | Tổng chi | **Số dư cuối (`29k` \| `27k`)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Arc I** | `1.200 → 1.400` *(+200)* | `0` | `600` *(2 áo I)* | `0` | `360` | `0` | `960` | **`+440 \| +240`** |
| **Arc II** | `2.200 → 2.400` *(+200)* | `940` *(K1/L1/O1 `+1`)* | `500` *(áo Orin)* | `450` *(Lõi I)* | `300` | `0` | `2.190` | **`+650 \| +250`** |
| **Arc III** | `3.000 → 3.200` *(+200)* | `0` | `1.500` *(2 áo III)* | `450` *(Analog I)* | `560` | `0` | `2.510` | **`+1.340 \| +740`** |
| **Arc IV** | `3.800 → 4.100` *(+300)* | `2.350` *(K1/L1/O1 `+2`, S1 `+1`)* | `950` *(áo Sera)* | `400` *(Chốt)* | `480` | `0` | `4.180` | **`+1.260 \| +360`** |
| **Arc V** | `4.800 → 5.100` *(+300)* | `1.950` *(S1 `+2`, K1 `+3`)* | `1.200` *(áo Kael)* | `400` *(Chốt 2)* | `580` | `0` | `4.130` | **`+2.230 \| +1.030`** |
| **Arc VI** | `5.600 → 6.000` *(+400)* | `2.700` *(L1/O1 `+3`)* | `1.450` *(áo Lyra)* | `950` *(Analog II)* | `580` | `450` | `6.130` | **`+2.100 \| +500`** |
| **Arc VII** | `6.400 → 6.800` *(+400)* | `1.300` *(S1 `+3`)* | `3.400` *(2 áo VII)* | `880` *(Tản II)* | `720` | `450` | `6.750` | **`+2.150 \| +150`** |
| **TỔNG** | **`27.000 → 29.000`** | **`9.240`** | **`9.600`** | **`3.530`** | **`3.580`** | **`900`** | **`26.850`** | **`+2.150 \| +150`** *(Chịu tải tới **`+30%` vật tư + `+2` `Cal Kit`** vẫn dư `+176 Cred`!)* |

#### Bảng 5.2b — Người chơi **Khám phá đầy đủ** *(mua thêm vũ khí trung/cuối game, nâng 6+ món gồm Tiền chiến lên `+3`, full giáp & mô-đun đa dòng, 3 `Cal Kit`)*
| Arc | Thu `Cred` | Vũ khí & Nâng cấp | Giáp (Khe 2) | Mô-đun (Khe 3) | Vật tư & Bảo trì | `Cal Kit` | Tổng chi | **Số dư cuối Arc** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Arc I** | `1.900` | `620` *(K2+L2)* | `600` | `0` | `400` | `0` | `1.620` | **`+280`** |
| **Arc II** | `3.500` | `1.880` *(K3 + 4 món `+1`)* | `1.000` | `450` | `360` | `0` | `3.690` | **`+90`** |
| **Arc III** | `4.800` | `1.480` *(K4+O4)* | `1.500` | `870` | `620` | `0` | `4.470` | **`+420`** |
| **Arc IV** | `6.200` | `4.190` *(K5+S2 + 3 món `+2`)* | `950` | `900` | `560` | `0` | `6.600` | **`+20`** |
| **Arc V** | `7.600` | `4.400` *(O6 + K6/L6 `+1/+2`)* | `1.200` | `800` | `640` | `450` | `7.490` | **`+130`** |
| **Arc VI** | `8.800` | `4.250` *(S5 + K6 `+3` + L7/O7 `+2`)* | `1.450` | `1.830` | `680` | `450` | `8.660` | **`+270`** |
| **Arc VII** | `9.600` | `4.000` *(L7/O7/S6 `+3`)* | `3.400` | `450` | `800` | `450` | `9.100` | **`+770`** |
| **TỔNG** | **`42.400`** | **`20.820`** | **`10.100`** | **`5.300`** | **`4.060`** | **`1.350`** | **`41.630`** | **`+770`** *(+ tồn kho nguyên liệu dồi dào)* |

---

## 6. VŨ KHÍ ĐỘC BẢN CHỐNG BẪY ĐẠO ĐỨC, 12 LOADOUT ENDGAME & 5 NHÁNH CỰC ĐOAN (`[ĐỀ XUẤT 0.1.1]`)

### 6.1. Nguyên tắc Vũ khí Độc bản (`Anti-Moral-Bait`)
Mọi vũ khí độc bản (`O3` từ thử tải `L-S03`, `K6` từ Vela hoặc hộp chứng cứ `SENTINEL`, `L6/S4` từ kho niêm phong qua hợp tác hoặc lối thông gió `D01`, `O7` từ Kors hoặc hộp khóa tên Orin, `K7/L7/O8/S6` ở Arc VI–VII) đều có **chỉ số nền y hệt nhau xuyên mọi nhánh đạo đức** — không bao giờ tồn tại "vũ khí mạnh nhất chỉ mở khi chọn nhánh tàn nhẫn".

### 6.2. Mười Hai Cấu Hình Cuối Game (`Lv 35–40` · 3 Cấu Hình / Nhân Vật)
| Nhân vật | Cấu hình 1 · **Build Thuần A** | Cấu hình 2 · **Build Thuần B** | Cấu hình 3 · **Build Lai A+B** |
|---|---|---|---|
| **Kael Ryn** | **K6** *+3A* (`UTOPIA`, chốt tự động `85%`) + Giáp `UTOPIA` + Khe 3 *Lõi Tiền chiến III* | **K1** *+3B* (đổi thành `Ngoại tuyến`) + Giáp Trạm Lõi `NT` + Khe 3 *Cuộn Băng Analog II* | **K7** *+3A* (`NT`) + Giáp `Tiền chiến` + Khe 3 *Bộ Tản Nhiệt II* |
| **Lyra Voss** | **L6** *+3A* (`Tiền chiến`) + Áo `UTOPIA` + Khe 3 *Bộ Tản Nhiệt II* | **L1** *+3B* (`NT` đặc chế analog) + Giáp `NT` + Khe 3 *Cuộn Băng Analog II* | **L7** *+3A* (`NT`) + Giáp `UTOPIA` + Khe 3 *Chốt Cách Ly* |
| **Orin Kade** | **O6** *+3A* (`Tiền chiến`) + Giáp `Tiền chiến` + Khe 3 *Bộ Tản Nhiệt II* | **O1** *+3B* (`NT`) + Giáp Trạm Lõi `NT` + Khe 3 *Cuộn Băng Analog II* | **O7** *+3A* (`NT`) + Giáp `Tiền chiến` + Khe 3 *Lõi Tiền chiến III* |
| **Seraphine** | **S6** *+3A* (`UTOPIA`, chốt `90%`) + Giáp `UTOPIA` + Khe 3 *Cuộn Băng Analog II* | **S1** *+3B* (`UTOPIA`, chốt `85%`) + Giáp `UTOPIA` + Khe 3 *Cuộn Băng Analog II* | **S4** *+3B* (`Tiền chiến`) + Giáp `NT` + Khe 3 *Bộ Tản Nhiệt II* |

### 6.3. Kiểm chứng Năm Nhánh Cực Đoan (Đã hiệu chỉnh kinh tế Seraphine rời đội)
1. **Toàn `UTOPIA`:** Dùng `Chốt Cách Ly` (bật bằng 1 Hành động Chính giữa trận) hoặc chốt tích hợp tự động (`K6/S1+3B/S6`) / Seraphine B-T2 để vượt *Khóa Xác Thực* Arc V.
2. **Toàn `Ngoại tuyến`:** Miễn nhiễm khóa quyền hành chính Arc IV–V; khi bước vào `DREAM` Arc VI–VII **vẫn phải kết hợp `RES`, `Cuộn Băng Analog` Khe 3 và *Mỏ Neo* của Lyra** vì đồ `Ngoại tuyến` không tự miễn nhiễm tác động nhận thức `DREAM`.
3. **Thiên `Tiền chiến`:** Vũ khí Khe 1 tự sinh nhiệt/xuyên giáp; kết hợp Orin A-T2 (`-10%`) + Bộ Tản Nhiệt Khe 3 (`-10%`, chạm trần `-20%`) + `TEC` + Bình Xả Nhiệt giữ an toàn dưới `100%`.
4. **Đội 3 người thiếu Seraphine (Arc V–VII — sửa tính toán kinh tế chống động lực giết NPC):**
   - Chi phí đã đầu tư vào Khe 1 của Seraphine tại Arc IV (`S1` nâng `+1/+2` = **`950 Cred`** + `6` nguyên liệu) là **chi phí chìm không thu hồi được**; Khe 2 (`950 Cred`) và Khe 3 (`400 Cred`) trả về kho chung tái sử dụng được cho đội 3 người.
   - Chi phí tránh được từ Arc V–VII (`S1+3`: `1.300` + Giáp VII: `1.700` + vật tư riêng: `850` = **`3.850 Cred` gộp**) bị bào mòn trực tiếp bởi **chi phí vật tư & bảo trì tăng thêm cho đội 3 người thiếu *Turn Reallocate* (`+750–950 Cred`)** và **`950 Cred` chi phí chìm** → **Chênh lệch ròng thực tế chỉ còn `~1.950–2.150 Cred`** (vừa đủ mua dự phòng thêm thuốc & 1 mô-đun bù thiếu người, **hoàn toàn không tạo "phần thưởng kinh tế lớn"**). Đặc biệt, chênh lệch này **giống hệt nhau giữa nhánh Seraphine sống rời đội làm phản biện độc lập với nhánh cô tử vong** — tuyệt đối **không có bất kỳ động lực kinh tế nào khuyến khích người chơi để cô chết**!
5. **Ít làm nhiệm vụ phụ (Chỉ đi mạch chính):** Chứng minh trực tiếp bằng Bảng 4.2 & 5.2a: với ngân sách thử nghiệm `29.000 Cred` (đệm `+2.000` so với gốc `27.000`), số dư cuối mọi Arc luôn dương (`+2.150 Cred` cơ bản, `+176 Cred` ngay cả khi tiêu hao thêm `+30%` vật tư và `+2` `Cal Kit`) cùng tồn kho dư `24/16/30/10/20/6` nguyên liệu sau khi nâng trọn 4 vũ khí lên `+3`, `0` grind bắt buộc.

---

## 7. PHÂN TÁCH ĐÃ DUYỆT, ĐỀ XUẤT THỬ NGHIỆM & BÀN GIAO SANG MÔ PHỎNG `3d.1`

- **Đã duyệt kiến trúc:** Kiến trúc 3 khe, 3 dòng công nghệ, quy tắc Khe 3 & tương tác Tiền chiến Khe 1/3, tách miễn nhiễm hành chính khỏi `DREAM`, công thức nội suy `+0/+1/+2/+3` (`16–86`) và nguyên tắc chống bẫy đạo đức.
- **Đang ở `[ĐỀ XUẤT 0.1.1 — CHƯA KHÓA CÂN BẰNG]`:** Giá mua/nâng cấp cụ thể, tồn kho nguyên liệu từng Arc và thông số chi tiết 28 vũ khí (được trích xuất sang JSON làm đầu vào cho bộ mô phỏng `tools/combat_sim/` ở Đợt `3d.1`).
