# DELUTOPIA · Arc I — VITA · Người ngoài cửa và người nhặt hạt gạo

**Phiên bản:** Scene Outline 0.2 (Bản viết lại độc lập, hoàn chỉnh) · **Trạng thái:** `[ĐỀ XUẤT 0.2]`  
**Bản đối chiếu lịch sử:** Giữ nguyên [UTOPIA_Arc_I_VITA_Scene_Outline_0.1.md](./UTOPIA_Arc_I_VITA_Scene_Outline_0.1.md) để so sánh; mọi cảnh, lựa chọn, biến và điều kiện dưới đây được viết đầy đủ để đọc và triển khai độc lập.  
**Thể loại:** Dark Science Fiction · Turn-Based JRPG · HD-2D / 2.5D  
**Phạm vi:** Mở đầu + Arc I (`VITA`), từ khoang ngủ Cấp 1 tới trạm thanh toán nối sang `LABORA` (cách Arc II **3–4 tuần**).  
**Độ dài mục tiêu:** Khoảng 4–6 giờ chơi chính, chưa tính khám phá tự do và 4 nhiệm vụ phụ *(thời lượng và thông số chiến đấu là mức thử nghiệm chưa khóa cân bằng)*.

---

## 0. HƯỚNG DẪN SỬ DỤNG, CANON VÀ ĐỊNH HƯỚNG BẢN 0.2

### 0.1. Nguồn đối chiếu & Ranh giới canon bất biến
- **Thứ tự nguồn:** Character 1.1 → Story 0.8 → Character 1.2 → Scene Outline theo [AGENTS.md](../AGENTS.md). Bốn bản gốc còn thiếu liệt kê tại [PROJECT_PROGRESS.md](../PROJECT_PROGRESS.md); bản này đối chiếu trực tiếp [Canon tóm tắt](../04_Tong_hop/UTOPIA_Canon_Tom_tat.md), [World Bible 0.4.1](../04_Tong_hop/World_Bible/00_INDEX_UTOPIA_World_Bible.md), [Kịch bản Đêm 47 0.2](./UTOPIA_Dem_47_Kich_ban_0.2.md) và [Gói nhân vật 1.2](./Character_Arc_1.2_De_xuat/00_TONG_HOP_Character_Arc_1.2_De_xuat.md).
- **Ranh giới nhân vật:** **Kael Ryn** tự tay ký xác thực đình chỉ `47/47` người trong Đêm 47 dù đã đọc cảnh báo cấp cứu; Thane chỉ huy chiến dịch, không ký thay cho Kael. **Mira Ahn** (19 tuổi) tử vong sau chấn thương và **độ trễ chuyển viện 17 phút do cổng phong tỏa cũ chặn phải định tuyến vòng** (so với quãng đường xe chạy thẳng chỉ vài phút); **Rin Ahn** là em trai sống sót, giữ tấm bảng 47 hồ sơ, thuộc phe Cấp Tiến. Bệnh nhân ở Arc I là **Nia Senn** (12 tuổi, sống tại Khu 7, chưa cấy `Seed`, không có quan hệ huyết thống với gia đình Ahn), cần ghép tim nhân tạo kèm van bảo trì định kỳ.
- **Tên và vai trò đã khóa (`29-12-2026`):** **Dr. Selene Vey** (thế hệ kế nhiệm, CEO VITA — đối thủ tư tưởng), **Ysen Hale** (chỉ huy đội bảo vệ VITA — công cụ phi sát thương trong khuôn viên), **Aris Thorne** (bác sĩ phụ trách ca ghép của Nia), **Elin Senn** (người giám hộ của Nia), **Dr. Ivo Park** (bác sĩ đánh giá bảo trì độc lập).
- **Thẩm quyền & Công nghệ:** Hội đồng bệnh nhân có quyền giám sát, yêu cầu kiểm toán và cử người chứng kiến, **không có quyền bãi nhiệm Selene** và không bỏ phiếu thay cho ca mổ của Nia. Người bị đình chỉ `Seed` hoàn toàn mất dịch vụ và gói làm dịu cảm xúc, vẫn giữ nguyên cơ thể, trí nhớ và ý chí. `DREAM` chạy trên trạm nối dây có điện, làm mát và giám sát (tạm dùng tối đa **12 chủ thể / 20 phút / trạm**, chờ đối chiếu `Story 0.8`), cầu dao tay đã gạt chặn 100% tín hiệu từ xa và không thể hồi sinh người đã mất. Hồ sơ Voss chỉ gợi mầm họ Voss ở `P04`; Arc I tuyệt đối chưa lộ `Matrix`, chưa để `UTOPIA Core` lên tiếng.
- **Kỷ luật về cơ chế chưa khóa:** Mọi mở rộng chiến đấu, phá bộ phận, hướng build hay tương tác môi trường từ [World Bible Tập 6–7](../04_Tong_hop/World_Bible/06_Chien_dau_Hiem_nguy_va_Di_san_Chien_tranh.md) đều gắn nhãn **`[THỬ NGHIỆM — CHƯA KHÓA CÂN BẰNG]`**; không tự ý chốt công thức sát thương hay thông số GDD tại đây.

### 0.2. Mệnh đề cảm xúc & Nguyên tắc trình diễn (`delutopia-prose-style` + `jrpg-canon-guard`)
> *“Nếu một nền văn minh thực sự cứu được đứa trẻ này và trả lại đôi bàn tay cho người mẹ kia, liệu nó có quyền tước khả năng từ chối của họ không?”*

- **Tỷ lệ văn phong của Arc I:** **Kafka (45%)** qua thông báo bị động lịch sự và biên lai thuê bao đứng cạnh bàn tay người chịu hậu quả; **Blade Runner (35%)** qua chiều dọc giữa tầng bệnh viện sạch sẽ và giếng kỹ thuật bên dưới cùng khoảng lặng analog; **Poe tiết chế (20%)** qua nhịp máy tim và mạch đập tầng nuôi tạng lặp lại có kiểm soát.
- **Chính sách ở dưới, con người ở trước:** Bản quyền firmware, hợp đồng thuê bao và biến trạng thái nằm trong giao diện/nhật ký; cảnh chơi bám sát vật dụng cụ thể (cửa khoang đỏ, hóa đơn trên tay Elin, van tim một khía/hai khía, đĩa men xanh bên rá gạo, con cá gấp từ dây đeo tay bệnh viện trên khiên Ysen).
- **Cân bằng bốn trụ trải nghiệm:** Giữ trọn cả **sự ấm áp đời thường** (để người chơi hiểu vì sao dân chúng muốn ở lại UTOPIA), **nỗi rợn Biopunk** dưới tầng nuôi tạng (thấy việc cứu người trước khi thấy kiến trúc sống đáng sợ), **chiến đấu chủ động** và **xung đột đạo đức không có bẫy ép buộc**.

---

## 1. CẤU TRÚC CHƯƠNG: NĂM HỒI VÀ 25 CẢNH

| Hồi | Mục tiêu trải nghiệm | Cảnh | Lịch (5 ngày) | Nhịp cảm xúc |
|---|---|---|---|---|
| **P · Người ngoài cửa** | Cảm nhận sinh tồn thuê bao, văn hóa ngoại tuyến, gặp Orin và Lyra | `P01–P04` | Ngày 1 | Bí ẩn, lạnh, cá nhân |
| **A · Người bệnh có tên** | Gặp Nia, hai mẹ con Khu 7, dấu hiệu `DREAM`, ba lập trường bệnh nhân và Selene | `A01`, `A01b`, `A02–A05` | Ngày 2 | Ấm áp xen bất an |
| **B · Không có bản sửa miễn phí** | Đối chiếu số liệu mất theo dõi, đối mặt Rin, ba tuyến chuẩn bị (chạm rìa Biopunk) và vụ rò của Edda | `B01–B06` | Ngày 3–4 | Điều tra, áp lực tăng dần |
| **C · Giếng nuôi tạng và phòng ghép** | Xuống kiến trúc sống dưới sàn kính, xử lý ray cáng kẹt, đấu Ysen Hale và tự gạt cầu dao `C05` | `C01–C05` | Đêm ngày 4 | Ngột ngạt, dữ dội, chủ động |
| **D · Sau tiếng nhịp** | Tách `D01` (chính sách) khỏi `D02` (ca mổ Nia), trở lại gặp người sống tiếp và nối phiếu lương sang `LABORA` | `D01–D04` | Sáng ngày 5 | Giải tỏa không trọn vẹn |

- **Đội hình:** **Kael Ryn** (điều khiển chính) và **Lyra Voss** (gia nhập từ `P04`, chỉ đối chiếu dữ liệu trong phạm vi được cấp quyền). **Orin Kade** là khách ở `P03`, hỗ trợ vận chuyển ở `B03` và trợ giúp môi trường từ cửa phụ ở `C04` (không đứng trong đội hình chiến đấu Arc I). **Seraphine Dune** chỉ xuất hiện qua kênh liên lạc từ xa ở `D04`.
- **Nhịp đồng hồ:** Nhật ký, hội thoại và khám phá đời thường không làm trôi giờ cấp cứu của Nia.

---

## 2. SCENE OUTLINE CHI TIẾT (ĐỘC LẬP HOÀN CHỈNH)

## HỒI P — NGƯỜI NGOÀI CỬA

### P01 — “Hạn mức không đủ” · Khoang ngủ tầng Cấp 1
- **Mục đích:** Đặt người chơi vào tình trạng bị tước quyền tồn tại bằng một thao tác đời thường, không cần lời dẫn thế giới.
- **Gameplay:** Đi bộ, tương tác, làm quen cách kiểm tra `Seed` và nhật ký hợp đồng. Không chiến đấu.
- **Diễn biến:** Kael về tới khoang ngủ sau một ngày dài và chạm cổ tay vào bảng cảm biến như phản xạ vô thức của mọi cư dân Cấp 1. Đèn báo đỏ nhấp ba nhịp, màn hình hiện dòng chữ gọn gàng, lịch sự: *“Tạm hoãn gia hạn cư trú do vượt ngưỡng liên kết.”* Chốt thép sập xuống. Phía bên kia hành lang hẹp, một người hàng xóm trả gói cao hơn chạm tay vào cửa; cửa trượt êm vào tường, mùi nước nóng mười hai phút buổi tối thoát ra đúng một giây rồi khép lại. Kael có thể **đòi xem bản phân tách khoản nợ** hoặc **quay lưng bỏ đi**. Dù chọn cách nào cửa cũng không mở, nhưng nhật ký ghi lại thái độ ban đầu của anh với những bản hợp đồng.
- **Khoảnh khắc nhân vật & Văn hóa hậu sinh học:** Anh cúi nhìn đôi giày lạnh chưa kịp cởi. Dưới da cổ tay, cạnh vết sẹo cấy từ tuổi mười bốn, đốm sáng `Seed` nhấp đỏ. Kael hiểu rành rọt màu đỏ ấy, vì anh từng ký để nó bật lên trên cổ tay người khác. Anh không nói gì. *(Lưu ý trạng thái: cổ tay Kael chỉ báo đỏ cục bộ vì nợ tiền khoang ngủ — anh vẫn còn mã và vẫn qua cổng dịch vụ được, khác với trạng thái đình chỉ toàn bộ của người đưa tin ở `P02`.)*
- **Nút nối:** Khi anh chưa biết đêm nay ngủ đâu, máy nhận thư cũ cuối hành lang nhả ra một tờ phiếu giấy không đòi xác thực tài khoản: *“Mang bệnh án này tới một người vẫn còn được chữa.”* Mặt sau vẽ bằng bút chì sơ đồ một cửa hậu cần mà chính Kael từng lén mở hồi còn làm thanh tra `SENTINEL` — người gửi là cư dân Cấp 1 từng qua lối ấy, biết anh đã rời tuyến thực địa và từ chối trợ cấp tái định cư, nhưng vẫn chọn nhờ anh. Chỉ để người chơi thấy nét bút chì.

### P02 — “Một người không có mã” · Hành lang hậu cần
- **Mục đích:** Giới thiệu Người Không Tồn Tại như một con người cụ thể (vẫn còn nguyên cơ thể, trí nhớ, ý chí và cơn run giận vì mất gói làm dịu), không phải một phe trừu tượng.
- **Gameplay:** Mini-puzzle ngắt bộ quét bằng công tắc cơ học trong thời gian giới hạn (không hack cả mạng UTOPIA) + **Encounter 1** (2 lượt hướng dẫn chiến đấu phòng hộ).
- **Diễn biến:** Lần theo nét bút chì, Kael gặp người đưa tin bị đình chỉ hoàn toàn đang kẹt trước cánh cổng dịch vụ. Họ thở gấp, mồ hôi ướt thái dương (dấu hiệu mất gói làm dịu bề mặt sau khi bị cắt dịch vụ), tay ôm chặt túi hồ sơ chuyển viện của Nia trong khi loa cổng cứ lặp lại giọng êm ái rằng *“không ghi nhận cá nhân hợp lệ trước cảm biến”*. Họ đã quen chuyện bị coi là khoảng trống nên không buồn cãi, chỉ nhờ Kael giữ hộ miếng băng gạc trên tay rồi đọc thuộc lòng mã tiếp nhận. Phía sau, đội thu hồi dịch vụ phi sát thương đang áp sát — chúng chỉ cần thu hồi chiếc túi.
- **Hai lượt hướng dẫn `[THỬ NGHIỆM — CHƯA KHÓA CÂN BẰNG]`:**
  - Lượt 1: Kael dùng **Can thiệp → Che chắn** (đánh đổi lượt tấn công của mình để kéo người đưa tin ra khỏi vùng quét, hoặc thử thế đỡ phản xung bằng dùi cui xung chấn `UTOPIA` để đẩy lùi nhân viên thu hồi).
  - Lượt 2: Chọn **giữ chiếc túi hồ sơ** hay **giữ cánh cửa hậu cần** cho người đưa tin thoát. Nếu trước đó người chơi đã tự mở chốt cơ học trên khung cửa, cứu được cả hai.
- **Đường không khóa cốt truyện:** Nếu mất túi, người đưa tin vẫn giữ cuống biên nhận giấy. Nếu hụt cửa, nhân viên hậu cần đẩy họ sang lối phụ khiến Kael mất lời khai trực tiếp — nhưng trong mọi trường hợp vẫn còn mã tiếp nhận để người giám hộ xin lại hồ sơ ở `P04`.

### P03 — “Đường vận chuyển ngoài hợp đồng” · Lối công nghiệp · *(Đời thường #1)*
- **Mục đích:** Cho **Orin Kade** xuất hiện qua năng lực tay nghề và văn hóa đồ ngoại tuyến (World Bible Tập 8, chương 7), thay vì diễn văn phản kháng.
- **Gameplay:** Chọn tuyến đường vận chuyển phân nhánh qua cổng kỹ thuật (có thể tránh hoặc đụng độ nhẹ trên tuyến nguy hiểm trước nhịp sửa khóa) + tương tác cơ học đời thường.
- **Diễn biến:** Muốn tới bệnh viện VITA mà không qua cổng quét chính phải đi nhờ xe hàng ngoài hợp đồng do Orin lái. Anh liếc chiếc áo khoác cũ của Kael, không hỏi tên, chỉ bảo tiền công là một đôi tay. Một bà cụ cuối hành lang bị kẹt ổ khóa điện tử cũ đã mấy hôm vì gói bảo trì hết hạn; Kael phải ở lại phụ cho tới khi bà tự mở được cửa từ cả hai phía.
- **Cảnh đời thường — Bị nhốt trong nhà bà cụ:** Orin bảo Kael bước vào trong căn hộ rồi kéo cửa lại thử. Tay nắm xoay trơn tuột không ăn khớp. Cựu thanh tra `SENTINEL` đứng kẹt trong căn phòng nhỏ, còn bà cụ đứng ngoài hành lang hỏi vọng qua khe cửa: *“Nếu cậu là tôi, cậu gọi ai?”* Kael không trả lời được, đành chờ bà luồn chiếc thìa dẹt qua khe dưới cửa để đẩy lẫy. Khi Orin ngồi xổm siết tạm cái chốt thép bằng tay trái tự chế `Offline Rig` (tiếng *cách* kim loại khô không có chip nối mạng), anh hẹn khi nào kiếm được chốt đúng cỡ sẽ quay lại thay — lời hẹn mà anh sẽ giữ gần một tháng sau ở Arc II (`P02`). *(Mọi đụng độ trên đường vận chuyển phải khép lại trước nhịp đời thường này.)*
- **Nút nối:** Lúc chia tay trước rìa khu y tế, Orin khắc mã gọi xưởng lên cán chiếc thìa dẹt rồi đưa cho Kael. **Nếu Kael giữ liên lạc:** Orin sẽ cùng đi chuyến hàng ở `B03` và có thể hỗ trợ từ cửa phụ ở `C04`. **Nếu Kael từ chối:** Orin lái xe đi thẳng, kỹ thuật viên VITA vẫn nhận kiện tại bệnh viện và Orin vẫn xuất hiện ở quầy thanh toán `D04` khi tới nhận thùng rỗng.

### P04 — “Người có quyền sửa ký ức” · Cổng bệnh viện VITA
- **Mục đích:** **Lyra Voss** gia nhập nhóm, thiết lập sự phụ thuộc thực dụng lẫn bí mật hai phía ngay từ đầu.
- **Gameplay:** Tutorial kỹ năng **Đối chiếu** của Lyra (mở cổng dữ liệu lâm sàng trong đúng phạm vi được ủy quyền hợp pháp để phát hiện dòng lệch, không hack tràn lan và không đọc được suy nghĩ).
- **Diễn biến:** **Elin Senn** đợi trước cổng sảnh từ lâu, tay nắm chặt tờ biên nhận gấp nếp. Nghe Kael đọc mã tiếp nhận từ `P02`, chị dò từng con số trên giấy rồi mới thở ra, đồng ý ký ủy quyền cho kỹ thuật viên đi cùng mở đúng phần hồ sơ chuyển viện của Nia, không hơn một dòng. Xong thủ tục, cô gái trẻ ngẩng lên tự giới thiệu rõ ràng cả họ lẫn tên: *“Lyra Voss.”*
- **Mầm Hồ sơ Voss (Khóa canon `29-12-2026`):** Ngón tay Kael dừng lại trên mép sổ đúng nửa giây. Trên màn hình nhật ký của người chơi thoáng hiện một dòng chữ mờ — *“Mình đã thấy họ này ở đâu?”* — rồi anh gập sổ lại ngay. **Lyra kịp thấy bàn tay anh khựng lại, nhưng không thấy dòng nhật ký.** Người chơi biết anh vừa giấu một chuyện cũ (có thể đang tự né tránh) và từ đây mang bí mật ấy cùng anh. Không hiển thị bất kỳ nội dung hồ sơ cũ, tên người thụ lý hay chi tiết 14 phút nào ở Arc I.
- **Bí mật phía Lyra & Hơi thở thành phố:** Trong lúc đối chiếu hợp pháp, Lyra bắt gặp một mã tham chiếu `MNEMOS` mang dấu chuyển tiếp cũ của `SENTINEL` và lặng lẽ chép riêng vào sổ tay mà chưa thể xác minh điều gì về cha. Đúng lúc ấy, một y tá nhờ hai người tránh lối cho xe đẩy: bệnh nhân ngồi trên xe đang ôm một **chậu húng quế** vừa được bác sĩ cho phép mang về nhà. Gần dãy ghế chờ bên cửa phụ, một **người phụ nữ từ Bên Ngoài** ngồi ôm túi vải buộc sẵn cùng đứa con vừa khỏi sốt (ngày mai hết hạn giường từ thiện của Selene) rụt rè xin Lyra tờ giấy hướng dẫn uống thuốc, rồi xin thêm vài tờ nữa cho cả làng — gieo sớm hiện thực Bên Ngoài từ World Bible Tập 3.

---

## HỒI A — NGƯỜI BỆNH CÓ TÊN

### A01 — “Em chỉ muốn đi học” · Phòng bệnh Nia · *(Đời thường #2)*
- **Mục đích:** Đặt một con người thật với ước muốn rất nhỏ ở trung tâm toàn chương; cho thấy hệ quả trực tiếp của quy tắc tuổi cấy `Seed` 14 và học thuyết quyền sở hữu van tim của `VITA`.
- **Gameplay:** Tương tác bản vẽ, giữ mép giấy cùng Nia, mở nhiệm vụ phụ `V-S04`. Không chiến đấu.
- **Cảnh đời thường:** Phòng bệnh tràn nắng sáng; mã thuê bao in mờ trên kính cửa sổ cắt ngang vệt nắng chiếu xuống chăn. **Nia Senn** (12 tuổi, chưa cấy `Seed`) không hỏi hai vị khách là ai — em đang vẽ dở bản đồ đường từ cổng trường vào lớp và nhờ Kael giữ hộ góc giấy. Theo phản xạ của người từng vạch kế hoạch vây ráp, Kael chỉ ngay lối thẳng ngắn nhất. Nia cầm cục tẩy xóa đi, vẽ lại một đường vòng qua sân sau.
  > **Nia** — Lối kia cô thấy.  
  > **Kael** — Em đi trễ à?  
  > **Nia** — Chưa. Em tính trước thôi.
  Em cẩn thận viết chữ **“Khu 7”** vào ô địa chỉ để bạn cùng lớp biết chỗ gửi bài tập. Người chơi có thể cất bức vẽ hoặc nhận gửi thư về lớp ở `V-S04` (dù bỏ qua `V-S04`, nhóm vẫn biết nhà em ở Khu 7 cho Arc III).
- **Diễn biến & Xung đột quyền sở hữu thân thể:** Nia hỏi sau khi ghép quả tim nhân tạo em có được đi học lại không. Không ai trong phòng trả lời ngay. **Elin Senn** đứng bên chân giường, tay hơi run khi giữ tờ bảng kê: vì Nia mới 12 tuổi chưa có `Seed`, toàn bộ quả tim nhân tạo và lịch bảo trì định kỳ của van tim đều đăng ký vào cổ tay Elin. Bác sĩ vừa giải thích van tim phải chạy đúng firmware tương thích suốt nhiều năm — khoản phí mà Elin gọi thẳng là *“khoản phí để cái van tiếp tục được nhận là van của con bé”*. Nia nghe sự im lặng của người lớn và hiểu nhiều hơn họ tưởng. Ngoài hành lang có dán áp phích gây quỹ bệnh nhi; Nia dặn rất rõ: đừng ai in tên em lên đó. *(Em chỉ nói cho chính mình; tuyệt đối không biến Nia thành biểu tượng chính trị hay coi lời em là sự đồng thuận y khoa thay người giám hộ.)*

### A01b — “Có người nhặt được hạt gạo” · Phòng tập phục hồi cạnh A01 · *(Đời thường #3 · `[MỚI 0.2]`)*
- **Mục đích:** Cho người chơi tận mắt thấy **thành tựu nhân bản thật sự của `VITA`** (khiến UTOPIA trở thành nơi đáng sống) và gieo tuyến dân sự xuyên Arc của **hai mẹ con Khu 7** nối thẳng tới Arc III và hậu kỳ [Gõ cửa](./DELUTOPIA_ELYSIUM_Go_cua_0.1.md).
- **Gameplay:** Cảnh quan sát và tương tác nhỏ (nhặt giúp chiếc thìa hoặc nhường ghế). Không chiến đấu, không gắn biến sinh tử với Nia.
- **Diễn biến:** Qua cửa kính mở của phòng phục hồi ngay sát khu bệnh nhi, một phụ nữ trung niên ở Khu 7 vừa hoàn tất ca cấy ghép phục hồi hai bàn tay đang ngồi trên chiếc xe đẩy thấp bên bàn gỗ nhỏ. Trước mặt bà là rá gạo và một chiếc đĩa men xanh đặt bên phải. Bà tập kẹp chiếc thìa rồi thử chụm hai đầu ngón tay nhặt sạn trong gạo. Lực kẹp từ đôi tay mới còn chưa quen nên làm **bóp vụn một hạt gạo**; người mẹ khựng lại một nhịp rồi cả hai mẹ con cùng bật cười. Cô con gái trưởng thành kéo cái rá lại gần, chỉnh lại tấm chăn đắp trên đôi chân đã bắt đầu yếu của mẹ, rồi nhặt nốt phần sạn còn lại trước khi vội vã chạy kịp giờ ca làm.
- **Đồng bộ bệnh sử & Hàm ý tự sự:** Đôi bàn tay được VITA phục hồi thực sự là một thành tựu đáng giá — không ai phủ nhận giá trị thật của nó. Tuy nhiên, phần thoái hóa vận động thân dưới của người mẹ không nằm trong gói Cấp 1 (hoặc tiếp tục suy yếu theo thời gian), giải thích mạch lạc vì sao sang Arc III bà dần phải nằm một chỗ, chỉ còn gõ gót chân vào vách gọi con trong đêm máy bơm ngừng, và vì sao ở [Gõ cửa](./DELUTOPIA_ELYSIUM_Go_cua_0.1.md) bà vẫn chọn bước vào `ELYSIUM` để vừa giữ được đôi tay nhặt sạn vừa thoát khỏi chiếc giường bó chặt thân thể.

### A02 — “Một điều đã biến mất” · Khu trị liệu `DREAM`
- **Mục đích:** Cài triệu chứng nhỏ đầu tiên của `UTOPIA Core` đúng kiến trúc 2 băng thông và cho người chơi quan sát trực tiếp 3 giới hạn phần cứng của `DREAM` trước khi tự tay thao tác ở `C05`.
- **Gameplay:** Quan sát một phiên lâm sàng hợp chuẩn, phỏng vấn bệnh nhân sau phiên và xem nhật ký điều trị trong phạm vi được phép.
- **Diễn biến:** Từng ngồi phía bên kia những chiếc ghế này ở `MNEMOS`, Lyra biết chính xác cần hỏi gì. Một bệnh nhân vừa rời ghế nối dây, gương mặt nhẹ nhõm, vui vẻ nói mình không còn sợ ca mổ ngày mai nữa. Lyra hỏi nhẹ rằng trước phiên trị liệu, nỗi sợ ấy cảm giác ra sao. Người bệnh ngẫm nghĩ một lúc, mỉm cười, rồi nghĩ thêm lần nữa — họ không tài nào gọi tên lại được cảm giác sợ từng là gì. Lyra xin xem giấy đồng thuận và nhật ký phiên trong đúng phạm vi ca bệnh này.
- **Kiểm chứng phần cứng (Quan sát trước, thực hành ở `C05`):** Đồng hồ tường của trạm có dây đếm ngược từ **20:00** (bảng thông số ghi trần tối đa **12 chủ thể** có giám sát). Kỹ thuật viên kiểm tra đai nối, nguồn điện cục bộ, dàn làm mát và hộp cầu dao cam niêm khóa. Cuối phiên, họ ngắt cáp thử ngay trước mắt Lyra: một lệnh kiểm tra gửi từ bàn trực ngoài hành lang lập tức dừng hẳn ở đầu cáp ngoài.
- **Dư âm:** Ra hành lang, giai điệu chữa lành êm dịu phát từ loa trần đột ngột lệch đúng một phách nhịp tim. Kael nói thật lòng rằng với người sắp lên bàn mổ, đó là một thứ thuốc tốt. Lyra không cãi — cô chỉ vẽ một dấu hỏi vào sổ tay, ấn ngòi bút đậm hơn bình thường.

### A03 — “Thorne không muốn thắng tranh luận” · Phòng trực bác sĩ
- **Mục đích:** Khắc họa **Aris Thorne** như người bác sĩ tỉnh táo đứng giữa hai rủi ro có thật (độc quyền thuê bao vs. biến chứng đồ bẻ khóa) và mở bảng điều tra 3 trụ cột.
- **Gameplay:** Mở bảng tương thích đời thiết bị, chọn thứ tự đọc hồ sơ và lắp thẻ mẫu từ `A01`.
- **Diễn biến:** Aris Thorne tiếp Kael và Lyra giữa hai ca trực, không có thời gian tranh luận triết lý. Ông thẳng thắn thừa nhận tồn tại phương pháp bảo trì van cho quả tim nhân tạo sắp ghép cho Nia mà không cần gói thuê bao VITA — đồng thời nói ngay phần họ không muốn nghe: với các đời van cũ hơn, dữ liệu tương thích còn thiếu và một ca thử trước đây đã thất bại. Nếu Kael trách ông quá thận trọng, Thorne chỉ đáp bình thản rằng mỗi lần bác sĩ tự tin quá mức, người trả giá nằm trên bàn mổ.
- **Mở sổ điều tra (Ba cái khay):** Ông đặt ba chiếc khay lên bàn: khay một chờ nhật ký kỹ thuật có nguồn gốc rõ ràng; khay hai trống trơn vì những bệnh nhân bỏ tái khám đã biến mất khỏi bảng; khay ba chờ biên bản thử theo từng đời van. Người chơi lắp thẻ thông số của Nia từ `A01` vào khay và thấy lịch kiểm tra độc lập còn bỏ trống. **Cam kết lâm sàng:** Dù cuộc điều tra đi tới đâu, Thorne vẫn giữ lịch mổ cho Nia và chỉ sẵn cho Elin tuyến bảo trì dự phòng của VITA.

### A04 — “Người cứu mạng và người gửi hóa đơn” · Khu tiếp nhận
- **Mục đích:** Phá vỡ tư duy nhị nguyên “tập đoàn xấu / bệnh nhân tốt”, chứng minh người bảo vệ VITA có lý do sống còn thật sự.
- **Gameplay:** Trò chuyện riêng với ba đại diện bệnh nhân thuộc ba lập trường đối nghịch.
- **Diễn biến:** Bước ra khu tiếp nhận, người chơi gặp ngay ba con người không ai chịu đứng chung một khẩu hiệu:
  1. **Người ủng hộ VITA:** Đã sống thêm hơn hai mươi năm nhờ cấy ghép tim–phổi chuẩn VITA (nhìn tuổi thọ 120 năm là thành tựu thật); nói thẳng rằng họ sẽ không đem mạng mình ra làm chuột bạch cho bất kỳ nhóm thử nghiệm tự phát nào.
  2. **Người muốn chuyển ngay:** Vừa bị cắt gói bảo trì vì trễ kỳ phí sau tai nạn của chồng, chỉ cần một nơi khác chịu kiểm tra cái van đang kêu lạch cạch trong ngực.
  3. **Người mang thiết bị đời cũ:** Nghe cả hai bên tranh cãi trong im lặng và sợ nhất một điều — dù VITA hay phe cải cách thắng, đời thiết bị quá hạn của họ vẫn là nhóm đầu tiên bị bỏ lại phía sau.
- **Tác dụng thiết kế:** Đặt nền cho `B05` và `D01` — không bao giờ gộp ba nhóm này thành một nút biểu quyết xóa quyền đồng thuận lâm sàng từng cá nhân.

### A05 — “Selene đưa ra người đã chết” · Phòng họp y đức
- **Mục đích:** Đưa đối thủ tư tưởng **Dr. Selene Vey** vào đối thoại trực diện trước khi người chơi có đủ vũ khí chứng cứ.
- **Gameplay:** Đối thoại đối chiếu hai bộ hồ sơ, buộc người chơi tách rạch ròi dữ kiện đã xác minh khỏi suy đoán.
- **Diễn biến:** Selene không gọi bảo vệ. Bà mời hai người ngồi, đặt lên mặt bàn kính một túi niêm phong chứa chiếc van tim cũ bên cạnh bệnh án của một bệnh nhân đã chết vì firmware bẻ khóa. Bà đọc vanh vách tên thật người đó. Người chơi thử áp hồ sơ tử vong lên ca của Nia và phát hiện mã đời van không khớp — lật mặt sau hai chiếc van mới thấy một vòng khía và hai vòng khía. Khi Kael đưa ra danh sách những bệnh nhân biến mất khỏi lịch tái khám (cách báo cáo gọi lịch sự là *“rơi khỏi chu kỳ theo dõi”*), Selene đọc hết rồi lật tới cột nguyên nhân tử vong. Cột ấy trống trơn, và lần đầu tiên người đứng đầu VITA không có sẵn câu trả lời.
  > **Selene** — Tôi biết người này chết vì đâu. Còn những người của anh?  
  > **Kael** — Bà ngừng đếm họ từ ngày nào?
- **Điểm kết:** Selene cấp quyền truy cập hồ sơ đã ẩn danh tại chỗ để kiểm chứng sai lệch mẫu thống kê. Thorne vẫn chuẩn bị ca mổ của Nia theo lịch riêng — cuộc kiểm toán tuyệt đối không được giữ mạng sống đứa bé làm con tin.

---

## HỒI B — KHÔNG CÓ BẢN SỬA MIỄN PHÍ

### B01 — “Một bảng thống kê có người biến mất” · Kho lưu dữ liệu y tế
- **Mục đích:** Biến điều tra thành thao tác kiểm chứng dữ liệu thật chứ không phải bấm nút hack lấy bí mật.
- **Gameplay:** Mini-puzzle đối chiếu ba bảng số liệu (theo dõi đủ kỳ / rơi khỏi bảo trì vì nợ / biến chứng có xác nhận) + tùy chọn xuất bản sao ngoại tuyến có chữ ký.
- **Diễn biến:** Lyra thức tới khuya bên ba cột số liệu. Không có con số nào bị làm giả — sự tàn nhẫn kiểu Kafka nằm ở quy tắc phân loại: hễ ai cạn `Cred` ngừng tái khám, hệ thống tự động đưa họ ra khỏi mẫu “bệnh nhân đang theo dõi”. Họ không nằm ở cột an toàn, không nằm ở cột tử vong; họ chỉ bốc hơi khỏi tỷ lệ thành công 98% treo ngoài sảnh.
- **Kết quả & Bảo vệ đường đi:**
  - Tách bạch *“mất theo dõi”* khỏi *“tử vong đã xác nhận”*, rồi lưu bản đối chứng kèm dấu giờ và chữ ký gốc → đạt **`CLINICAL_EVIDENCE` *Đủ cục bộ***.
  - Nếu người chơi chỉ chép vội con số mà quên chữ ký xác thực, giao diện hiện rõ ô nguồn trống (có thể quay lại xin xác nhận tới trước `B06`, hoặc vá lần cuối ở `C01`).
  - **Bước chuẩn bị chống `B06`:** Chủ động tạo thêm **một bản sao ngoại tuyến có chữ ký** cất vào thiết bị của Lyra giúp bảo toàn được cả hai mục tiêu khi Edda ra tay ở `B06`. Nhiệm vụ phụ `V-S02` bổ sung lời chứng tự nguyện (không ép công khai tên) nâng `CLINICAL_EVIDENCE` lên ***Bền vững***.

### B02 — “Anh có nhớ tên chị tôi?” · Hành lang cấp cứu
- **Mục đích:** Xé toạc khoảng cách đạo đức giữa Kael và tội lỗi thật bảy năm trước; giới thiệu **Rin Ahn** không có nút “xin lỗi để tăng thiện cảm”.
- **Gameplay:** Đối thoại áp lực cao chốt trạng thái ban đầu của **`RIN_RECORD`**, mở tự do 3 nhánh chuẩn bị `B03–B05`.
- **Diễn biến:** Ánh đèn huỳnh quang trắng gắt phủ hành lang cấp cứu. **Rin Ahn** đẩy một người bị thương từ khu Cấp 0 qua cửa; Kael nép sát tường nhường xe như mọi người qua đường. Chỉ khi cửa phòng cấp cứu khép lại, Rin mới quay sang, đặt tấm bảng điện tử nứt kính chứa 47 đơn khiếu nại lên chiếc ghế trống cạnh Kael. Kael đứng nửa người trong bóng tối, không nhận ra anh. Đêm 47, trên màn hình chỉ hiện mã `47-19` và Kael đã nói *“Không cần”* khi hệ thống hỏi có muốn xem tên nạn nhân không. Giờ em trai cô đứng ngay trước mặt anh, hỏi đúng câu ấy. *(Giữ cảnh hồi tưởng Kael từ chối tra tên cho chặng gần Arc V; đối chiếu nhịp thoại mẫu ở [Đêm 47](./UTOPIA_Dem_47_Kich_ban_0.2.md).)*
- **Ba cách đáp & Biến `RIN_RECORD` (độc lập với `B05`):**
  1. Viện dẫn thủ tục và lệnh khẩn để né trách nhiệm → `RIN_RECORD` giữ ở ***Thiếu***.
  2. Im lặng nghe hết hoặc thừa nhận riêng việc mình đã đọc cảnh báo và vẫn ký → `RIN_RECORD` đạt ***Đủ cục bộ***.
  3. Thừa nhận trực diện và **ký lời khai công khai phần chữ ký của chính mình ngay tại chỗ** lên bản đối chứng giấy gắn cùng hồ sơ lưu của Rin (đồng thời gửi công khai lên kênh cộng đồng khu y tế; nếu người chơi có lập bàn dân sự ở `B05` sau đó thì bản ký được đối chiếu lưu chéo thêm, **nhưng không đòi hỏi phải đi `B05` mới đạt *Bền vững***; tuyệt đối không đưa danh tính người khiếu nại lên màn hình chung) → `RIN_RECORD` đạt ***Bền vững***.
  - Trong mọi nhánh, **Rin giữ nguyên bản gốc và không tha thứ cho Kael**. Nếu Kael chưa công khai ở đây, Arc II vẫn còn một cơ hội nữa trước bàn phát thanh.
- **Khoảnh khắc lặng sau khi Rin đi:** Lyra quay lại tìm Kael và bắt gặp anh đang cầm bút chì viết hai chữ *“Mira Ahn”* lên mặt sau tờ phiếu gửi đồ. Chữ rất nhỏ, nép sát mép giấy, phần giấy còn lại để trắng gần hết. Lyra không hỏi gì. Giữ tờ phiếu này tới `D04`.
- **Mở nhánh tự do `B03–B05`:** Người chơi tự chọn thứ tự đi `B03`, `B04`, `B05` — hoặc bỏ qua cả ba để tiến thẳng `B06`. Trước khi khóa cửa sang `B06`, Thorne luôn báo rõ thứ gì đã thử, ai sẽ giám sát và kệ phụ tùng nào còn trống (đi tiếp chỉ đóng các chuyến ra ngoài viện; `C01` vẫn còn đúng một cơ hội xử lý khẩn tại chỗ).

### B03 — “Phụ tùng không có nhãn” · Kho cũ và Rìa Khu Mô Bỏ Ngỏ · *(Nhánh chuẩn bị · `[MỞ RỘNG 0.2 — Biopunk]`)*
- **Mục đích:** Xây dựng `MEDICAL_REDUNDANCY` bằng vật tư và nhân lực kiểm định thật, đồng thời cho người chơi lần đầu chạm vào **mặt kỳ dị Biopunk** của công nghệ sinh học VITA ([World Bible Tập 7, mục 4–5](../04_Tong_hop/World_Bible/07_Ke_dich_va_Dai_canh_7_Arc.md)).
- **Gameplay:** Dungeon ngắn nhiều lối + **Encounter 2** (tùy chọn). Orin hỗ trợ vận chuyển nếu đã giữ liên lạc ở `P03`; nếu vắng Orin, chuyển kiện qua bàn đệm cơ học trước khi mở cổng.
- **Không gian Biopunk (`[MỚI 0.2]`):** Lối tắt dẫn vào kho vật tư hợp chuẩn cũ chạy sát **Khu Mô Bỏ Ngỏ** — cánh nghiên cứu tiền chuẩn hóa từ trước thời Selene lên ghế. Không khí nóng ẩm 37°C, những dầm thép cũ bị bọc bởi lớp mô mạch mờ và **Cụm Mô Tự Sinh Bỏ Ngỏ (*Orphan Graft-Mass*)** mọc trùm lên tay nắm cửa sắt, phát tiếng gân kéo kẽo kẹt mỗi khi đèn hành lang bật sáng. Người chơi thấy rõ điều Selene từng cảnh báo về công nghệ sinh học mất kiểm soát mà không cần một câu thuyết minh nào.
- **Diễn biến & Lựa chọn vật tư:** Giữa những kệ hàng đầy ắp van hợp chuẩn đã quá hạn kiểm định, rất dễ nảy lòng vơ sạch mang về. Nhưng một chiếc van chưa qua tay người hiệu chuẩn mới chỉ là một khối hợp kim có thể giết người trên bàn mổ. Người chơi phải chọn đúng đời van tương thích, lượng hàng chở an toàn qua băng tải có **robot kiểm kê** giữ hàng (Kael chặn băng tải, Lyra đối chiếu phiếu nhận; Orin đỡ thùng giữ niêm nếu có mặt; xử lý nhánh mô cản lối bằng nhiệt hoặc cắt đường cấp dịch tường sau).
- **Kết quả & Trạng thái dự phòng:**
  - Giao kiện còn nguyên niêm phong cho tổ kỹ thuật của Thorne **và chờ hoàn tất hiệu chuẩn kèm ghi tên người nhận ca** → mở dự phòng tại chỗ (`MEDICAL_REDUNDANCY` tăng lên *Đủ cục bộ*, góp điều kiện *Bền vững* cùng `C02`/`B04`). Tổ nhận ca có thể đứng giữ tuyến thứ ba ở `C02`.
  - Nếu chỉ thả kiện vội vàng rồi đi → vật tư nằm trạng thái chờ kiểm, chưa thể đưa vào ca mổ. *(Liên kết trực tiếp nhiệm vụ phụ `V-S01`.)*

### B04 — “Một chữ ký chưa chắc là đồng thuận” · Phòng thử nghiệm · *(Nhánh chuẩn bị)*
- **Mục đích:** Tạo bằng chứng kỹ thuật theo từng đời thiết bị (`TESTED_PROTOCOL`) và xác lập nguyên tắc đồng thuận có quyền rút lui cùng **Dr. Ivo Park**.
- **Gameplay:** Thử nghiệm trên bàn mô phỏng và van mẫu (tuyệt đối không lắp thử lên bệnh nhân); Lyra đối chiếu dấu giờ bị sửa với sổ hiệu chuẩn giấy + **Encounter 3** (tùy chọn).
- **Thứ tự tự do giữa `B04` và `B05` (Giữ trọn luật `0.1`):**
  - Nếu đã hoàn tất `B05`, Hội đồng bệnh nhân cử người chứng kiến tới ngay.
  - Nếu người chơi vào `B04` trước `B05`, **Dr. Ivo Park** mời một bệnh nhân tự nguyện từ `A04` tới chứng kiến phần mô phỏng và khẳng định họ có toàn quyền đứng dậy rời đi bất kỳ lúc nào. Nếu người chứng kiến cảm thấy bất an và rút lui giữa chừng, **hệ thống lưu phiên ở trạng thái chờ** để người chơi quay lại với người chứng kiến khác hoặc hoàn tất sau `B05` mà không mất tiến độ. *(Một nhân chứng cho phiên thử không thay thế được vai trò giám sát của Hội đồng bệnh nhân.)*
- **Encounter 3 — Thiết bị phản ứng quá ngưỡng `[MỞ RỘNG 0.2 — CHƯA KHÓA CÂN BẰNG]`:** Khi chạy tải van đời cũ, bộ mô phỏng sinh học phản ứng quá áp kích hoạt báo động cục bộ làm **Thể Thực Bào Vô Trùng (*Macro-Phage Unit*)** ở bể mẫu bên cạnh tràn màng bọc về phía kỹ thuật viên. Lyra dùng đầu dò có dây khóa vùng cảm biến (hoặc nhắm vào hạch cảm biến đỉnh màng), Kael che chắn bảo vệ kỹ thuật viên và Dr. Ivo Park — bài học thực tế rằng công nghệ mở cũng mang rủi ro sinh học thật.
- **Kết quả:**
  - Đối chiếu đúng đời van của Nia và ghi rõ ranh giới tương thích → **`TESTED_PROTOCOL` *Đủ cục bộ***.
  - Kiểm định thêm các đời van cũ, ghi chép đầy đủ cả các ca không tương thích và hướng dẫn loại trừ bằng sổ giấy ngoại tuyến → **`TESTED_PROTOCOL` *Bền vững***. *(Không bao giờ đọc kết quả âm tính của đời van cũ là thất bại toàn bộ.)* Kỹ thuật viên hoàn tất `B04` cũng có thể giữ tuyến thứ ba ở `C02`.

### B05 — “Ai đại diện cho người bệnh?” · Phòng Hội đồng bệnh nhân · *(Nhánh chuẩn bị)*
- **Mục đích:** Tách rạch ròi quyền giám sát dân sự tập thể khỏi quyền đồng thuận điều trị cá nhân và xác lập giới hạn thẩm quyền thật.
- **Gameplay:** Ba phiên gặp riêng với ba nhóm lập trường ở `A04`; trình chứng cứ, cam kết minh bạch và tôn trọng quyền từ chối công khai bệnh án.
- **Diễn biến:** Những người từng ngồi trên dãy ghế chờ ở `A04` nay ngồi chung một bàn, và họ không hề đồng lòng. Có bệnh nhân thẳng thừng từ chối đưa hồ sơ của mình ra đọc trước bàn họp — người chơi có thể chọn **tôn trọng quyền từ chối đó** thay vì ép lấy thêm một lá phiếu. Khi đạt đủ sự tin cậy, Hội đồng bệnh nhân hình thành cơ chế **giám sát thử nghiệm, yêu cầu kiểm toán công khai và cử người chứng kiến**. Họ **không có quyền bãi nhiệm Selene** khỏi ghế Hội đồng UTOPIA, và không có quyền quyết định thay bác sĩ hay người giám hộ của Nia. Quyền lực ấy nhỏ hơn Kael từng kỳ vọng — nhưng đó là lần đầu tiên người bệnh cầm nó trong tay mình.
- **Kết quả:** Nâng **`PATIENT_OVERSIGHT`** (*Đủ cục bộ*, và lên *Bền vững* khi hoàn tất 3 quầy tư vấn + biên bản ở `V-S03`) và dựng mốc khởi điểm cho **`CIVIL_MANDATE`** (*Đủ cục bộ* khi lập được bàn dân sự có người tiếp nhận và quyền đòi kiểm toán).

### B06 — “Bản sao của Edda” · Trung tâm liên lạc dịch vụ
- **Mục đích:** Đưa phe **Tiếp Quản (`Edda Vorn`)** vào cuộc như một đối thủ thực dụng có năng lực thật, tạo mồi nổ trực tiếp cho lệnh phong tỏa đêm mổ.
- **Gameplay:** Truy dấu lệnh sao chép firmware đi qua mạng dịch vụ; đưa ra lựa chọn bảo vệ dữ liệu tức thời định hình `DATA_INTEGRITY`.
- **Diễn biến:** Đúng lúc các mảnh chứng cứ vừa ghép thành hình, trạm liên lạc báo hai sự cố chồng lên nhau: kho hồ sơ bệnh án đang bị truy cập bất thường và một gói firmware van tim đang bị rút nóng sang máy chủ ngoài. Người của **Edda Vorn** đứng sau — họ muốn tự lập chuỗi bảo trì thay VITA và không tin vào tốc độ thương lượng của nhóm Kael.
  - **Nếu Lyra đã tạo bản ngoại tuyến có chữ ký từ `B01`:** Cô vừa giữ nguyên chuỗi xác thực gốc tại viện vừa bám được đường sao chép (mở cả hai ô *Nguồn còn xác thực* và *Đã định vị đường rò*).
  - **Nếu chưa tạo bản ngoại tuyến ở `B01`:** Người chơi buộc phải chọn một trong hai — **giữ bản gốc tại viện** (mở *Nguồn còn xác thực*, mất dấu đường rò) HOẶC **bám theo dấu bản sao của Edda** (mở *Đã định vị đường rò*, mất chuỗi xác thực kỹ thuật nhưng hồ sơ điều trị của Thorne vẫn còn).
  - *Lưu ý chốt:* Đường rò chỉ có thể khóa hẳn ở `C05`. Phe Cấp Tiến của Rin có thể đề nghị hỗ trợ phơi bày bí mật nhưng không mặc nhiên đồng tình với việc Edda chiếm giữ firmware — hai phe bất đồng về quyền tự chủ của bệnh nhân, không phải cùng một “phe phản diện”.

---

## HỒI C — GIẾNG NUÔI TẠNG VÀ PHÒNG GHÉP TIM

### C01 — “Đèn đỏ trước cửa mổ” · Sảnh khu phẫu thuật
- **Mục đích:** Chuyển sang áp lực thời gian y tế thật (không tạo đồng hồ đếm ngược giả tạo), trao cơ hội chuẩn bị khẩn cuối cùng và đặt **cảnh báo cứu hộ đầu tiên** cho `D02`.
- **Gameplay:** Màn chuẩn bị chiến thuật trước phong tỏa; chọn nhờ một tổ hoàn tất **đúng một** việc tại chỗ.
- **Ba lựa chọn khẩn cấp cuối (chọn tối đa 1):**
  1. Xin xác nhận lại bảng đối chứng `B01` → nâng `CLINICAL_EVIDENCE` lên *Đủ cục bộ*.
  2. Kiểm định nhanh một mẫu đúng đời van Nia cùng bác sĩ và nhân chứng tự nguyện → nâng `TESTED_PROTOCOL` lên *Đủ cục bộ* (không cần ra lại kho).
  3. Điều đội bảo trì VITA trực máy → đội này có thể xử lý giúp **một** cảnh báo sự cố trong trận `C04` thay người chơi *(lưu ý: vật tư thuê khẩn theo ca không tạo thành trạm bảo trì độc lập dài hạn sau ca)*.
  - Không lựa chọn nào ở đây phục hồi được chữ ký gốc đã mất tại `B06`.
- **Cảnh báo cứu hộ #1 (Khóa bảo vệ chống bẫy tử vong):** Dù người chơi chuẩn bị tới đâu, ê-kíp vẫn dựng sẵn phương án cứu hộ của VITA. Thorne chỉ thẳng vào ô nguồn tạm trên phiếu trực: *“Nó chỉ đủ đưa con bé qua hành lang. Vào trong kia phải có người đem bộ thứ hai tới.”* Giao diện hiển thị rõ khoản nợ phát sinh nếu phải chuyển sang cứu hộ VITA và nguy cơ mất hỗ trợ sống nếu bỏ qua lượt chuyển bộ thứ hai.
- **Diễn biến:** Vụ rút nóng firmware của Edda kích hoạt còi an ninh toàn khu đúng đêm Nia chuẩn bị lên bàn mổ. Để ngăn `SENTINEL` có cớ tràn quân vào bệnh viện, **Selene** xử lý nội bộ: bà lệnh cho đội bảo vệ giữ máy hỗ trợ sống chạy ổn định và điều tra xâm nhập. Khi mệnh lệnh xuống tới đội trưởng **Ysen Hale**, anh hiểu nó bằng bản năng người cha từng mang nợ phòng mổ này: khóa kín lối vào khu thiết bị trước mọi người lạ. Cánh cửa vô trùng sập đèn đỏ ngay trước mắt Thorne.

### C02 — “Ba đường dưới sàn kính và Giếng Nuôi Tạng Sâu” · Tầng kỹ thuật · *(`[MỞ RỘNG 0.2 — Biopunk]`)*
- **Mục đích:** Tách tải độc lập cho máy hỗ trợ sống của Nia khỏi lưới dùng chung với trạm `DREAM` theo **tuyến khẩn cấp bám sát ca mổ**, không kéo dài thành màn đi lạc làm loãng tính cấp bách của Nia.
- **Phân biệt nhịp độ với `B03–B04`:** Trong khi `B03–B04` là giai đoạn khám phá trước phong tỏa (cho phép người chơi quan sát kỹ kiến trúc mô tự sinh ở rìa *Khu Mô Bỏ Ngỏ* và bể mẫu không bị áp lực đồng hồ phẫu thuật), thì `C02` là **tuyến kỹ thuật khẩn cấp ngắn, đi thẳng vào ba tuyến sống còn** dưới sàn kính. Góc máy dọc mở xuyên sàn cho thấy **Giếng Nuôi Tạng Sâu** năm tầng rực lam dịu với những bó mạch máu nhân tạo sống quấn quanh dầm thép 37°C — chỉ một nhịp choáng ngợp về quy mô rồi lập tức kéo người chơi trở về mục tiêu giữ nhịp tim Nia.
- **Gameplay — Xử lý ba tuyến dưới sàn kính (Giữ trọn bảng `0.1`):**
  - Người chơi chọn **hai tuyến** làm trực tiếp tại đây. Nếu đã có kỹ thuật viên nhận ca từ `B03` hoặc hoàn tất `B04`, họ giữ giúp **tuyến thứ ba**. Nếu không, điều dưỡng trực máy giữ mức tối thiểu và đẩy tuyến còn lại thành **tuyến chờ ở đầu trận `C04`**:

| Tuyến chờ nếu chưa làm ở `C02` | Dấu hiệu đầu trận `C04` | Hành động xử lý |
|---|---|---|
| **Điện dự phòng** | Dải đèn pin dự phòng tắt từng ô | Lyra chuyển tải trước khi kiểm lệnh |
| **Làm mát** | Hơi nước mờ mặt kính dưới sàn | Kael mở đường cho tổ trực thông ống |
| **Khóa truy cập** | Thẻ của Thorne sáng vàng báo treo | Lyra đối chiếu thẻ cùng lệnh gốc |

- **Chạm trán Biopunk trong tầng kỹ thuật `[MỚI 0.2 — THỬ NGHIỆM]`:** Khi báo động vô trùng quét qua giếng tạng, một **Mạng Tuần Hoàn Tập Thể (*Shared Perfusion Node*)** khóa nhầm van hồi tiếp của tuyến làm mát phòng mổ và kích hoạt một **Thể Thực Bào Vô Trùng** chặn hành lang. Người chơi phải dùng đầu dò có dây của Lyra cô lập van hồi tiếp rồi tháo khóa cơ thay vì đánh vỡ bể tổng (đập vỡ bể tổng gây tổn thất nội tạng đang nuôi và để lại cảnh báo y khoa trong nhật ký).
- **Giới hạn kỹ thuật:** Chỉ chuyển tải để máy tim Nia chạy độc lập; **cầu dao cách ly trạm `DREAM` vẫn niêm chì đến `C05`**. Không cho phép cắt điện cả tầng.

### C03 — “Đối thủ bảo vệ cùng một người và Ray cáng kẹt” · Cầu hành lang vô trùng · *(`[MỞ RỘNG 0.2]`)*
- **Mục đích:** Đặt một lựa chọn chiến thuật có cái giá vật chất ngay trước mắt (bộ phận phá được trên đại cảnh) và trao cho **Ysen Hale** động cơ con người trọn vẹn trước khi vào trận boss.
- **Lựa chọn trên cầu kính — Cụm Tay Phẫu Thuật Mất Lệnh (`[MỚI 0.2 · THỬ NGHIỆM — CHƯA KHÓA CHỈ SỐ]`):** Giữa cầu kính nhìn xuyên xuống giếng nuôi tạng, báo động vô trùng làm **Cụm Tay Phẫu Thuật Mất Lệnh (*Gantry Suture-Rig*)** khóa cứng một chiếc cáng cấp cứu ngay giữa đường ray tự động. Trước khi bấm chọn, góc máy cho người chơi thấy rõ **chiếc cáng cấp cứu kế tiếp đang tiến tới ở đầu hành lang**:
  - **Phương án 1 — Bẻ chốt ray bằng dùi cui xung chấn (Kael):**
    - *Lợi thế chiến thuật sang `C04`:* Giải phóng cáng hiện tại tức thì trong 1 nhịp, **bảo toàn toàn bộ thể lực, tài nguyên kỹ năng và nhịp chủ động của cả Kael lẫn Lyra** ngay đầu trận Ysen Hale (bước vào Pha 1 ở trạng thái đầy đủ nhất).
    - *Cái giá vật lý:* Đường ray bị cong hỏng không thể chở chiếc cáng kế tiếp về đúng tuyến (điều dưỡng phải đẩy đường vòng lâu hơn và ghi nhận sự cố hạ tầng trong nhật ký).
  - **Phương án 2 — Đỡ cả giá cáng để Lyra tách cảm biến hành trình:**
    - *Chi phí chiến thuật sang `C04`:* Kael phải chịu tải va chạm từ cụm tay phẫu thuật và Lyra tiêu hao một phần nhịp/tài nguyên thiết bị đầu dò trong 2 lượt ngắn, nên **bước vào đầu trận Ysen Hale trong trạng thái hao lực hơn** (đòi hỏi căn nhịp đỡ và ổn định máy cẩn thận hơn ở Pha 1).
    - *Lợi ích hữu hình:* Giữ nguyên vẹn đường ray cho chiếc cáng kế tiếp đi qua an toàn; đồng thời hành động bảo vệ thiết bị bệnh viện giúp làm dịu thái độ nghi kỵ của tổ trực và Ysen (bổ sung sắc thái đối thoại ở `C04`/`D03`).
  - **Nguyên tắc cân bằng:** **Cả hai phương án đều giữ nguyên đường thắng sạch (kể cả không gây sát thương) ở `C04`**; mức hao hụt cụ thể và ngưỡng điểm chuẩn sẽ chốt ở đợt **Combat `0.2`**.
- **Đối mặt Ysen Hale (Giữ trọn bản `0.1`):** Trên mặt trong tấm khiên xung chấn của Ysen có gắn một **con cá nhỏ gấp từ dây đeo tay bệnh viện** của con anh — đứa trẻ từng qua cửa tử ngay sau cánh cửa phòng mổ này. Ysen giữ cửa không phải vì mù quáng phục tùng tập đoàn, mà vì anh từng tận mắt chứng kiến một bệnh nhân chết trên sàn do firmware bẻ khóa.
  - **Lợi ích chuẩn bị trước trận:** Nếu người chơi cho Ysen xem **biên bản thử đúng đời van Nia** (từ `B04` hoặc `C01`), anh để kỹ thuật viên lách qua khiên xử lý xong tuyến chờ `C02` ngay trước khi trận bắt đầu. Nếu giữ kín hoặc chưa thử, tuyến chờ chuyển sang lượt mở màn của `C04`.
- **Điểm vênh:** Lệnh gốc của Selene yêu cầu duy trì hỗ trợ sống và điều tra xâm nhập — vẫn giữ tên **Aris Thorne** trong danh sách được vào phòng mổ. Nhưng Ysen khóa luôn lối của Thorne. Hai bên cùng đang cố giữ cho một đứa bé mười hai tuổi được sống, chỉ vì không tin người đứng đối diện.

### C04 — BOSS: YSEN HALE · “Quyền vào phòng điều trị”
- **Loại trận:** Chiến đấu theo lượt phòng vệ mục tiêu, hỗ trợ đa hướng tiếp cận (chủ động phá thế, bảo toàn hạ tầng hoặc thắng hoàn toàn không gây sát thương).
- **Đội hình:** **Kael + Lyra** (Orin có thể xuất hiện hỗ trợ môi trường từ cửa phụ nếu đã giữ liên lạc `P03` và hoàn tất `B03` — không bắt buộc để thắng và không đứng trong đội hình chính).
- **Mục tiêu thắng:** Giữ máy hỗ trợ sống trên ngưỡng an toàn, ngăn khóa phòng điều trị và thuyết phục Ysen hạ khiên bằng chứng cứ gốc — hoặc khống chế phi sát thương mà không phá hủy phòng máy.
- **Khung luật trận `[THỬ NGHIỆM — CHƯA KHÓA CÂN BẰNG]` (Giữ trọn 100% logic & đường thoát của `0.1`, mở rộng quyền chủ động từ World Bible `0.4.1`):**
  - Mỗi vòng Kael và Lyra có một hành động (vị trí đèn sàn báo trước sự cố ở vòng kế tiếp, biểu tượng khiên báo tuyến ống Ysen chuẩn bị ép chặn). Ysen và hai bệ khống chế chỉ sử dụng phương tiện **phi sát thương** trong khuôn viên bệnh viện.
  - **Pha 1 — Giữ hành lang:** Nếu còn tuyến chờ từ `C02`, có một vòng mở màn riêng để xử lý theo bảng `C02` (lượt dư được dùng để quét trước lệnh). Sau đó người chơi tự chọn nhịp tiếp cận:
    - *Hướng chủ động (Phản công / Cô lập):* Kael dùng dùi cui xung chấn ở thế **Che chắn Phản công** đẩy lệch bệ khống chế hoặc bật mở góc khiên của Ysen; Lyra dùng đầu dò có dây cô lập bệ phóng lưới keo và **Đối chiếu Lệnh** để lộ dòng tên Thorne vẫn nằm trong lệnh gốc của Selene.
    - *Hướng bảo toàn (Không gây sát thương):* Kael chuyên tâm **Can thiệp → Che chắn tuyến ống** trong khi Lyra đọc lệnh đối chiếu. *(Nếu bỏ lỡ ở Pha 1, cả hai thao tác vẫn dùng được ở pha sau.)*
  - **Pha 2 — Giữ máy trước nguy cơ lâm sàng:** Hai vòng kế tiếp lần lượt báo **sụt áp điện** và **nghẽn làm mát** (mỗi sự cố luôn báo trước một vòng). Một người dùng **Ổn định Xung Nhịp** (hoặc gọi tổ trực `C01` xử lý thay một lần), người còn lại bảo vệ tuyến ống hoặc tiếp tục đối chiếu chứng cứ. Nếu đã giữ liên lạc `P03` và xong `B03`, **Orin** chuyển một bộ linh kiện hiệu chuẩn qua cửa phụ thay cho một lượt ổn định.
  - **Pha 3 — Mở cửa bằng kiểm chứng tại chỗ:** Khi máy đang *Ổn định*, tuyến ống còn nguyên, lệnh gốc đã đối chiếu và cả ba ô chứng cứ (**`CLINICAL_EVIDENCE`**, **`DATA_INTEGRITY`**, **`TESTED_PROTOCOL`**) đạt tối thiểu ***Đủ cục bộ***, lệnh **Đề nghị kiểm chứng tại chỗ** mở khóa. Ysen đọc tên Thorne ở dòng cuối nhật ký gốc, nhìn đồng hồ áp suất Kael vừa che chắn, rồi tự tay hạ khiên mở đường cho Thorne (và người chứng kiến dân sự nếu đã cử ở `B05`). **Người chơi không tấn công Ysen hay thiết bị một đòn nào vẫn thắng trọn vẹn.**
- **Khi thiếu chứng cứ:** Lyra chỉ rõ ô chứng cứ nào còn trống. Kael phải ghìm khiên (hoặc đánh vỡ lớp giáp đệm của khiên bằng đòn chủ động — **mất thế giáp chỉ giúp ghìm khiên, không tự mở cửa**) để Lyra mở lối trực tiếp cho Thorne theo lệnh đã xác minh. Nếu chưa đối chiếu lệnh, tốn thêm một vòng phòng vệ để đọc lệnh. Khống chế cưỡng bức làm chậm ca và phát sinh chi phí thuê thêm kíp trực.
- **Khi lỡ cảnh báo (Bảo toàn nhánh cứu hộ — KHÔNG giết Nia trong `C04`):** Bỏ một sự cố hoặc để ống bị chặn chuyển trạng thái máy từ *Ổn định* sang *Cần can thiệp*. Nếu sự cố tiếp theo nổ ra khi máy chưa được hồi phục, Thorne lập tức bật **nguồn vận chuyển tạm** đưa Nia qua lối khẩn cấp — kết thúc trận bằng đường cứu hộ (mất cơ hội kiểm chứng tại chỗ với Ysen, bước sang `D02` với tuyến chính chưa phục hồi). Chỉ cho chơi lại trận khi cả đội bị hạ.

### C05 — “Ai đã sao chép firmware?” · Trạm khóa cục bộ
- **Mục đích:** Giải quyết trực tiếp đường rò rỉ của phe Tiếp Quản (`Edda Vorn`) và cho người chơi **tự tay kiểm chứng giới hạn thứ ba của `DREAM`**.
- **Gameplay:** Tự gạt cầu dao vật lý trạm `DREAM` + niêm phong tủ dịch vụ firmware.
- **Diễn biến — Gạt cầu dao tay màu cam:** Kỹ thuật viên xác nhận máy tim của Nia đã tách tải hoàn toàn (hoặc đang chạy trên nguồn vận chuyển tạm). Tại một trạm `DREAM` đã trống ghế ngay sát khu kỹ thuật, **người chơi tự tay điều khiển Lyra gạt cần cách ly vật lý màu cam**. Đèn lam tắt ngấm; gửi lệnh thử từ bàn trực ngoài phòng, tín hiệu dừng tuyệt đối ngoài khóa — không một xung lệnh nào từ xa lọt qua được. *(Nếu trước đó mất nguồn lưu cục bộ, chỉ còn bản ghi ngoại tuyến đã sao.)*
- **Đường sao chép firmware của Edda:** Tủ dịch vụ nằm phía bên kia phòng.
  - Nếu đã định vị đường rò ở `B06`: Lyra kịp niêm phong cổng trước khi quá trình sao chép hoàn tất (`DATA_INTEGRITY` có cơ hội lên ***Bền vững*** nếu giữ đủ bản gốc).
  - Nếu chưa định vị ở `B06`: Lyra vẫn đóng được cổng ngăn rò thêm, nhưng người của Edda đã kịp mang một bản sao ra ngoài (bằng chứng gốc vẫn còn nguyên giá trị nếu chữ ký không bị sửa). Giữ dấu vết tại trạm phục vụ kiểm toán về sau, không đuổi theo cắt ngang phòng mổ.
- **Dựng song song:** Toàn bộ `C05` diễn ra trong lúc đội cứu hộ đang chuyển Nia vào phòng ghép — bác sĩ Thorne tiến hành công việc của mình mà không chờ điều tra hay biểu quyết chính sách.

---

## HỒI D — SAU TIẾNG NHỊP

### D01 — “Chọn đường bảo trì” · Trước phòng ghép
- **Mục đích:** Trao quyết định chính sách cộng đồng sau khi người chơi đã thấy đủ hậu quả và có cơ hội chuẩn bị — đồng thời tách cứng khỏi quyết định y khoa riêng của Nia (`D02`).
- **Gameplay:** Xếp thẻ ba đại diện bệnh nhân từ `A04` lên bảng phương án; từng người tự nhận hoặc trả lại thẻ. Màn hình hiển thị rõ ai vẫn được bảo trì, ai có thiết bị chưa tương thích và ai gánh chi phí. Bảng chuyển cho Selene và đại diện bệnh nhân, **tuyệt đối không điều khiển máy tim của Nia**. *(Nếu Nia cần cứu hộ ngay do mất tuyến ở `C04`, hệ thống đưa phiếu điều trị riêng lên trước, cắt thẳng sang `D02` rồi quay lại hoàn tất `D01` trước `D03`; mã cảnh giữ nguyên.)*
- **Ba phương án chính sách (điều kiện triển khai chi tiết tại mục 5.1):**
  - **Đường A — Chuyển đổi song song có đồng thuận:** Người muốn ở lại VITA vẫn được bảo trì đầy đủ; nhóm có thiết bị tương thích và tự nguyện được chuyển sang chuẩn bảo trì độc lập dưới sự theo dõi của bác sĩ độc lập (`Dr. Ivo Park`) và đại diện bệnh nhân giám sát. Phương án tốn người và vật tư nhất, nhưng **không mặc định Nia chết vì tốn thời gian**.
  - **Đường B — Công bố mở chuẩn nhanh:** Công bố giao thức kỹ thuật có căn cứ và đòi quyền tự sửa chữa, mở rộng tiếp cận nhanh nhất. Nếu thiếu kiểm định theo từng đời van, biến chứng tăng (hệ thống hiện danh sách rủi ro và cho phép thu hẹp thành thông báo cảnh báo, tuyệt đối không công bố bệnh án riêng); nếu chuẩn bị tốt, mang lại lợi ích rộng mà không bị trừng phạt cơ học. Không ép mọi bệnh nhân phải rời VITA.
  - **Đường C — Thỏa thuận chuyển tiếp có giám sát:** Selene nhượng quyền bảo trì đối với các đời thiết bị đã qua kiểm định kèm nghĩa vụ kiểm toán công khai và trần phí; độc quyền chưa chấm dứt hẳn nhưng có lộ trình thực chất, không để phe ngoài dựng độc quyền mới dưới danh nghĩa cứu trợ.
- **Quyết định điều trị riêng (Tách biệt khỏi màn hình chính sách):** Trong lúc người lớn chốt bảng chính sách, **Aris Thorne** và **Elin Senn** ngồi xuống bên giường Nia, giải thích lại kế hoạch ca mổ bằng lời dễ hiểu cho em một lần nữa. Nia có thể hỏi lại, xin nghe thêm hoặc nói ra điều em sợ. Hội đồng bệnh nhân không bỏ phiếu thay gia đình. Nếu phương án độc lập chưa đủ điều kiện, tuyến VITA vẫn mở cho gia đình chọn.

### D02 — “Trong phòng mổ” · Cảnh xen gameplay ngắn
- **Mục đích:** Để người chơi chạm vào hậu quả vật chất của sự chuẩn bị thay vì chỉ nhìn bảng kết quả.
- **Gameplay:** Điều phối ngắn ngoài phòng mổ + **hai lớp cảnh báo cứu hộ bắt buộc**.
- **Diễn biến:** Thorne đọc lại phương án đã thống nhất với Elin. Kael đứng ngoài cửa kính phòng mổ:
  - Khi tuyến thường ổn định: Kael kiểm tra chữ ký người nhận ca trực bảo trì sau mổ.
  - Khi đang chạy bằng nguồn vận chuyển tạm hoặc tuyến chính mất tải từ `C04`: Kael phải điều phối chuyển **bộ nguồn thứ hai** tới phòng mổ hoặc bấm gọi tổ trực VITA tiếp ứng. Nếu hụt thao tác, cảnh tạm dừng để người chơi chọn lại.
- **Hai cảnh báo chống bẫy tử vong (Giữ trọn luật `0.1`):**
  - Cảnh báo 1 đã hiển thị ở `C01`. Nếu tuyến chính không giữ được, `D02` dừng lần nữa trên tiếng chuông gọi hỗ trợ của phòng mổ (**nút mặc định luôn là chuyển sang cứu hộ**).
  - Hệ thống chỉ ghi nhận trạng thái bỏ cứu hộ khi người chơi **đã đọc rõ hậu quả, chủ động bỏ qua bước điều phối còn lại và bấm xác nhận thêm một lần nữa**. Không bao giờ có lựa chọn ra lệnh bác sĩ bỏ bệnh nhân; ê-kíp vẫn dốc toàn lực cấp cứu. Một khi bộ nguồn thứ hai bàn giao thành công, khóa vĩnh viễn nhánh tử vong (chi tiết tại bảng mục 5.2).

### D03 — “Người được cứu không phải bằng chứng của ta” · Hành lang sáng sớm
- **Mục đích:** Để người chơi đi lại chính con đường đêm qua dưới ánh sáng ban ngày, chạm vào từng đồ vật thể hiện hậu quả thật và quay lại gặp hai mẹ con Khu 7.
- **Diễn biến — Hành lang sau cao trào:** Trời hửng sáng. Hành lang `C03` không còn rào chắn; tấm khiên xung chấn dựng gọn sát tường. Nếu **Ysen Hale** đã tự hạ khiên mở cửa, anh đang đứng giữ lối cho xe đẩy đi qua — và vẫn thẳng thắn từ chối ký vào đơn ủng hộ công bố chuẩn mở rộng. Nếu anh bị khống chế cưỡng bức, một đồng nghiệp khác đứng thay ca. Nếu Nia đã phải đi lối khẩn cấp, Ysen vẫn đứng ở cánh cửa anh không mở, khiên dựng bên chân; anh nhìn chiếc xe đẩy trống đi qua mà không hỏi ca mổ ra sao. Ở quầy tiếp nhận, người mang thiết bị đời cũ từ `A04` vẫn lặng lẽ tới rút số khám như mọi tuần.

| Kết quả `D02` (`NIA_STATUS`) | Vật người chơi chạm vào | Cảnh & Phản ứng cụ thể |
|---|---|---|
| **Ổn định** | Chiếc ghế cạnh giường, đôi giày lau sạch dưới gầm | Elin đọc mẩu giấy nhỏ Nia viết trước ca mổ: *“Nhờ cô để bài kiểm tra trong ngăn bàn.”* Nếu đã làm `V-S04`, người chơi cất lá thư của lớp vào cặp sách em. |
| **Sống phụ thuộc bảo trì khẩn** | Phiếu trực kèm tờ hóa đơn mới in | Elin lấy bút gạch ngày lĩnh lương trên lịch, lặng lẽ đếm số ngày tới kỳ bảo trì kế tiếp. Người chơi có thể chép lại lịch trực nhưng không có lời hứa xóa nợ dễ dãi. |
| **Không qua khỏi** | Túi đồ cá nhân tại quầy trả vật dụng | Elin kéo khóa túi, rồi mở lại để bỏ nốt chiếc giày còn sót dưới chân ghế. Kael chỉ có thể giữ cửa hoặc lùi sang một bên. **Tuyệt đối không xuất hiện thoại hậu phẫu, lịch tái khám hay bất kỳ cảnh Nia đi học nào về sau.** |

- **Cảnh đời thường hậu cao trào — Tập cài khuy áo (`[MỚI 0.2]`):** Trước khi ra khỏi cánh bệnh viện, nhóm đi ngang phòng phục hồi nắng sớm của `A01b`. **Hai mẹ con Khu 7** đang ngồi bên khung cửa sổ; đôi tay phục hồi của người mẹ hoạt động vững hơn hẳn hôm nhặt gạo — bà chậm rãi cài từng chiếc khuy áo sơ mi cho con gái trong khi chiếc chăn mỏng vẫn phủ kín đôi chân yếu trên xe đẩy. Cảnh này diễn ra hoàn toàn độc lập với kết quả `D02` của Nia: vừa thừa nhận trọn vẹn giá trị thật của `VITA` trên đôi bàn tay mới, vừa giữ nguyên mạch bệnh sử thân dưới dẫn sang đêm máy bơm ngừng ở Arc III.
- **Dư âm:** Qua lớp kính quầy tiếp nhận, người bệnh từng nói muốn ở lại VITA tự tay đặt cổ tay lên máy quét. Bảng thông báo `D01` treo ngay cạnh đó cho người chơi thấy phần nào của buổi sáng này đã đổi khác nhờ tay mình, và phần nào vẫn đứng yên.

### D04 — “Hóa đơn đi qua nhà máy” · Trạm thanh toán và lối về
- **Mục đích:** Móc nối tự nhiên sang Arc II (`LABORA`) bằng một tờ phiếu lương thật và mở kênh liên lạc đầu tiên với **Seraphine Dune** mà không cần thông báo màn hình.
- **Diễn biến — Phiếu lương bị trừ tại nguồn:** Ở quầy thanh toán cổng phụ, một người thợ hàn đang dùng răng kéo chiếc găng vải qua hai ngón tay giả bị kẹt cứng. Thấy Kael nhìn, anh chìa luôn tờ phiếu lương ra — phí bảo trì hai ngón tay giả đã bị trừ thẳng trước khi tiền lương hiện lên cổ tay anh. Anh đồng ý cho đối chiếu hai dòng trên phiếu của riêng mình (không bao giờ cần truy cập bệnh án Nia ở bất kỳ nhánh nào). Lyra che tên thợ, giữ nguyên giờ ca và mã khấu trừ. **Orin** — hoặc đi cùng nhóm, hoặc đang có mặt tại quầy nhận lại thùng vận chuyển nếu đã tách ở `P03` — nhận ra ngay mã ca của **Phân xưởng Ép 4 (`LABORA`)**.
- **Seraphine Dune bắt máy từ xa:** Kênh kiểm toán độc lập lẽ ra chỉ phát hộp thư tự động. Nhưng mã liên kết `VITA–LABORA` trên phiếu lương trùng khớp định dạng từng nằm trong hồ sơ của **Milo Krenn**, nên đầu dây bên kia có người nhấc máy. Người chơi chỉ nghe một giọng nữ điềm tĩnh yêu cầu đọc lại ký tự nối giữa hai mã, im lặng đúng một nhịp sau câu nói của Orin (*“Tôi gọi nó là giữ một cánh tay làm con tin”*), rồi nói gọn: *“...Đưa tôi mã hợp đồng”* và gửi bản đối chiếu qua đường truyền. Cô chưa đến bệnh viện và chưa tham gia đội hình thực địa.
- **Cảnh lặng — Bản sao không có tên chị:** Xong việc, Kael và Lyra ngồi lại bên máy lọc nước cuối hành lang. Người chơi đặt hai chiếc cốc giấy xuống băng ghế. Kael cứ gấp rồi lại vuốt phẳng mép tờ phiếu gửi đồ có dòng chữ nhỏ *“Mira Ahn”*. Lyra nhìn bàn tay anh, nhớ tới nửa giây nó dừng lại ở cổng `P04` khi cô đọc họ *Voss*. Cô giữ mảnh mã MNEMOS trong túi, không hỏi gì về nó, chỉ đẩy cốc nước sang phía anh: *“Qua xưởng anh định giải thích dòng trừ này thế nào?”* Kael mở tờ phiếu ra và lần này để nó nằm yên trên gối.
- **Nối việc sang Arc II:** Tin về mã khấu trừ lương lan ra rất nhanh: phe Cấp Tiến đòi công khai toàn bộ hợp đồng, phe Tiếp Quản muốn đứng ra gom quỹ khấu trừ. Người thợ hàn thì chỉ cần đúng một việc nhỏ — anh lật mặt sau tờ bảng ca, khoanh tròn **nửa ca chiều thứ năm** của kỳ tới. Kael mới chỉ kịp nhìn thấy chữ *“xin nghỉ”* ở mặt trước *(nên sẽ lỡ gạch nhầm cả tuần làm của anh, mở thẳng cảnh `P01` Arc II)*.
- **Câu cuối đề xuất (lời người thợ):** *“Nghỉ thì mất hai ngón này. Làm tiếp thì tối nào về con cũng ngủ rồi.”*
- **Hình cuối chương & Màn chuyển:** Người thợ định gấp tờ phiếu bằng một tay; Kael đưa tay giữ hộ mép giấy. Người thợ miết móng tay ngang dòng thứ năm rồi mới chịu buông. Giữa tiếng máy in hóa đơn, tiếng búa dập của nhà máy vang lên đều đặn, kéo qua khoảng nghỉ **3–4 tuần** nối thẳng vào tiếng bấm thẻ ở cổng Phân xưởng Ép 4.

---

## 3. NHIỆM VỤ PHỤ CÓ HẬU QUẢ THẬT

| ID | Tên nhiệm vụ | Nội dung chơi | Hậu quả lâu dài |
|---|---|---|---|
| **V-S01** | **Vật tư có người chịu trách nhiệm** | Cùng Orin (hoặc tổ kỹ thuật) nhận phụ tùng, tìm người hiệu chuẩn và chọn tuyến giữ vô trùng qua rìa Khu Mô Bỏ Ngỏ | Tăng `MEDICAL_REDUNDANCY`; mở tuyến phụ tùng độc lập của Orin cho về sau |
| **V-S02** | **Sổ theo dõi không bỏ tên** | Truy hồ sơ bệnh nhân bỏ tái khám vì nợ; lấy lời chứng tự nguyện mà không ép công khai danh tính. Trong chồng sổ chuyển viện cũ có một ca Đêm 47 mang mã `47-19`: giờ rời Trạm y tế phụ số 4 và giờ tới bệnh viện lệch mười bảy phút so với đường chạy thẳng, không ai ghi lý do. Lyra xin bản sao có dấu kiểm toán, chưa hỏi Kael | Nâng `CLINICAL_EVIDENCE` lên *Bền vững*, tạo thế tranh luận công bằng với Selene |
| **V-S03** | **Quyền nói không** | Dựng ba quầy tư vấn riêng cho ba nhóm lập trường bệnh nhân ở `A04` và lập biên bản giám sát thử nghiệm | Nâng `PATIENT_OVERSIGHT` lên *Bền vững*; tạo đầu mối dân sự cho `LABORA` |
| **V-S04** | **Một lá thư về trường** | Giúp Nia viết và gửi thư về lớp ở Khu 7 mà không cho ai dùng hồ sơ em làm áp phích tuyên truyền | Cảnh đời thường; mở chi tiết lá thư ở `D03` và bức vẽ sân sau có nét bút bạn bè ở Arc III `P03` nếu Nia ổn định (không cộng điểm cứu mạng cơ học) |

**Nguyên tắc không ép buộc:** Tuyệt đối không đòi hoàn thành 100% nhiệm vụ phụ để đạt kết cục tử tế; nhiệm vụ phụ mở rộng biên an toàn và lựa chọn, trong khi tuyến chính luôn có đường cứu hộ kèm cái giá hữu hình.

---

## 4. NHỊP COMBAT VÀ DUNGEON (`[THỬ NGHIỆM — CHƯA KHÓA CÂN BẰNG]`)

Mọi trận đánh trong Arc I phục vụ đúng ba mục đích JRPG (bảo vệ mục tiêu sống, mua thời gian kiểm chứng sự thật, bóc tách niềm tin đối thủ) và tích hợp hệ sinh thái Biopunk từ [World Bible Tập 7](../04_Tong_hop/World_Bible/07_Ke_dich_va_Dai_canh_7_Arc.md). Số lượt, sát thương, chi phí kỹ năng và ngưỡng an toàn là **tham số chưa khóa**, chờ đợt cân bằng Combat `0.2`.

1. **Encounter 1 — Hành lang hậu cần (`P02`):** 2 lượt hướng dẫn phòng hộ chống đội thu hồi phi sát thương; giới thiệu *Can thiệp → Che chắn* bảo vệ NPC và phản xạ đầu tiên của dùi cui xung chấn `UTOPIA`.
2. **Encounter 2 — Tuyến phụ tùng & Rìa Khu Mô Bỏ Ngỏ (`B03`, tùy chọn):** Đối đầu robot kiểm kê giữ băng tải và **Cụm Mô Tự Sinh Bỏ Ngỏ** mọc chắn lối; Kael chặn băng tải, Lyra đối chiếu phiếu nhận, Orin đỡ thùng giữ niêm (hoặc dùng bàn đệm nếu vắng anh).
3. **Encounter 3 — Phòng thử nghiệm (`B04`, tùy chọn):** Thiết bị mô phỏng phản ứng quá ngưỡng kích hoạt **Thể Thực Bào Vô Trùng** tràn màng từ bể mẫu; Lyra khóa vùng cảm biến / nhắm hạch đỉnh màng, Kael bảo vệ Dr. Ivo Park và kỹ thuật viên.
4. **Encounter 4 — Giếng Nuôi Tạng Sâu & Cầu kính (`C02–C03`):** Đối phó **Mạng Tuần Hoàn Tập Thể** (cô lập van hồi tiếp thay vì đánh vỡ bể tổng) và lựa chọn phá bộ phận có hậu quả trước **Cụm Tay Phẫu Thuật Mất Lệnh** (bẻ chốt ray nhanh hỏng ray cáng sau vs. đỡ giá tách cảm biến giữ ray).
5. **Encounter 5 — Boss: Ysen Hale (`C04`):** Trận phòng vệ mục tiêu trên cầu kính với đồng hồ nhịp tim Nia, hỗ trợ cả lối đánh chủ động (phản công mở góc khiên / cô lập bệ khống chế) lẫn lối thắng hoàn toàn không gây sát thương bằng chứng cứ gốc.
- **Ghi nhận phát triển Combat `0.2` (Tiềm năng Giếng Nuôi Tạng Sâu):** Giếng Nuôi Tạng Sâu và rìa *Khu Mô Bỏ Ngỏ* có tiềm năng mở rộng thành cụm dungeon nhiều tầng với mật độ encounter phong phú hơn ở giai đoạn khám phá trước phong tỏa (`B03–B04` và nhánh phụ `V-S01`), trong khi giữ ngắn gọn, dứt khoát tuyến khẩn cấp `C01–C04` để không làm gãy nhịp cấp cứu của Nia. Sẽ tinh chỉnh cụ thể số lượng encounter và cân bằng tài nguyên tại đợt **Combat `0.2`**.

---

## 5. HỆ THỐNG BIẾN — DỮ LIỆU, ĐIỀU KIỆN VÀ ĐƯỜNG THỬ

### 5.1. Tổng quan 8 biến trong Arc I và Điều kiện tại bàn bảo trì `D01`

Thang chuẩn bị gồm ***Thiếu / Đủ cục bộ / Bền vững*** (áp dụng mức cao nhất thỏa điều kiện; không đạt cột đầu thì ghi *Thiếu*). Tuyệt đối không đọc tên biến hay điểm số trong thoại.

| Biến | Tầng biến | Đủ cục bộ | Bền vững | Biểu hiện hữu hình trên màn hình HD-2D |
|---|---|---|---|---|
| **`CLINICAL_EVIDENCE`** | Cục bộ Arc I | `B01` hoặc `C01` có bảng đối chứng ký xác nhận nguồn | Thêm lời chứng tự nguyện đã đối chiếu ở `V-S02` | Sổ theo dõi không bỏ tên có chữ ký đối chứng đặt tại sảnh Hội đồng bệnh viện |
| **`DATA_INTEGRITY`** | Cục bộ Arc I | `B06` giữ được ít nhất một bản có chữ ký gốc | Giữ nguyên cả hai bản và khóa kịp đường sao chép ở `C05` | Hộp lưu ngoại tuyến của Lyra nguyên vẹn dấu giờ, tủ dịch vụ niêm chì |
| **`TESTED_PROTOCOL`** | Cục bộ Arc I | `B04` hoặc `C01` kiểm đúng đời van mục tiêu của Nia | `B04` kiểm thêm đời cũ và lưu đầy đủ giới hạn loại trừ bằng sổ giấy | Bảng tường phân hai cột van tương thích (xanh) và van cũ giữ VITA (vàng) |
| **`PATIENT_OVERSIGHT`** | Cục bộ Arc I | `B05` lập được đại diện và cơ chế rút đồng thuận | Thêm ba quầy tư vấn và biên bản giám sát của `V-S03` | Bàn chứng kiến hai ghế đặt trước phòng thử nghiệm, tờ giải thích rủi ro chữ lớn |
| **`NIA_CARE`** | Cục bộ Arc I *(gập thành `NIA_STATUS` ở `D02`)* | Xem bảng mục 5.2 | Xem bảng mục 5.2 | Bình nguồn phụ, lịch trực có chữ ký Thorne và Elin, bức vẽ sân trường |
| **`MEDICAL_REDUNDANCY`** | **Trường tồn (`I → VII`)** | `B03` có bộ hiệu chuẩn + người trực, hoặc hoàn tất `V-S01` tương đương | Có bộ, người trực, nguồn độc lập đã thử ở `C02` và sổ bảo trì các đời máy ở `B04` | Trạm bảo trì độc lập sáng đèn cạnh cánh nam, kệ linh kiện có chữ ký Orin |
| **`CIVIL_MANDATE`** | **Trường tồn (`I → VII`)** | `B05` lập được bàn dân sự có người tiếp nhận và quyền yêu cầu kiểm toán | Chờ mạng dân sự liên khu ở các Arc sau (`V-S03` tạo đầu mối cho `LABORA`, chưa tự hoàn tất mạng) | Bàn tiếp nhận dân sự và biên bản ghi tay độc lập với cả VITA lẫn phe ngoài |
| **`RIN_RECORD`** | **Trường tồn (`I → V`)** | `B02` im lặng nghe hết hoặc thừa nhận riêng việc đã ký | `B02` nhận trách nhiệm và ký công khai lời khai của chính mình ngay trên bản đối chứng gắn hồ sơ Rin / kênh cộng đồng *(độc lập với `B05`)* | Tờ phiếu ghi tên Mira Ahn và bản sao lời khai Kael trong tay Rin |

*Ghi chú đồng bộ:* Ở `C04`, chỉ cần tối thiểu *Đủ cục bộ* cho ba ô chứng cứ (`CLINICAL_EVIDENCE`, `DATA_INTEGRITY`, `TESTED_PROTOCOL`), không đòi kết quả `C05`. Nếu tuyến điện hoàn tất muộn ở `C04`, cho kỹ thuật viên chạy lại phép thử nguồn trước khi chốt `MEDICAL_REDUNDANCY`. Vật tư thuê khẩn theo ca không tạo năng lực bảo trì dài hạn.

**Bảng triển khai ba phương án tại `D01` (cả ba luôn có thể đặt lên bàn; không cho ký xác nhận tương thích khi chưa thử):**

| Quyết định `D01` | Khi đủ điều kiện triển khai | Khi còn thiếu chuẩn bị |
|---|---|---|
| **A · Chuyển đổi song song có đồng thuận** | Có `MEDICAL_REDUNDANCY`, `TESTED_PROTOCOL` và `PATIENT_OVERSIGHT` từ *Đủ cục bộ* trở lên, có bác sĩ độc lập (`Dr. Ivo Park`) nhận theo dõi. Duy trì đồng thời quầy VITA và quầy độc lập cho nhóm tự nguyện. | Thiếu giám sát → chỉ mở đăng ký quan sát về sau. Thiếu vật tư hoặc thử nghiệm → chưa chuyển thiết bị, giữ nguyên lịch bảo trì VITA. |
| **B · Công bố mở chuẩn nhanh** | Khi `CLINICAL_EVIDENCE`, `DATA_INTEGRITY` và `TESTED_PROTOCOL` đạt *Đủ cục bộ*, công bố đúng phạm vi đã kiểm kèm danh sách thiết bị loại trừ. | Nếu vội phát hành khi thiếu kiểm chứng, các nơi dùng nhầm đời van có thể gặp biến chứng cần cứu hộ. Hiển thị trước danh sách rủi ro và cho phép thu hẹp thành thông báo cảnh báo; tuyệt đối không công bố bệnh án. |
| **C · Thỏa thuận chuyển tiếp có giám sát** | Khi `CLINICAL_EVIDENCE`, `DATA_INTEGRITY` và `PATIENT_OVERSIGHT` đạt *Đủ cục bộ*, Selene ký lịch kiểm toán công khai và quyền sửa từng đời van đã đạt kiểm tra. | Chưa thử đời van → chỉ ký lịch kiểm định. Thiếu nguồn hoặc giám sát → Selene giữ điều khoản thuê bao và tiếp nhận yêu cầu đối chiếu. |

### 5.2. Bảng điều kiện ca mổ riêng `D02` (`NIA_CARE` → `NIA_STATUS`)

Đọc từ trên xuống, dừng ở dòng đầu thỏa điều kiện. Kế hoạch cá nhân của Nia vẫn có thể dùng van VITA đã xác nhận tương thích ngay cả khi giao thức độc lập chưa đạt. **`D01` không phải đầu vào của bảng này.**

| Tình huống thực tế tại `D02` | `NIA_CARE` | `NIA_STATUS` mang sang Arc II–VII |
|---|---|---|
| Ê-kíp xác nhận đủ điều kiện, máy ổn định, đúng bộ van tương thích, có người nhận lịch bảo trì và `MEDICAL_REDUNDANCY` *Bền vững* | **Bền vững** | **Ổn định** *(về nhà ở Khu 7 khi xuất viện, mở cảnh phòng học Arc III)* |
| Ê-kíp xác nhận đủ điều kiện, máy ổn định và có tuyến duy trì tương thích đã bàn giao, kể cả khi dùng đội trực VITA theo lịch thường | **Đủ cục bộ** | **Ổn định** *(vẫn tái khám theo lịch đã bàn giao)* |
| Thiếu tuyến thường, phải dùng nguồn vận chuyển tạm hoặc hụt chuyển tải nhưng người chơi đã điều phối cứu hộ (bộ thứ hai / tổ trực VITA) kịp | **Thiếu** | **Sống phụ thuộc bảo trì khẩn** *(kèm khoản nợ và lịch trực; ở Arc III chuyển sang cảnh trạm xá)* |
| Mất khả năng duy trì sự sống, **cả hai cảnh báo (`C01` & `D02`) đã hiện** và người chơi chủ động bỏ qua cơ hội cứu hộ cuối sau khi xác nhận lần hai | **Thiếu** | **Không qua khỏi** *(khóa bỏ mọi cảnh gặp Nia về sau; không hạ tầng nào đảo ngược được)* |

- **Luật bảo vệ chống lỗi logic:** Nếu đầu vào chưa xác định, giữ cảnh điều phối và mở lại đường cứu hộ — không bao giờ lấy dòng *Không qua khỏi* làm mặc định. Nguồn vận chuyển tạm ở `C04` chỉ đủ đưa Nia qua hành lang; cứu hộ ở `D02` hoàn tất khi bộ thứ hai đến nơi, và **một khi bàn giao thành công, khóa vĩnh viễn nhánh tử vong**.
- **Foldback sang Arc II (`LABORA`):** Sau `D03`, chỉ giữ lại đúng 3 biến trường tồn (`MEDICAL_REDUNDANCY`, `CIVIL_MANDATE`, `RIN_RECORD`) và cờ số phận `NIA_STATUS`. Bốn biến điều tra–giám sát gập vào tình trạng bệnh viện; `NIA_CARE` khép lại tại `D02`; tình trạng rò rỉ của Edda lưu dưới dạng sự kiện `B06–C05` cho Arc II và IV. Bản sao sổ chuyển viện `47-19` *(chỉ có khi `CLINICAL_EVIDENCE` đạt Bền vững)* lưu dưới dạng sự kiện `V-S02` cho Arc V.

### 5.3. Sáu đường thử trên giấy (bảo toàn 100% từ bản `0.1`)
1. **Bỏ cả ba tuyến chuẩn bị và bốn việc phụ:** `B01` lưu nguồn, `B06` giữ hồ sơ, `C01` thử đúng đời van → giữ máy và đối chiếu lệnh ở `C04` để Ysen mở cửa. Đường A chỉ nhận đăng ký nếu thiếu giám sát; ca mổ vẫn có thể ổn định nhờ tuyến thường VITA.
2. **Thử trước, họp sau (`B04` trước `B05`):** Nhân chứng tự nguyện rút lui → lưu phiên trạng thái chờ → mời người chứng kiến tại `B05` rồi hoàn tất `B04` trước `B06` mà không mất quyền kiểm chứng.
3. **Thiếu nguồn xác thực:** `B01` chỉ chép số, `B06` đuổi bản sao không giữ chữ ký → `C01` không thể tạo lại chữ ký gốc đã mất → vào `C04` phải ghìm khiên, cứu máy, đối chiếu thẻ; Nia vẫn có thể sống.
4. **Cùng chọn Đường C, khác kết quả `D02`:** Kiểm tra đủ ba phiên bản của `D03` (ổn định / phụ thuộc bảo trì khẩn / không qua khỏi) trong cùng một lựa chọn `D01`; `D04` luôn dùng phiếu lương riêng của người thợ hàn.
5. **Đổi Đường A, B, C nhưng giữ nguyên điều trị:** Giữ chung hồ sơ và máy ổn định → bảng quầy bảo trì đổi khác trong khi kết quả của Nia không đổi; nếu cần cấp cứu gấp thì `D02` chạy trước khi hoàn tất `D01`.
6. **Kiểm tra cầu nối sang Arc II (`LABORA`):** Thử đủ 3 mức `RIN_RECORD` từ `B02` tại cổng xưởng; nếu Nia mất ở `D02` thì tuyệt đối không ghi lịch tái khám; nếu Kael chưa công khai ở `B02` vẫn còn cơ hội ở bàn phát thanh Arc II.

---

## 6. MẪU LỜI THOẠI KIỂM TRA GIỌNG NHÂN VẬT

- **Nia & Elin (`A01` — quyền sở hữu thân thể qua hóa đơn):**
  > **Nia:** “Ngày mai em có phải nằm ở đây nữa không? Tuần sau lớp em kiểm tra.”  
  > **Elin:** “Bác sĩ nói con sẽ ổn. Chỉ là… có một khoản phí nữa.”  
  > **Kael:** “Khoản phí nào?”  
  > **Elin:** “Khoản phí để cái van tiếp tục được nhận là van của con bé.”

- **Hai mẹ con Khu 7 (`A01b` `[MỚI 0.2]` — thành tựu thật của VITA qua đồ vật):**
  > **Người con:** “Mẹ đừng siết mạnh quá, nát cả gạo rồi kìa.”  
  > **Người mẹ:** *(cười nhỏ, nhìn hai đầu ngón tay mới còn cứng)* “Mẹ tưởng nó trơn như hồi trước. Để mẹ nhặt thêm hạt sạn kia đã.”  
  > **Người con:** *(kéo rá gạo lại)* “Thôi chiều con về mẹ tập cài khuy áo. Con muộn ca bơm rồi.”

- **Selene Vey (`A05` — Kafka lâm sàng, lật mặt sau vật chứng):**
  > **Selene:** “Anh để hai cái van cạnh nhau cho tôi.”  
  > **Kael:** “Cùng cỡ.”  
  > **Selene:** “Lật lại.” *(Ở mặt sau, một vòng khía và hai vòng khía. Kael lật thêm lần nữa.)* “Người ký cho dùng cái thứ hai cũng đo từ mặt trước.”

- **Rin Ahn & Kael (`B02` — không có nút xin lỗi lấy điểm):**
  > **Rin:** “Anh có nhớ tên chị tôi không?”  
  > **Kael:** “Không.”  
  > **Rin:** “Mira Ahn. Chị tôi tên là Mira Ahn.” *(Nhánh nhận trách nhiệm: Kael chạm vào vết nứt ngang ô xác thực.)*  
  > **Kael:** “Tôi đã đọc cảnh báo. Tôi vẫn ký.”  
  > **Rin:** “Bỏ tay ra. Anh đang che chữ chị ấy.”

- **Ysen Hale & Lyra (`C04` — bóc tách điểm vênh lệnh gốc):**
  > **Ysen:** “Con tôi từng nằm bên kia cửa này.” *(Đèn dưới chân Ysen đổi màu. Lyra đặt máy đọc lệnh sát mặt kính.)*  
  > **Lyra:** “Anh đọc giúp tôi cái tên ở dòng cuối.”  
  > **Ysen:** “Thorne.”  
  > **Lyra:** “Bác sĩ đang đứng sau lưng anh.”

- **Orin & Seraphine (`D04` — nhịp im lặng một giây qua đường dây):**
  > **Orin:** “Họ trừ tiền từ lương trước khi người ta chạm vào đồng tiền đó.”  
  > **Seraphine (qua liên lạc):** “Đó là cơ chế bảo đảm thanh toán.”  
  > **Orin:** “Tôi gọi nó là giữ một cánh tay làm con tin.”  
  > **Seraphine:** “...Đưa tôi mã hợp đồng.”

---

## 7. CAMERA, ÂM THANH VÀ DỰNG HÌNH HD-2D

- **`P01`:** Hành lang hẹp, máy đặt thấp, ánh sáng trắng xám. Tiếng máy từ chối Kael nhỏ hơn tiếng chân hàng xóm bước vào phòng; không nhạc bi tráng.
- **`A01` & `A01b`:** Nắng ấm trong phòng Nia cắt qua dòng mã thuê bao trên kính, vang nhẹ tiếng sân trường từ màn hình cũ; phòng phục hồi kế bên chỉ có tiếng *keng* nhỏ của hạt sạn rơi xuống đĩa men xanh.
- **`A02`:** Giai điệu chữa lành chạy gần nhịp tim, lệch đúng một phách khi bệnh nhân quên mất cảm giác sợ.
- **`B02`:** Rin đứng trọn trong ánh trắng hành lang; Kael chìm nửa người trong bóng tối khi không biết tên Mira. Không dùng hồi tưởng tẩy trắng.
- **`B03` & `C02–C03` (`[MỚI 0.2]`):** Chuyển đổi chiều dọc rõ rệt — từ mặt sàn vô trùng sáng sạch nhìn thẳng xuống giếng nuôi tạng năm tầng rực lam đục, âm nền là nhịp bơm tuần hoàn 37°C trầm nặng như tiếng tim trong lồng ngực khổng lồ.
- **`C04`:** Nhạc trận đánh dựng từ nhịp máy theo dõi tim Nia; mỗi lần điện áp tụt hoặc ống nghẽn, nhịp tim gắt và vỡ phách nhưng không át thông tin chiến thuật.
- **`D03–D04`:** Giữ cùng một khung cửa kính cho cả ba nhánh `D02`; âm thanh cận cảnh thay đổi theo kết quả (tiếng kéo ghế / tiếng máy in lịch trực / tiếng kéo khóa túi đồ). Tiếng máy dập nhà máy chỉ trồi lên sau khi người thợ chìa phiếu lương.

---

## 8. KIỂM TRA LIÊN TỤC VÀ CHI TIẾT CHƯA CHỐT

1. **Tách biệt nhân vật:** Mira Ahn (19 tuổi, Đêm 47) không xuất hiện sống ở hiện tại; Rin Ahn là em trai cô; Nia Senn (12 tuổi, chưa có `Seed`) không có quan hệ huyết thống với gia đình Ahn.
2. **Tội thật của Kael & Lộ trình Voss:** Kael tự ký `47/47` theo chỉ thị Thane (Thane không ký thay cho Kael). Hồ sơ Voss chỉ gợi mầm họ Voss ở `P04`; Lyra xác minh ở Arc III–IV và đối chất khi chuyển Arc V → VI.
3. **Thẩm quyền:** Ysen là boss vật lý phi sát thương, Selene là đối thủ tư tưởng. Hội đồng bệnh nhân chỉ giám sát và kiểm toán, không có quyền bãi nhiệm Selene.
4. **Giới hạn `DREAM`:** Trạm nối dây, điện, làm mát, giám sát; tạm dùng tối đa 12 chủ thể / 20 phút / trạm (chờ `Story 0.8`); cầu dao tay chặn 100% tín hiệu từ xa; không thể hồi sinh người đã mất.
5. **Phe phái không đồng nhất:** Rin (Cấp Tiến) và Edda (Tiếp Quản) khác mục tiêu và không đại diện cho toàn bộ bệnh nhân hay Người Bị Xóa.
6. **Không bẫy đạo đức:** `MEDICAL_REDUNDANCY` là năng lực vật chất kéo dài sang `LABORA` và cuối game; sinh tử của Nia phụ thuộc điều trị, chuẩn bị và cứu hộ ở `D02`, hoàn toàn không gắn cơ học với nhãn `D01`.
7. **Chi tiết để mở chờ playtest & đợt Combat `0.2`:** Tổng thời lượng 4–6 giờ; số lượng encounter phụ; công thức sát thương/chi phí kỹ năng/ngưỡng bất ổn máy; số vật tư tiêu hao; chi tiết thoại đầy đủ ở giai đoạn Scene Script.

---

## 9. ĐIỀU KIỆN CHUYỂN TỪ OUTLINE SANG SCENE SCRIPT

Chỉ chuyển sang viết thoại chi tiết khi xác nhận đủ sáu tiêu chí: (1) mỗi cảnh có tác dụng nhân vật hoặc gameplay cụ thể; (2) không khóa đường chính dù bỏ qua toàn bộ nhiệm vụ phụ; (3) trận Ysen có đường thắng không sát thương rõ mục tiêu bảo vệ lẫn đường đánh chủ động sau khi cân bằng ở Combat `0.2`; (4) ba kết quả của Nia rõ nhân quả và đủ hai cảnh báo cứu hộ; (5) triệu chứng Core giữ đúng 2 băng thông và chưa lộ twist; (6) kết thúc Arc để lại thay đổi hữu hình ở bệnh viện và nối mạch tự nhiên sang `LABORA`.

---

## 10. BẢNG NGHIỆM THU ĐỐI CHIẾU ARC I (`0.1` → `0.2`)

| Hạng mục đối chiếu | Bản `0.1` gốc | Bản `0.2` độc lập này | Trạng thái nghiệm thu |
|---|---|---|---|
| **Số cảnh & Tính độc lập** | 24 cảnh (`P01–D04`), 523 dòng | **25 cảnh đầy đủ (`P01–D04` + `A01b`)**, viết lại trọn vẹn, **0 câu “giữ nguyên bản 0.1”** | Đạt — dùng độc lập |
| **Toàn bộ lựa chọn & nhánh cứu hộ** | `P02` (túi/cửa), `P03` (giữ liên lạc Orin), `B01` (bản ngoại tuyến), `B02` (3 mức Rin), `B03–B05` (tự do, nhân chứng rút lui), `B06` (giữ gốc/bám dấu), `C01` (1 việc khẩn + cảnh báo 1), `C02` (3 tuyến bảng chờ), `C04` (kiểm chứng / khống chế / cứu hộ), `D01` (A/B/C), `D02` (2 cảnh báo + 3 kết quả) | **Bảo toàn 100%** mọi lựa chọn, điều kiện, nhánh thất bại, đường cứu hộ và 6 đường thử trên giấy | Đạt — không mất lựa chọn nào |
| **Hệ thống biến & Foldback** | 5 biến cục bộ + 3 biến trường tồn + bảng `D01` & bảng `NIA_CARE` 4 dòng | **Bảo toàn 100%** toàn bộ 8 biến, thang 3 bậc, bảng `D01`, bảng `NIA_CARE → NIA_STATUS` và quy tắc khóa tử vong sau bàn giao bộ hai | Đạt |
| **4 Nhiệm vụ phụ (`V-S01`–`V-S04`)** | Có đủ 4 nhiệm vụ và luật không ép 100% | **Bảo toàn 100%**, kết nối thêm bối cảnh rìa Khu Mô Bỏ Ngỏ vào `V-S01` | Đạt |
| **Tích hợp World Bible `0.4.1`** | Chưa có Biopunk dungeon, tuyến mẹ con Khu 7, ray cáng kẹt, người mẹ Bên Ngoài, văn hóa hậu sinh học | Đã tích hợp: **hai mẹ con Khu 7** (`A01b` nhặt sạn, `D03` cài khuy, độc lập với Nia), **người mẹ Bên Ngoài** (`P04`), **Khu Mô Bỏ Ngỏ & Giếng Nuôi Tạng Sâu** (`B03`, `B04`, `C02`), **Cụm Tay Phẫu Thuật & lựa chọn ray cáng kẹt** (`C03`), **3 mẫu Biopunk Tập 7** | Đạt |
| **Kỷ luật Combat chưa kiểm thử** | Luật thử `0.1` chưa khóa chỉ số | Mở thêm hướng chủ động (phản công / cô lập) cạnh đường không sát thương; **gắn nhãn rõ `[THỬ NGHIỆM — CHƯA KHÓA CÂN BẰNG]`**, không tự ý chốt công thức GDD | Đạt — chờ Combat `0.2` |
| **Hậu kiểm canon tự động** | `0 ERROR, 0 WARNING` | Kiểm tra bằng `python3 tools/check_utopia.py` và rà liên kết nội bộ | Đạt — `0 ERROR, 0 WARNING`, `0 liên kết hỏng` |
