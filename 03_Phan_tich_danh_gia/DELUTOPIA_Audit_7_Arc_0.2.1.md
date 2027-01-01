# DELUTOPIA — Báo Cáo Kiểm Toán Liên Arc (Đợt 2e · Bản 0.2.1)

> **Đính chính 01-01-2027:** Bản này giữ nguyên làm hồ sơ lịch sử. Một số kết luận “Đạt” và “Khớp 100%” không còn đúng (tuyến hai mẹ con Khu 7, vật chứng 17 phút, Mảnh 2 và tên Lệnh 7 xuất hiện ở `C04` Arc IV chứ không phải `D03`; nhánh *Nghiêng về tháo khóa* sang IIIb đã chốt là không mở). Xem [rà soát 0.2.2](./DELUTOPIA_Ra_soat_Cot_truyen_0.2.2.md).

**Phiên bản:** Audit 0.2.1 · **Ngày hoàn thành:** `30-12-2026` · **Trạng thái:** Hoàn tất kiểm toán nền tự sự 7/7 Arc `0.2` (chờ tác giả duyệt khóa nền tự sự trước khi chuyển sang Combat `0.2` và Scene Script).  
**Phạm vi kiểm toán:** Toàn bộ 7 đề cương cảnh độc lập `0.2` tại [02_Kich_ban_hien_co/](../02_Kich_ban_hien_co/), đối chiếu chéo với [Canon tóm tắt](../04_Tong_hop/UTOPIA_Canon_Tom_tat.md), [World Bible 0.4.1](../04_Tong_hop/World_Bible/00_INDEX_UTOPIA_World_Bible.md), [Hồ sơ 6 Lãnh đạo](../04_Tong_hop/Ho_so_Lanh_dao/00_INDEX_Ho_so_Lanh_dao.md), bộ [Character_Arc_1.2_De_xuat](../02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/00_TONG_HOP_Character_Arc_1.2_De_xuat.md), kịch bản [Đêm 47 0.2](../02_Kich_ban_hien_co/UTOPIA_Dem_47_Kich_ban_0.2.md) và đoạn thử [Gõ cửa](../02_Kich_ban_hien_co/DELUTOPIA_ELYSIUM_Go_cua_0.1.md). Các bản `0.1` gốc được bảo toàn nguyên vẹn để đối chiếu.

---

## 0. PHẠM VI KIỂM CHỨNG: TỰ ĐỘNG VS. THỦ CÔNG (TRUNG THỰC PHƯƠNG PHÁP)

Báo cáo này **tách bạch tuyệt đối** giữa những gì công cụ tự động đã kiểm tra và những nội dung mới chỉ được kiểm toán thủ công (không tuyên bố kiểm chứng tự động cho phần đọc đối chiếu):

| Lớp kiểm tra | Công cụ / Phương pháp | Phạm vi đã xác nhận | Giới hạn (chưa kiểm tự động) |
|---|---|---|---|
| **Tự động (Script Python 3)** | `python3 tools/check_utopia.py` và script quét liên kết Markdown | Quét bất biến canon dạng mẫu (biến trong lời thoại, trần `DREAM`, luật không thể hồi sinh người đã mất, quyền `6/6`, trạng thái tiêu đề, liên kết nội bộ) trên toàn kho `02_Kich_ban_hien_co/` & `04_Tong_hop/` | Không thay thế được việc kiểm tra logic rẽ nhánh sâu, cân bằng số học combat, ngữ nghĩa nhân vật hay độ hấp dẫn chơi lặp lại. |
| **Thủ công (Đọc đối chiếu liên Arc)** | Rà từng cảnh, bảng điều kiện, cây kết thúc, nhật ký sự kiện và vòng đời NPC trên cả 7 tệp `0.2` + `World Bible 0.4.1` + `Hồ sơ 01–05` | Phát hiện và vá dứt điểm **10 hạng mục Đợt 2e** cùng 4 lỗi liên tục phát sinh (như lỗi ghi nhầm *Tessa* còn sống ở Arc VII, lỗi không xét `NIA_STATUS` ở `D2`, lỗi bỏ qua sinh tử *Kai* ở `C1`) | Mọi bảng mô phỏng chiến đấu ở 7 Arc mới là **mô phỏng ngân sách hành động trên giấy (`[THỬ NGHIỆM — CHƯA KHÓA CÂN BẰNG]`)**, chưa kiểm thử công thức sát thương, chi phí kỹ năng hay độ khó thực tế. |

---

## 1. DÒNG THỜI GIAN LIÊN TỤC 7 ARC, KHOẢNG NGHỈ & DANH MỤC PHIÊN `DREAM`

### 1.1. Timeline chiến dịch Năm +47 (từ `P01` Arc I tới hậu kỳ 6–12 tháng)

| Chặng | Thời lượng trong bản `0.2` | Khoảng nghỉ sau Arc | Cộng dồn ước tính | Ghi chú đồng bộ với [World Bible Tập 1](../04_Tong_hop/World_Bible/01_Lich_su_va_Dong_thoi_gian.md) |
|---|---:|---:|---:|---|
| **Trước Arc I** | 2–3 tháng | — | — | Seraphine phác `CLEARING_BRIDGE` trong sổ bìa xám (cộng thời gian tới Arc IV khớp câu thoại *"sáu tháng"* với Darius). |
| **Arc I · `VITA`** | 5 ngày (`Ngày 1–5`, 25 cảnh) | **3–4 tuần** *(21–28 ngày)* | ~26–33 ngày | Khớp Tập 1 (`4–7 ngày`). Orin là khách đồng hành; Seraphine bắt máy từ xa ở `D04`. |
| **Arc II · `LABORA`** | 6 ngày (`Ngày 1–6`, 22 cảnh) | **4–6 tuần** *(28–42 ngày)* | ~60–81 ngày | Khớp Tập 1 (`5–7 ngày`). Orin vào đội chính thức; Seraphine hỗ trợ từ xa; Thane không nhìn thấy Kael tại `B01`. |
| **Arc III · `DOMUS`** | 4–5 ngày (cao trào bão **72 giờ**, 24 cảnh) | **2–3 tuần** *(14–21 ngày)* | ~78–107 ngày | Khớp Tập 1 (`3–5 ngày`). Giờ `36–46` đồng bộ ban ngày `06:00–16:00` ngày 3 (`B03`), đêm `B04–B05` máy bơm ngừng. Seraphine xuống thực địa ở `D03` (mượn mã lộ ở `D04`). |
| **Arc IV · `AURUM`** | **9 ngày** (`Ngày 1–9`, 24 cảnh — Hồi D kéo dài Ngày 6–9 phủ trọn cú sốc 72 giờ) | **1–2 tuần** *(7–14 ngày)* | ~94–130 ngày | **Lệch nhẹ đã ghi nhận (§8.2):** Tập 1 ghi `5–7 ngày`, trong khi Arc IV `0.2` mở sang `9 ngày` sau bản vá phủ đủ 72 giờ hậu chọn ở Hồi D. Vẫn nằm gọn trong tổng khung chiến dịch ~3,5–5 tháng. |
| **Arc V · `SENTINEL`** | 5–6 ngày (`Ngày 1–5/6`, 23 cảnh) | **3–7 ngày** | ~102–143 ngày | Khớp Tập 1 (`4–6 ngày`). Kael lần đầu gặp Thane ở hiện tại; mốc độ trễ **17 phút** đã đồng bộ trên cả 4 tệp (`Đêm 47 0.2`, `Tập 1`, `Arc I 0.2`, `Arc V 0.2`). |
| **Arc VI · `MNEMOS`** | 4–5 ngày (`Ngày 1–5`, 22 cảnh) | **2–5 ngày** | ~108–153 ngày | Khớp Tập 1 (`3–5 ngày`). Chuỗi dấu giờ Trang 4 đã sửa chuẩn hóa: `T+00:00` ký 4 trang → `T+00:30` vào buồng bảo tồn → **`T+06:30`** niêm phong trễ đúng 6 tiếng. |
| **Arc VII · Thành phố Trung tâm** | **2 ngày cao trào** (`Đêm trước Ngày 1` → `Ngày 2`, 23 khối cảnh) | Hậu kỳ **6–12 tháng** *(riêng `D3b` chơi được đúng **7 tháng sau**, `06:00`)* | ~110–155 ngày *(~3,7–5,1 tháng)* | Khớp Tập 1 (`2–3 ngày` cao trào + tổng chiến dịch 101–157 ngày). |

### 1.2. Kiểm toán toàn bộ các phiên `DREAM` xuyên 7 Arc (Khớp 3 giới hạn cứng)

Mọi phiên đồng bộ sâu xuất hiện trong 7 Arc đều đã kiểm tra thủ công theo đúng 3 giới hạn cứng (**≤ 12 chủ thể / ≤ 20 phút / trạm có dây · điện & làm mát tại chỗ · cách ly vật lý + không thể hồi sinh người đã mất**):

| Vị trí cảnh | Loại phiên & Chủ thể | Giới hạn thời gian & Dàn lạnh | Giám sát ngoài phiên & Cách thoát | Kết quả kiểm toán |
|---|---|---|---|---|
| **Arc I `A02` / `C05`** | Quan sát trạm lâm sàng VITA–MNEMOS + gạt cầu dao tay | Bảng thông số `≤ 12 chủ thể / 20:00`, có dây & làm mát | Kỹ thuật viên trực phòng máy; gạt cầu dao cam cắt 100% | **Đạt** |
| **Arc IV `A03–A04`** | Buồng kín `DREAM` tuồn lậu chợ đen — **2 ghế thật** (Kael + Seraphine trong phiên; Lyra + Orin vận hành phần cứng bên ngoài) | Trần `≤ 20 phút`, máy phát & làm mát tại chỗ | Lyra/Orin trực ngoài buồng; phân tách rõ `Physical Isolation` vs. `Emergency Exit`; Seraphine chưa nghe tên `Matrix` trước `C04` | **Đạt** |
| **Arc VI `A02`** | Phiên thử cảm giác *Chậu nước ấm* (Kael hoặc Lyra + 1 tình nguyện viên = 2/12 chủ thể) | **5 phút** (trong chuẩn 20 phút) | Solen giám sát ngoài; ngắt sạch ngay khi nhấc tay khỏi chậu | **Đạt** |
| **Arc VI `B02` & `M-S01`** | Các phiên quét ngắn Cánh Thử nghiệm Cũ (`The Unfinished`, `The Choir`) | `≤ 20 phút`, đồng hồ & thanh nhiệt hiển thị song song | Nút `Emergency Exit` ngoài phòng máy | **Đạt** |
| **Arc VI `B04–C02`** | Phiên đối chứng Solen Vane: Solen (1) + 3 KTV bảo vệ (3) + **4 nút lưu chiếu `Matrix`** (1 nút neo Dr. Voss + 3 nút giao tiếp phân vùng) + đội 3/4 người = **`11/12` hoặc `12/12` chủ thể** | Đếm ngược **`20:00`**, thanh nhiệt dàn lạnh cố định | **1 kỹ thuật viên giám sát ngoài phiên** tại bàn điều khiển; `Emergency Exit` **kết thúc hẳn phiên** trước khi chuyển sang `C03–C04` vật lý hoàn toàn | **Đạt (sau vá 2e)** |
| **Arc VI `D01`** | **Phiên cục bộ mới hoàn toàn** sáng ngày 4 sau chu kỳ hạ nhiệt (nghe ý nguyện Dr. Voss) | `15–20 phút` (dàn lạnh nguyên) hoặc **`6–8 phút`** trên ắc-quy/vòng lạnh phụ (nếu dàn lạnh hỏng) | Tách 100% khỏi cáp trục Core; không kéo phiên `C01–C02` qua đêm | **Đạt (sau vá 2e)** |
| **Arc VII `A02–A03`** | Phiên tham quan Khu phố Mẫu `ELYSIUM` & bài cứu hộ Đồng nhịp Nấc 2 (3–4 chủ thể) | **`20:00`** (rút ở phút 18 tại `A04`) | Cô trực bàn tiếp nhận ngoài rèm; `Break Sync` luôn sáng & `Emergency Exit` chủ động không bị phạt | **Đạt** |
| **Arc VII `A05`** | Phiên rìa sâu gặp `The Nameless` (3–4 chủ thể + 1 chủ thể biên) | **10 phút** tại buồng nối dây cục bộ | Đường nối cục bộ tách riêng trước phòng Hội đồng | **Đạt** |
| **Arc VII `B04`** | Trận thẩm định **`The Witness`** trong **Khoang Kiểm định `DREAM` có dây tiền Buồng Lõi** (3–4 thành viên + 1 nút phản chiếu chẩn đoán = 4–5/12 chủ thể) | **`20:00`**, nguồn trục + ắc-quy phụ + vòng nước lạnh riêng | **Solen Vane** (nếu còn tin tưởng) hoặc KTV an toàn độc lập của Ban Hạ tầng Chung trực ngoài kính cầm `Emergency Exit` & cầu dao cam `Physical Isolation` | **Đạt (sau vá 2e #9)** |
| **Arc VII `C1` Pha 3** | Phiên cuối cộng đồng `Matrix` khi `DREAM_SAFEGUARD` = *Đủ cục bộ* (**12 đại diện được các phân vùng ủy nhiệm**) | Đúng **12 người / 20 phút** tại trạm cục bộ | Lyra giữ đường truyền; 3 kết quả rõ ràng (đạt đồng thuận / hết 20 phút bất đồng / Kael cắt sớm) | **Đạt (sau vá 2e #8)** |

---

## 2. VÒNG ĐỜI 8 BIẾN TRƯỜNG TỒN & TRỤC TÂM LÝ `LYRA_BOUNDARY_STANCE`

*(Tất cả dùng thang mô tả 3 bậc **Thiếu / Đủ cục bộ / Bền vững** — tuyệt đối không có biến trường tồn thứ chín và không đọc tên biến hay số điểm trong lời thoại.)*

| Biến / Trục | Khởi tạo & Điều kiện thay đổi | Thời điểm chốt | Điểm tiêu thụ liên Arc |
|---|---|---|---|
| **1. `MEDICAL_REDUNDANCY`** | Arc I: gom từ `TESTED_PROTOCOL`, `V-S01`, kết cục `C04` & `D01` | Cuối Arc I (`D01–D02`) | Arc II–III (phụ tùng y tế & lịch khám Nia); Arc VII `P03`, `C1` (tải bệnh viện), `D1` (Nia đi học chỉ khi `NIA_STATUS` *Ổn định* + ≥ *Đủ cục bộ*). |
| **2. `CIVIL_MANDATE`** | Arc I: gom từ `PATIENT_OVERSIGHT`, công khai chứng cứ `D01`; cộng hưởng uy tín dân sự qua Arc II–V | Khởi chốt Arc I, phản chiếu xuyên Arc II–V | Arc IV (quyết định **Edda Vorn** có chào mời thâu tóm `CLEARING_BRIDGE` hay không); Arc V (điều kiện `A05`/`C05`); Arc VII `P03`, `B01`, `D1` (Edda tranh quyền nếu *Thiếu*), **`D3b`** (cùng `LABOR_AUTONOMY` phân 3 mức `06:00`). |
| **3. `RIN_RECORD`** | Arc I `B02` (Kael ký lời khai công khai — độc lập khỏi `B05` vẫn đạt *Bền vững*); cập nhật tại Arc V `A03` & `C02` (đối chất công khai vs. che giấu) | Chốt cuối tại Arc V `C02` (trước phán quyết `C04`) | Arc III (`D04` cảnh báo sớm từ Rin); Arc V `C04` (trục thứ ba của **18 tổ hợp Rin** trong Bảng A); Arc VII `P03`, `B01`, `C2`, `D1`, `D2`, `D3a`. |
| **4. `LABOR_AUTONOMY`** | Arc II: lò ép giữ được hay tắt, thương lượng tổ Kors–Lena–Bên Ngoài, thỏa ước `D01` | Cuối Arc II (`D01`) | **Arc III `C01–C04`** (quyết định trực tiếp **6 / 7 / 8 lượt** trận sân kho DOMUS!); Arc IV (mắt xích `LABORA` của cầu đối ứng); Arc VII `P03`, `C1`, **`D3b`** (cùng `CIVIL_MANDATE` phân 3 mức `06:00`). |
| **5. `FOOD_BUFFER`** | Arc III: 5 thẻ ca cho 6 đầu việc, bảo toàn ống/nhiệt sân kho `C01–C04`, quyết định **Mở kho vs. Khóa kho** ở `C04` *(khóa kho dù đủ vật tư vẫn chốt `FOOD_BUFFER` Thiếu do đứt mạng chia phần, đổi lại giữ khẩu phần Khu 7 lâu hơn)* | Cuối Arc III (`C04–D05`) | Arc IV (mắt xích kho `DOMUS` + áp lực đói 72 giờ); Arc VII `P03`, `B01` (cảnh báo của Mara), `C1` (tải lương thực–nhiệt), `D1`. |
| **6. `CLEARING_BRIDGE`** | Arc IV: tách 3 nấc sạch — *Dự kiến trước trận `B05`* (cam kết có điều kiện Marcus) → *Thực xác nhận sau Corvus `C04`* (giáng cấp nếu đập trụ) → *Chốt hậu chính sách `D03`* | Cuối Arc IV (`D03`, tách khỏi mức sẵn sàng trước `D02` dùng xét sinh tử Seraphine) | Arc V (hậu cần dân sự); Arc VII `P03`, `C1` (tải thanh toán–liên lạc), **`D3b`** (điều kiện mức *Bền vững* trả thù lao thực cho kíp luân phiên). |
| **7. `SENTINEL_REFORM`** | Arc V: `A02` mở chuẩn bị → `A05` chốt năng lực cải cách trước trận (`S-S01`, `CIVIL_MANDATE`, Edda, 2 chữ ký) → `C05` chốt trường tồn | Cuối Arc V (`C05`) | Arc V `C04` (trục thứ nhất **18 tổ hợp Rin**, **3 trạng thái Thane**, **quyền mở két Vela**); Arc VI `P04`, `D04` (Ghế số 5); Arc VII `B01` (**khóa hay mở `6/6` Ending II**!), `C1` (Vela trợ chiến khi thiếu Seraphine). |
| **8. `DREAM_SAFEGUARD`** | Arc VI: tách 2 trụ cột — *(1)* Toàn vẹn hạ tầng vật lý `C03–C04` (xả van sạch + gạt `Physical Isolation` cam; `M-S03` chỉ hỗ trợ, không bắt buộc) và *(2)* Niềm tin Solen (Trang 4 + không xóa sổ `The Choir` ở `B02`) | Cuối Arc VI (`C04`) | Arc VII `C1` Pha 3 (**3 kịch bản `Matrix`** — toàn bộ / 12 đại diện 20 phút / tắt vĩnh viễn); **`C3b` cửa vào IIIb** (≥ *Đủ cục bộ*); `D3a` (số trạm dân sự tự ngắt); `D3b` (1 trong 4 điều kiện mức *Bền vững*). |
| **Trục tâm lý: `LYRA_BOUNDARY_STANCE`** | Tổng hợp 6 nguồn nhân quả Arc I–VI theo **quy tắc ưu tiên & phân giải hỗn hợp** (Arc VI `4.2`): Nhánh A/B Hồ sơ Voss, số phận Seraphine, cách xử lý ý nguyện Dr. Voss ở `D01`, `DREAM_SAFEGUARD`, `The Choir`, mức hạ tầng chung | Chốt tại Arc VI `D02` (kèm báo hiệu buông xuôi nếu có), công khai kiểm điểm tại Arc VII `B02` | Arc VII `B05`, `C3a`, `C3b` (khóa/mở Ending IIIa và IIIb đồng bộ Tập 2 §5.4; bảo toàn 100% Player Agency). |

---

## 3. TRẠNG THÁI CỤC BỘ (FOLDBACK) & NHẬT KÝ SỰ KIỆN LIÊN ARC

*(Giữ vững kỷ luật không sinh thêm biến trường tồn thứ chín.)*

| Loại dữ liệu | Nơi khởi sinh | Trạng thái / Nội dung | Điểm tiêu thụ & Hậu quả thực tế |
|---|---|---|---|
| **5 biến cục bộ Arc I** (`CLINICAL_EVIDENCE`, `PATIENT_OVERSIGHT`, `TESTED_PROTOCOL`, `DATA_INTEGRITY`, `NIA_CARE`) | Arc I (`B01–C04`) | Foldback sau `D01–D02` vào `MEDICAL_REDUNDANCY`, `CIVIL_MANDATE` và **`NIA_STATUS`** | Không tồn tại riêng ở Arc II–VII; riêng `DATA_INTEGRITY` ảnh hưởng vốn dữ liệu của Edda ở Arc II/IV/V. |
| **Cờ số phận `NIA_STATUS`** | Arc I `D02` | 3 mức độc lập: ***Ổn định*** / ***Phụ thuộc bảo trì khẩn*** / ***Không qua khỏi*** | **Xét trước `MEDICAL_REDUNDANCY`** tại Arc II (cảnh về nhà), Arc III (`P03` sửa bản lề lớp học vs. tủ trạm xá, `B05`, `D01`), Arc VII (`P03`, `D1`, `D2`). |
| **Nhật ký sự kiện Edda sao hợp đồng** | Arc II (`B04` / `D01`) | Ghi nhận Edda có sao được hợp đồng phụ lục LABORA hay không | Chuyển sang Arc IV (đòn bẩy mặc cả vốn của Edda nếu `CIVIL_MANDATE` *Thiếu*). |
| **Điều kiện cục bộ `KAI_RELIEF_READY`** | Arc III (`B01–C03`) | `= đã tập ca thay VÀ nước đã chạy` (tập ca nhưng chưa chạy nước vẫn cần cáng) | Chốt sinh tử **kỹ sư Kai** ở `C04` Arc III → mang trạng thái sống/chết của Kai sang Arc VII `P03`, `C1`. |
| **Nhật ký cảnh báo của Rin & Tuyến Khu 7** | Arc III (`D01`, `D04`) | Rin có báo tin sớm về động thái `AURUM–SENTINEL` không; đồng hồ cơ trạm bơm đêm `B04–B05` (không lộ chi tiết bịt tai trước *Gõ cửa*) | Arc IV (`P02` nhận cảnh báo sớm); Arc VII (`P03`, `A02`, `D1`, `D2`, `D3a` cả hai biến thể cổng). |
| **Sẵn sàng Cầu Đối Ứng trước `D02` & Cuốn sổ bìa xám** | Arc IV (`B05`, `C04`, `D02`) | Xét 7 trường hợp Seraphine + đường chuyển sổ bìa xám & thiết bị đối soát kế thừa (kể cả qua tủ khóa Marcus ở nhánh Draxen thủ tiêu) | Chống đứt mạch Mảnh 2 Hồ sơ Voss & Lệnh 7 sang Arc V; quyết định đội hình 3/4 người suốt Arc V–VII. |
| **Đường mở két Thane & Dư chấn phá két** | Arc V (`D02`) | Mở bằng Thane / Vela / Orin phá chốt cơ học (rách gioăng cổ tay + mất một phần biên bản thương vong) | Arc VI `P01` (Orin thay gioăng), `P04` (độ đầy đủ biên bản gửi Hội đồng); Arc VII `P01` (băng dầu cổ tay Orin). |
| **Quan hệ Kael–Lyra sau Hồ sơ Voss** | Arc V (`D03`) | **Nhánh A** *(Tin cậy có điều kiện)* vs. **Nhánh B** *(Rạn nứt không hàn gắn)* | Arc VI `P01` (khoảng cách vật lý), `D02` (vết gãy trọng số cao trong `LYRA_BOUNDARY_STANCE`); Arc VII `B02`, `C3a`. |
| **Hậu quả `The Choir` & Ý nguyện Dr. Voss** | Arc VI (`B02`, `D01`) | Giải cứu vs. chủ động xóa sổ `The Choir` (**4 ghế trống lạnh**); Dr. Voss ở lại `Matrix` theo ý nguyện vs. bị kéo về thân xác suy yếu | Arc VI `C04` (trần `DREAM_SAFEGUARD` & niềm tin Solen), `D02`; Arc VII `P03`, `C1` Pha 3, `D1`. |
| **Báo hiệu nhánh buông xuôi** | Arc VI `D02` → Arc VII `B02` | Chỉ kích hoạt khi người chơi chủ động chọn ở `D02` lúc *Giữ ranh giới* và xác nhận lại 1 lần ở `B02` | Mở tùy chọn Ending IIIa một cách có báo trước, không đảo ngược bất ngờ ở phút chót. |

---

## 4. MA TRẬN KẾT CỤC NHÂN VẬT & NHÂN CHỨNG THEN CHỐT XUYÊN ARC

### 4.1. Bảy trường hợp Seraphine Dune (Đồng bộ Arc IV `0.2` · `Hồ sơ 02 §5.2` · Arc V–VII `0.2`)

| Nhóm trạng thái | Các trường hợp trong Ma trận 7 ca | Đội hình chiến đấu Arc V–VII | Hiện diện & Vai trò tại Arc VII |
|---|---|---|---|
| **Sống — Ở lại đội** *(3 ca)* | Đường 1 (*Bền vững*); Đường 1 (*Đủ cục bộ* + Kael nhận chia trách nhiệm); Đường 3 (*Thiếu* vết thương nặng hoặc *Đủ cục bộ / Bền vững*) | **Đủ 4 người** (`12/12` chủ thể ở Arc VI; chu kỳ **4 góc nhìn** `The Witness`) | Trực tiếp tham chiến `A03`, `B04`, `C1`/`C2`; đối chất cha tại `B01`; chọn Hướng A hoặc B tại `D1`/`D2`. |
| **Sống — Rời đội làm hậu phương** *(2 ca)* | Đường 1 (*Đủ cục bộ* + Kael từ chối chia trách nhiệm tái thiết); Đường 2 (*Có ít nhất 1/3 lớp bảo vệ*) | **Đội 3 người** (**KHÔNG trả lại slot combat thứ tư**; ô 4 trống thật + dùng thiết bị đối soát kế thừa + chu kỳ **3 góc nhìn** `The Witness`) | **Tái xuất độc lập tại Arc VII:** gọi vào trạm `P03`, đứng cạnh ghế `AURUM` tại `B01` với tư cách **người phản biện thể chế độc lập**, quan sát đối chất `C2` Pha 2 và hiện diện trong hậu kỳ `D1`/`D2` *(khôi phục đầy đủ ở Đợt 2e #6)*. |
| **Tử vong** *(2 ca)* | Đường 1 (*Thiếu* — bạo loạn 72 giờ); Đường 2 (*Thiếu đồng thời cả 3 lớp bảo vệ* — bị đội Draxen thủ tiêu) | **Đội 3 người** (ô 4 trống thật + thiết bị đối soát kế thừa + cuốn sổ bìa xám chuyển qua Marcus) | **Tuyệt đối không xuất hiện sống** ở Arc V–VII; ghế trống & chiếc ca sắt úp ngược ở `P01`, phản ứng lạnh băng của Darius tại `B01`; tác động mạnh vào `LYRA_BOUNDARY_STANCE`. |

### 4.2. Mười tám tổ hợp Rin Ahn, Ba trạng thái Thane & Ghế số 5 (`6/6`)

*(Đối chiếu chéo 18 tổ hợp = `3 SENTINEL_REFORM × 2 Phán quyết Thane × 3 RIN_RECORD` từ `Hồ sơ 05` & Arc V `0.2` sang Arc VII `0.2`.)*

| Tổ hợp nguồn (Arc V) | Số phận Rin Ahn (Bảng A) | Trạng thái Thane & Ghế số 5 | Khả năng vào Ending II (`6/6`) | Nhân chứng chất vấn ở Arc VII |
|---|---|---|---|---|
| Cải cách ≥ *Đủ cục bộ* + **Không giết Thane** + `RIN_RECORD` ≥ *Đủ cục bộ* *(4/18)* | **Sống nguyên vẹn** | Thane *Giữ lời* hoặc *Trung lập* (Vela cầm mã dự khuyết hợp thức) → **Ghế 5 hợp lệ** | **Mở (`6/6` khả dụng)** | **Rin Ahn** có mặt trực tiếp tại `B01`, `C2` Pha 2 và hậu kỳ `D1`/`D2`/`D3a`. |
| Cải cách ≥ *Đủ cục bộ* + **Không giết Thane** + `RIN_RECORD` *Thiếu* *(2/18)* | **Sống — Cắt đứt hẳn** | Ghế 5 hợp lệ (Thane hoặc Vela) | **Mở (`6/6` khả dụng)** | Rin chỉ lên tiếng qua kênh dân sự từ xa; **Orin Kade** chất vấn trực tiếp tại `C2` Pha 2. |
| Cải cách ≥ *Đủ cục bộ* + **Giết Thane** + `RIN_RECORD` ≥ *Đủ cục bộ* *(4/18)* | **Sống — Bị thương** | Thane chết, nhưng **Vela Korr kế nhiệm hợp thức** bằng mã ký quỹ tại `C05` → **Ghế 5 hợp lệ** *(vá 2e #5)* | **Mở (`6/6` khả dụng)** | **Rin Ahn** (nếu còn đủ sức/liên lạc) hoặc **Orin** chất vấn; Vela ngồi Ghế 5 tại `B01`. |
| Cải cách ≥ *Đủ cục bộ* + **Giết Thane** + `RIN_RECORD` *Thiếu* *(2/18)* | **Bị thương nặng — Rút lui mất dấu** | Thane chết, **Vela Korr kế nhiệm hợp thức** → **Ghế 5 hợp lệ** | **Mở (`6/6` khả dụng)** | **Orin Kade** chất vấn thay Rin tại `C2` Pha 2; Rin chỉ hiện ngắn ở hậu kỳ. |
| Cải cách *Thiếu* + **Không giết Thane** + `RIN_RECORD` *Bền vững / Đủ cục bộ / Thiếu* *(3/18)* | **Bị thương rút an toàn** (*Bền vững*) hoặc **Rút biệt tích** (*Đủ cục bộ/Thiếu*) | Thane *Trung lập* (nếu đủ chứng cứ gốc — tự ký bàn giao cho Vela) HOẶC Thane *Phản bội* (nếu thiếu chứng cứ — giữ ghế ép điều kiện cứng & chặn cửa `C1`) → **Ghế 5 vẫn hợp lệ** | **Mở (`6/6` khả dụng, đắt giá nếu Thane phản bội)** | **Orin Kade** chất vấn thay Rin tại `C2` Pha 2; Rin trở lại hậu kỳ I/III nếu ở nhánh *Bền vững*. |
| Cải cách *Thiếu* + **Giết Thane** + mọi `RIN_RECORD` *(3/18)* | **TỬ VONG** *(hành lang nhân chứng)* | **Draxen Mael** khóa chuyển giao → **Ghế số 5 BỎ TRỐNG (`5/6`)** | **KHÓA CỨNG (Ending II bất khả thi!)** | Chỉ dùng chứng cứ đã lưu; không bao giờ xảy ra tổ hợp *Ending II + Rin tử vong*. |

### 4.3. Các nhân chứng & NPC liên Arc trọng yếu khác

| Nhân vật | Điểm chốt sinh tử / trạng thái | Kiểm tra tính nhất quán tại Arc VII `0.2.1` |
|---|---|---|
| **Dr. Voss** | Arc VI `D01` *(tôn trọng ý nguyện ở lại `Matrix` vs. cưỡng ép kéo tỉnh lại trong thân xác suy yếu)* | Đồng bộ hoàn toàn tại `P03`, `C1` Pha 3 *(cả 3 kết quả phiên 12 đại diện khi `DREAM_SAFEGUARD` Đủ cục bộ)* và `D1`; giữ tuyệt đối luật **không thể hồi sinh người đã mất**. |
| **Nia Senn** | Arc I `D02` (`NIA_STATUS`: *Ổn định* / *Phụ thuộc bảo trì khẩn* / *Không qua khỏi*) | Đã vá `P03`, `D1`, `D2` xét **`NIA_STATUS` TRƯỚC `MEDICAL_REDUNDANCY`**: chỉ tới trường khi *Ổn định* + y tế đạt; *Phụ thuộc bảo trì khẩn* giữ cảnh kiểm van; *Không qua khỏi* tuyệt đối không xuất hiện sống. |
| **Kỹ sư Kai** | Arc III `C04` (`KAI_RELIEF_READY` + phân bổ cáng) | Đã vá `P03` & `C1`: chỉ lên tiếng trên radio/báo tin khi còn sống sau Arc III; ở `A05` (`The Nameless`) chỉ là ảnh ký ức thoáng qua. |
| **Tessa Quell** | Năm `-4` *(em gái Mara, đã tử vong lúc 14 tuổi)* | **Lỗi đã phát hiện và loại bỏ sạch trong Đợt 2e:** đã gỡ 2 chỗ ghi nhầm Tessa báo tin ở `P03`/`C1` Arc VII, thay bằng **Bram Tallow** và tổ chia phần Khu 7. |
| **Corvus Bell** | Arc IV `C04` (phi sát thương — hòa giải khi chuyển bảo lãnh vs. đối địch/giam giữ khi phá trụ) | `P03` & `C1` chỉ đưa Corvus lên tiếng đồng minh khi đã hòa giải; không mặc định hòa giải nếu trụ bị đập. |
| **Solen Vane** | Arc VI `B02` (`The Choir`) & `C04` (`DREAM_SAFEGUARD`) | Niềm tin Solen quyết định hỗ trợ trực tiếp tại `P03`, `B04` (giám sát ngoài kính `The Witness`), `C1` (trợ chiến khi thiếu Seraphine + tách nguồn `Matrix`) và `C3b`. |
| **Edda Vorn** | Arc I (`DATA_INTEGRITY`), Arc II (nhật ký sao hợp đồng), Arc IV & VII (`CIVIL_MANDATE`) | Nhất quán vai trò phe Tiếp Quản độc lập; nếu `CIVIL_MANDATE` *Thiếu*, tranh giành quản trị hạ tầng hậu tháo mạng ở `D1`. |
| **Hai mẹ con Khu 7** | Arc I (`A01b`/`D03`) → Arc III (`P01`/`B03`–`B05`/`D01`) → Arc VII (`P03`, `D1`, `D2`, `D3a`) | Đồng bộ 100% bệnh sử (đôi tay phục hồi tốt nhờ VITA, thân dưới suy yếu dần nên gõ bằng gót chân), không lộ hành động bịt tai trước *Gõ cửa*, có đủ cả 2 kết cục cho IIIa Cổng Mở (`Gõ cửa`) và Cổng Đóng (căn hộ Cấp 1). |

---

## 5. MA TRẬN KẾT THÚC — KIỂM TRA KHẢ NĂNG ĐẠT THỰC TẾ & LOẠI BỎ TỔ HỢP BẤT KHẢ THI

### 5.1. Kiểm chứng khả năng đạt của 4 nhánh kết thúc & 3 mức `D3b`

| Nhánh / Biến thể | Điều kiện kích hoạt đã chuẩn hóa | Khả năng đạt thực tế | Ghi chú đồng bộ |
|---|---|---|---|
| **Ending I (`C1` → `D1`)** | Cổng A Đóng + Khóa B Giữ đóng → Tháo mạng vật lý (không cần `6/6`) | **Luôn đạt được (100%)** kể cả ở nhánh yếu nhất | Bao phủ đủ 3 mức `DREAM_SAFEGUARD` (*Bền vững* / *Đủ cục bộ* với 3 kết quả phiên 12 đại diện / *Thiếu*). |
| **Ending II (`C2` → `D2`)** | Cổng A Đóng + Khóa B Giữ đóng → Ký `6/6` (bắt buộc đủ **6/6 ghế hợp lệ**) | **Đạt được ở 15/18 tổ hợp Rin–Thane** | **Bị khóa cứng đúng luật ở 3/18 tổ hợp** (`Giết Thane + SENTINEL_REFORM Thiếu`). |
| **Ending IIIa — Cổng A Mở (`C3a` → `D3a` #1)** | Cổng A Mở + Khóa B Nhả (không cần `6/6`; mở tự nhiên ở *Dao động* / *Nghiêng về tháo khóa*, hoặc *Giữ ranh giới* đã báo hiệu buông xuôi `D02` + `B02`) | **Đạt được thực tế** | Hậu kỳ khớp nguyên văn [Gõ cửa](../02_Kich_ban_hien_co/DELUTOPIA_ELYSIUM_Go_cua_0.1.md). |
| **Ending IIIa — Cổng A Đóng (`C3a` → `D3a` #2)** | Cổng A Đóng + Khóa B Nhả (cùng điều kiện Lyra như trên) | **Đạt được thực tế** | Hậu kỳ hòa tan trên thân xác thật tại căn hộ Cấp 1 (đồng bộ Tập 5 §6). |
| **Ending IIIb — Mức *Thiếu* (`C3b` → `D3b` #1)** | Vào IIIb (`LYRA_BOUNDARY_STANCE` ∈ {*Giữ ranh giới*, *Dao động*} + `DREAM_SAFEGUARD` ≥ *Đủ cục bộ*) **VÀ** `LABOR_AUTONOMY` = *Thiếu* **VÀ** `CIVIL_MANDATE` = *Thiếu* | **Đạt được thực tế (đã vá lỗi bất khả đạt ở Đợt 2e #3!)** | Dùng đúng phương án Tập 8 Chương 9 (không có ngủ đông). |
| **Ending IIIb — Mức *Đủ cục bộ* (`C3b` → `D3b` #2)** | Vào IIIb **VÀ** (`LABOR_AUTONOMY` ≥ *Đủ cục bộ* HOẶC `CIVIL_MANDATE` ≥ *Đủ cục bộ*) nhưng chưa đủ 4 biến *Bền vững* | **Đạt được thực tế** | Trực thay 14 giờ + thương lượng khẩn cấp + chuyển tải dịch vụ / giảm tiện nghi có đồng thuận (đã xóa hoàn toàn công nghệ ngủ đông ở Đợt 2e #4). |
| **Ending IIIb — Mức *Bền vững* (`C3b` → `D3b` #3)** | Vào IIIb **VÀ** cả 4 biến `LABOR_AUTONOMY`, `CIVIL_MANDATE`, `CLEARING_BRIDGE`, `DREAM_SAFEGUARD` đều = *Bền vững* | **Đạt được thực tế** | Hiệp ước Tương hỗ Hai Xã hội phi cưỡng chế (điều kíp luân phiên lúc `09:40`). |

### 5.2. Các tổ hợp bất khả thi đã bị loại bỏ / khóa tường minh

1. **`Ending II (6/6)` + `Rin Ahn tử vong`:** Bất khả thi vì Rin chỉ tử vong khi `Giết Thane + SENTINEL_REFORM = Thiếu`, mà chính điều kiện đó khiến Draxen phong tỏa Ghế số 5 (`5/6`) khóa cứng Ending II. *(Đã sửa đường thử #3 và `C2` Pha 2 ở Đợt 2e #5.)*
2. **`Ending IIIb` + `DREAM_SAFEGUARD = Thiếu`:** Bất khả thi theo Tập 2 §5.4 vì thiếu mạch tách nguồn và đặt lại ranh giới độc lập.
3. **`Ending IIIb` + `LYRA_BOUNDARY_STANCE = Nghiêng về tháo khóa` (chuẩn hiện hành):** Khóa theo Tập 2 §5.4; đường thuyết phục bằng Trang 4 chuyển sang IIIb chỉ được giữ riêng dưới nhãn **`[ĐỀ XUẤT CHỜ DUYỆT]`** *(Đợt 2e #2)*.
4. **Cưỡng chế sập cầu dao từ *Nghiêng về tháo khóa* để mở `Ending II` khi Ghế 5 trống:** Bất khả thi — cầu dao chỉ đóng Ending III, không thay thế phiếu hợp lệ `6/6`.
5. **`Nia tới trường` + `NIA_STATUS` = *Phụ thuộc bảo trì khẩn* hoặc *Không qua khỏi*:** Đã chặn tuyệt đối tại `P03`, `D1`, `D2` *(Đợt 2e #7)*.

---

## 6. KIỂM TRA NHÁNH ĐỘI 3 NGƯỜI YẾU NHẤT XUYÊN ARC V → VI → VII

Giả định kịch bản khắc nghiệt nhất: **Seraphine vắng mặt** từ Arc IV (ô 4 trống thật, dùng thiết bị đối soát kế thừa) + **bỏ qua các việc phụ hỗ trợ combat** (`S-S03`, `M-S03`) + **chọn hướng yếu/thiếu** (`SENTINEL_REFORM` *Thiếu*, Giết Thane làm mất Ghế 5 & Rin tử vong, đồ `UTOPIA` chưa gắn chốt ngoại tuyến ở Arc V, không dùng Đồng nhịp ở Arc VI–VII):

| Chặng kiểm tra | Rủi ro kẹt mềm tiềm ẩn | Kết quả kiểm toán thủ công trên bản `0.2.1` |
|---|---|---|
| **Arc V `B03` (`ARGUS`) & `C03` (Thane Pha 2)** | Thiếu Seraphine + thiếu `S-S03` + thiếu Vela + bị khóa tính năng đồ `UTOPIA` | **Qua được (trên giấy):** Bảng `3.1b` (5 vòng `ARGUS`) & bảng đội 3 người `C03` Pha 2 chứng minh đúng 1 hành động chính/người/vòng phá Trạm Áp Chế `Seed` để khôi phục đồ và giữ sống Rin qua trận (sau trận mới xét ma trận `C04`). |
| **Arc V `D01–D02` (Kho bản cứng & Két Thane)** | Draxen phong tỏa hồ sơ nội bộ, Thane chết, Vela yếu | **Qua được:** Vào kho bản cứng bằng **lối thông gió cơ học** (`D01`), mở két bằng **Đường 3 — Orin phá chốt cơ học** (`D02`, chịu dư chấn rách gioăng ở Arc VI `P01`). |
| **Arc VI `B02` (`The Choir`) & `C01–C04` (Solen 2 giai đoạn)** | Chỉ còn 3 người (`11/12` chủ thể), không dùng Đồng nhịp, bỏ qua `M-S03` | **Qua được (trên giấy):** Đường giải cứu *Tách Âm Vực* khả thi cho đội 3 người; bảng `3.1` Đường A thắng sạch Giai đoạn 1 ở **Nấc 0**; bảng `3.2` chứng minh đội 3 người **không làm `M-S03`** vẫn xả sạch 2 van và gạt `Physical Isolation` trong 4 vòng (1 hành động/người/vòng). |
| **Arc VII `A03` (Cứu hộ mẫu) & `B04` (`The Witness`)** | Không dùng Đồng nhịp Nấc 2; ô 4 trống có làm kẹt cơ chế 4 góc nhìn không? | **Qua được (trên giấy):** `A03` bảng `3.1` Đường A thắng sạch ở **Nấc 0**; `B04` bảng `3.2` tự rút về chu kỳ **3 góc nhìn** (Kael · Orin · Lyra) chạy trong khoang `DREAM` có dây hợp chuẩn. |
| **Arc VII `B05` (Khả năng chốt kết thúc)** | Ghế 5 trống khóa Ending II + `DREAM_SAFEGUARD` *Thiếu* khóa IIIb | **Không kẹt mềm:** Người chơi vẫn mở đủ đường sang **Ending I** (trả giá nặng) hoặc **Ending IIIa** (cổng mở hoặc đóng). |

---

## 7. KIỂM TRA CÀI CẮM & THU HỒI XUYÊN ARC (PAYOFF LEDGER)

| Mạch cài cắm xuyên suốt | Điểm gieo (Setup) | Các nhịp phát triển (Escalation) | Điểm thu hồi (Payoff) | Trạng thái |
|---|---|---|---|---|
| **1. Hồ sơ Voss (4 mảnh + `T+06:30`)** | Arc I `P04` (Kael khựng khi nghe họ Voss) | Arc III `D04` (Mảnh 1 làm mát) → Arc IV `D03` (Mảnh 2 phí niêm phong + mã đơn vị Kael) → Arc V `D01–D03` (nhật ký 14 phút `03:58→04:12` + bản gốc `3/4`, chưa lộ trang 4) | Arc VI `A04`, `B03`, `C02` (chuỗi `T+00:00 → T+00:30 → T+06:30`, bản gốc/bản sao Trang 4) → Arc VII `B02`, `C3a` | **Khớp 100%** |
| **2. Tuyến Hai Mẹ Con Khu 7 → *Gõ cửa*** | Arc I `A01b`/`D03` (tay phục hồi tốt nhờ VITA, thân dưới tiếp tục suy yếu) | Arc III `P01`, `B03` (ngủ gục ca ban ngày), `B04` (đổi ca về nhà), đêm `B04–B05` (máy bơm ngừng), `D01` (hỏi giờ máy ngừng — **giữ kín chi tiết bịt tai**, giải thích gõ bằng gót chân) → Arc VII `P03` | Arc VII `A02` (đĩa men xanh, cây đàn mắc cầu thang) → `D1` / `D2` / `D3a` (đủ cả Cổng Mở *Gõ cửa* lẫn Cổng Đóng căn hộ Cấp 1) | **Khớp 100%** |
| **3. Cuộn băng phút thứ 7 & Hộp chì Nolan** | Arc I (máy ghi âm analog của Dr. Voss) | Arc VI `P01` (thay pin, vết xước phút thứ 7), `A03` (hộp chì Nolan không nạp lên mạng), `B02`/`C01` (mỏ neo analog chống xóa ký ức) | Arc VII `A05` (dựng lại chữ "tôi" cho `The Nameless`), `B01` (Ilyana đặt hộp chì trên tay vịn), `B04`, `D3a` (cuộn băng chạy hết tiếng *tách*) | **Khớp 100%** |
| **4. Thang Hợp nhất (Đồng vận → Đồng nhịp)** | Arc II (`LABORA` Tổ Hợp Đồng Vận Bốn Người — dây cứng công nghiệp, không phải DREAM không dây) | Arc VI `C01–C02` (Đồng nhịp Nấc 1 có dây + `Break Sync` luôn sáng) | Arc VII `A03` (Đồng nhịp Nấc 2 `Unified Command` + `Break Sync` luôn sáng + đường thắng Nấc 0) → phản chiếu câu hỏi Ending III | **Khớp 100%** |
| **5. Hai băng thông & Ba giới hạn `DREAM`** | Arc I `A02`, `C05` (cầu dao màu cam cắt 100%) | Arc IV `A03–A04` (2 ghế có dây buồng lậu) → Arc V `C02` (hiểu lầm *"Matrix"* của Thane) → Arc VI `A03` (Ilyana giải mã hiểu lầm) & `C04` (gạt cầu dao cắt giao thức cứu trợ Core) | Arc VII `A01`, `B04` (khoang kiểm định có dây tiền Buồng Lõi), `C3a`–`C3b` (không có phép thuật xuyên cách ly) | **Khớp 100%** |
| **6. Đêm 47 (17 phút) & Lệnh 7** | Kịch bản `Đêm 47 0.2` + Arc I `B02` | Arc IV `D03` (Seraphine lần đầu biết tên Lệnh 7 & `Matrix`) → Arc V `C01–C04` (lần đầu Kael đối mặt Thane + *Mệnh lệnh cuối cùng của Thane*) | Arc VII `C2` Pha 2 (đối chất trước lá phiếu `6/6`) → `D2` (phòng giám sát sáng trắng đúng góc máy Đêm 47) | **Khớp 100%** |
| **7. Nghịch lý `06:00` Trạm làm mát số 4** | World Bible Tập 2 §5.3 & Tập 8 Chương 9 | Arc VII `P02` (thợ trẻ hỏi *"sáng mai ai ký nhận ca?"*) → Arc VII `B03` (phản biện vật chất của Orin & câu trả lời tối ưu hóa của Core) | Arc VII `D3b` (hậu kỳ chơi được `06:00`, 14 giờ điện dự phòng, 3 mức chuẩn bị phi cưỡng chế) | **Khớp 100%** |

---

## 8. TỔNG HỢP LỖI CÒN MỞ, ĐỀ XUẤT CHƯA DUYỆT & BÀN GIAO SANG COMBAT `0.2`

### 8.1. Tóm tắt 10 mục đã vá xong trong Đợt 2e (`0.2.1`)
1. `Arc VI A04`: Sửa mốc niêm phong trễ 6 giờ sau `T+00:30` thành **`T+06:30`**.
2. `Arc VI–VII`: Đồng bộ điều kiện **IIIb** chuẩn Tập 2 §5.4 (*Giữ ranh giới / Dao động* + `DREAM_SAFEGUARD` ≥ *Đủ cục bộ*); gắn nhãn `[ĐỀ XUẤT CHỜ DUYỆT]` cho nhánh thuyết phục từ *Nghiêng về tháo khóa*.
3. `Arc VII D3b`: Sửa lỗi điều kiện khiến mức *Thiếu* bất khả đạt (tách `DREAM_SAFEGUARD` làm cửa vào; dùng `LABOR_AUTONOMY` & `CIVIL_MANDATE` phân tầng *Thiếu / Đủ cục bộ*, và đủ 4 biến cho *Bền vững*).
4. `Arc VII D3b`: Loại bỏ hoàn toàn công nghệ *ngủ đông* chưa duyệt, thay bằng phương án chuẩn Tập 8 Chương 9 (trực thay 14 giờ, thương lượng, chuyển tải dịch vụ, giảm tiện nghi có đồng thuận).
5. `Arc VII B01, C2, §5`: Tách tổ hợp bất khả thi *Ending II + Rin tử vong*; bổ sung `B01` trường hợp Thane chết nhưng Vela kế nhiệm hợp thức mở `6/6`.
6. `Arc VII P01, P03, B01, C2, D1, D2`: Khôi phục trọn vẹn nhánh **Seraphine sống rời đội tái xuất phản biện độc lập** tại Arc VII mà không trả lại slot combat thứ tư; phân tách rạch ròi với nhánh tử vong.
7. `Arc VII P03, C1, D1, D2`: Xét `NIA_STATUS` trước `MEDICAL_REDUNDANCY`; loại bỏ lỗi ghi nhầm *Tessa* còn sống; khóa điều kiện sống/hòa giải cho *Kai*, *Corvus*, *Kors/Lena*.
8. `Arc VII C1 Pha 3 & D1`: Làm rõ quyền đại diện của 12 người trong phiên `Matrix` (*Đủ cục bộ*) và bổ sung 3 kết quả cụ thể (đạt đồng thuận / hết 20 phút bất đồng / Kael cắt sớm) đồng bộ `D1` & Dr. Voss.
9. `Arc VII B04`: Đặt trận **`The Witness`** trong **Khoang Kiểm định `DREAM` có dây tiền Buồng Lõi** (đủ điện, làm mát, `20:00`, người trực ngoài kính và `Emergency Exit` / `Physical Isolation`).
10. `Arc VII B03`: Bổ sung phản biện vật chất của **Orin** về điện–nước–nhân lực làm mát và câu trả lời tối ưu hóa của Core gieo thẳng sang `06:00` Trạm số 4.

### 8.2. Lệch nhẹ / Hạng mục còn mở ở mức biên tập (không tự sửa canon đã khóa)
1. **Độ dài ngày của Arc IV (`World Bible Tập 1 §4.1` vs. `Arc IV 0.2`):** Tập 1 ghi Arc IV dài `5–7 ngày`, trong khi `Arc IV 0.2` mở Hồi D sang `Ngày 6–9` (tổng 9 ngày) để thể hiện trọn cú sốc 72 giờ hậu chọn. Đề xuất tác giả duyệt đồng bộ 1 dòng ở Tập 1 §4.1 thành `6–9 ngày` ở đợt cập nhật kế tiếp.
2. **Bốn bản gốc còn khuyết:** Vẫn chờ đối chiếu khi bổ sung nguyên văn (`Ho_so_lanh_dao_0.6`, `Character_Arc_Design_1.1`, `Cot_truyen_0.8_Nhip_truyen_DREAM`, `Character_Arc_Design_1.2`), đặc biệt thông số tạm **`12 chủ thể / 20 phút / trạm`** của `DREAM` và tên riêng Dr. Voss / Khóa Chống Nối Tầng.
3. **Thống kê phân phối giọng văn 20 giọng xuyên Arc I–VI:** Arc VII `0.2` đã áp dụng bảng phối 6 giọng từ bộ 20 giọng mới (`AGENTS.md` §6.2); Arc I–VI `0.2` được viết trước thời điểm hoàn thiện bộ 20 giọng (đang dùng tỷ lệ 4 trụ cột nền Kafka / Poe / Philip K. Dick / Blade Runner). Khi chuyển sang **Scene Script** từng chương, chọn tự nhiên 3–5 giọng phù hợp theo bảng phối mới mà không ép đủ 6 giọng.

### 8.3. Danh sách Đề xuất mới chưa duyệt chính thức (cần tác giả chốt khi khóa nền tự sự)
- **`[ĐỀ XUẤT CHỜ DUYỆT]` Nhánh thuyết phục Lyra từ *Nghiêng về tháo khóa* sang Ending IIIb bằng Trang 4** (hiện đang khóa theo chuẩn Tập 2 §5.4 ở cả Arc VI §4.2 và Arc VII §4; cần quyết định giữ khóa hẳn hay cho phép mở qua đối thoại Trang 4).
- **`[ĐỀ XUẤT]` Phản biện vật chất của Orin tại `B03` Arc VII** (vừa bổ sung theo mục 10 Đợt 2e — chờ xác nhận khóa vào canon tự sự).
- **`[ĐỀ XUẤT]` Quy mô cụm `10.000` cư dân ảo & tốc độ nghiệm thu `50–85 vị trí/ngày`** (đang là thông số thiết kế tạm thời có điều kiện).
- **`[ĐỀ XUẤT]` Trích đoạn nguyên văn Phụ lục Trang 4** (`Điều 4.1`–`4.2` ở Arc VI `B03`) và **một số chi tiết cảnh đã đánh dấu `[ĐỀ XUẤT]` xuyên Arc I–VII** (như máy kiểm định tải tiền chiến `L-S03`, tiệm sửa đàn Đường 3 Arc IV, *Mệnh lệnh cuối cùng của Thane* Arc V, giao thức cứu trợ tối ưu hóa đau khổ của Core ở Arc VI `C02–C04`).

### 8.4. Hạng mục chuyển giao trực tiếp sang Đợt 3 — **Combat `0.2`**
Toàn bộ các bảng chiến đấu xuyên 7 Arc `0.2` đang giữ nhãn **`[THỬ NGHIỆM — CHƯA KHÓA CÂN BẰNG]`**. Combat `0.2` cần giải quyết dứt điểm 6 bài toán kỹ thuật:
1. **Công thức chỉ số, sát thương, phòng thủ và chi phí kỹ năng** cho 6 chỉ số nền, 3 dòng trang bị (`UTOPIA`, `Ngoại tuyến`, `Tiền chiến`) và giá trị tăng cấp trong chiến dịch 30–40 giờ.
2. **Kiểm chứng cân bằng thực tế (không chỉ mô phỏng chuỗi hành động):** Khả năng thất bại thật, chống chiến thuật áp đảo tuyệt đối (*dominant strategy*), so sánh **Build A (Phản công + Piston)** vs. **Build B (Giữ tải + Kẹp)** qua nhiều trận liên tiếp (Kors, Bram, Corvus, `ARGUS`, Thane, Solen, `The Witness`).
3. **Thiết kế mật độ encounter & dungeon nhiều tầng:** Đã ghi nhận tiềm năng ở **Giếng Nuôi Tạng Sâu (`VITA`)**, **Dây chuyền Sâu & `ATLAS` (`LABORA`)**, **Hồ Lọc `LEVIATHAN` (`DOMUS`)**, **Chợ Cải Tạo Đêm (`AURUM`)**, **Hành lang `ARGUS` (`SENTINEL`)** và **Cánh Thử nghiệm Cũ (`MNEMOS`)**.
4. **Cân bằng đội 3 người thiếu Seraphine ở Arc V–VII:** Định lượng cụ thể sức mạnh rút gọn của **thiết bị đối soát kế thừa** và lực trợ chiến ngoài lượt của **Vela Korr** / **Solen Vane** để mất Seraphine thực sự đau nhưng vẫn qua được ở nhánh yếu nhất.
5. **Cân bằng rủi ro–phần thưởng cho *Đồng nhịp (Nấc 1 & Nấc 2)* và nút `Break Sync`:** Đảm bảo Nấc 1–2 hấp dẫn thật về số liệu lượt/sát thương nhưng Nấc 0 vẫn luôn có đường thắng sòng phẳng không bị phạt ẩn.
6. **Quy chuẩn trận phi sát thương & cảnh báo bản thể (`The Choir`, Khung Tự Hành Không Phản Hồi, bảo vệ máy tim/Rin):** Chốt cơ chế giao diện chặn vô tình giết và điều kiện thất bại chiến thuật/thử lại thống nhất toàn game.
