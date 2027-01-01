# UTOPIA — Ma trận Xung đột Nội bộ 6 Cặp (Bộ tứ Nhân vật Chính)

- **Phiên bản:** Character & Arc Design 1.2 `[ĐỀ XUẤT 1.2 — ĐÃ VÁ THEO KIỂM TOÁN]`
- **Đã khóa bản vá nhân vật ngày 29-12-2026** theo [phạm vi giai đoạn 1](./00_TONG_HOP_Character_Arc_1.2_De_xuat.md). Nhãn cũ ghi nguồn đề xuất. Cảnh, thoại mẫu và cơ chế chơi vẫn để thử nghiệm.
- **Phạm vi:** Ma trận xung đột 6 cặp giữa **Kael Ryn**, **Lyra Voss**, **Orin Kade**, **Seraphine Dune** xuyên suốt Arc I → VII và 6 Nhịp Cảnh Đời thường Nội bộ Nhóm (Camp / Transit Beats)
- **Nguồn đối chiếu ưu tiên:** `Character & Arc Design 1.1` (qua `UTOPIA_Canon_Tom_tat.md`) → `Story Synopsis 0.8` (diễn biến & 3 giới hạn kỹ thuật `DREAM`) → `Phân tích Character 1.1`, `Story 0.7` & `Tổng Kiểm toán 1.2` → `Arc I — VITA Scene Outline 0.1` & `Đêm 47 (Bản lưu cảnh)`

---

## 0. Nguyên tắc Thiết kế Động lực Nhóm

1. **Liên minh thực dụng, không kết bạn sáo rỗng:** Bộ tứ không tập hợp vì chung lý tưởng đạo đức mà vì mỗi người nắm một mảnh năng lực sống còn mà ba người còn lại không có. Lòng tin chỉ xuất hiện chậm, luôn có điều kiện và có thể đổ vỡ vĩnh viễn.
2. **Không ai vô tội:** Cả bốn nhân vật đều mang vết xước đạo đức thật từ hệ thống UTOPIA — Kael tự tay ký xác nhận đình chỉ `47/47` người trong Đêm 47 (năm 22 tuổi, dưới chỉ thị của Thane nhưng không bị ký thay và không có ký ức giả tẩy trắng), bỏ dở Hồ sơ Voss 4 năm trước (năm 25 tuổi) và báo cáo vị trí trong Lệnh 7 (năm 27 tuổi); Lyra ban đầu dùng Kael như công cụ mở hồ sơ của cha; Orin từng gây thương tích cho đối thủ ở Đấu Trường LABORA (`Taro Vance [ĐỀ XUẤT]`) và vận chuyển hàng nguy hiểm; Seraphine là người, trên nền **Hạn mức Tồn tại** có sẵn, đã trực tiếp viết/ký nghiệm thu bản vá hàm phạt chéo `CAP-V2.4-CROSS`.
3. **Đội hình hội tụ dần theo đúng tiến độ Arc & Lịch Nhịp Thời gian (*Downtime Calendar*):** Ở Arc I (`VITA`), Kael và Lyra đồng hành trực tiếp; Orin chỉ là khách đồng hành ngắn hạn trên tuyến vận chuyển (`P03`, `B03`, hỗ trợ môi trường ở `C04`) trước khi vào đội cố định ở Arc II (`LABORA`); **Seraphine hỗ trợ phân tích dòng phí từ xa ở Arc I (`D04`) và Arc II (`LABORA`), hiện diện thực địa lần đầu vào cuối Arc III (`DOMUS` — sau khi có cầu nối thực địa tại Khu 7), rồi chính thức gia nhập đầy đủ đội hình chiến đấu từ Arc IV (`AURUM`)**. Giữa các Arc có khoảng lắng hữu hình (*Downtime Calendar*: Arc I → II cách **3–4 tuần**, Arc II → III cách **4–6 tuần**, Arc III → IV cách **2–3 tuần**; tổng hành trình Arc I → IV kéo dài **~3–4 tháng**) để bảo đảm độ tin cậy cho tiến trình hồi phục của Nia, biến động chuỗi cung ứng và tốc độ rạn nứt quan hệ nhóm.
4. **Hành vi cụ thể thay cho bảng điểm ẩn:** Mọi rạn nứt hay tin cậy được dẫn dắt bằng lựa chọn thực tế và thang trạng thái mô tả (*thiếu / đủ cục bộ / bền vững*), quy về kiến trúc **8 Biến Trường tồn xuyên suốt game** (`MEDICAL_REDUNDANCY`, `CIVIL_MANDATE`, `RIN_RECORD`, `LABOR_AUTONOMY`, `FOOD_BUFFER`, `CLEARING_BRIDGE`, `SENTINEL_REFORM`, `DREAM_SAFEGUARD`) cùng trục tâm lý duy nhất `LYRA_BOUNDARY_STANCE` — tuyệt đối không viết số điểm hay tên biến vào lời thoại nhân vật.
5. **Kỷ luật canon, kiến trúc 2 băng thông và quyền tự quyết của người chơi:** Hồ sơ Voss gợi mầm ở Arc I (`P04` — Kael khựng lại nửa giây khi nghe họ "Voss", mở mục nhật ký mờ để người chơi cùng gánh nỗi né tránh thay vì bị giấu góc nhìn), xác minh dần qua Arc III–IV và bùng nổ đối chất khi chuyển Arc V → VI (Kael trao quyền công bố cho Lyra). Tách bạch **2 băng thông**: **`Seed`** chỉ đủ điều tiết hóa sinh/cảm xúc bề mặt (không trích xuất hay hợp nhất ý thức); chỉ hạ tầng có dây **`DREAM`** mới đồng bộ sâu tối đa **12 chủ thể / 20 phút** mỗi trạm dưới giám sát (không hồi sinh người chết; cơ thể sinh học của Dr. Voss còn sống trong buồng hôn mê bảo tồn tại `MNEMOS`; cần trạm, nguồn điện, làm mát tại chỗ và khóa cách ly vật lý chặn hoàn toàn tín hiệu từ xa). Lỗ hổng Ending III là **Chuỗi Nối tầng Không Đặt lại (*Unreset Relay Cascade*)** qua **Khóa Chống Nối Tầng** tại nút trung tâm, mở chiến dịch đồng bộ tự nguyện theo lượt kéo dài nhiều tháng ở các trạm chưa gạt cầu dao; quyết định của Lyra luôn là hệ quả nhân quả tích lũy từ hành trình và giữ quyền xác quyết cuối cho người chơi.

---

## 1. Bảng Tổng quan Ma trận Xung đột 6 Cặp

| # | Cặp nhân vật | Trục bất đồng giá trị | Nút thắt quá khứ / cấu trúc | Lý do thực dụng đi cùng | Đỉnh điểm đối chất | Tác động chính tới cuối game (Arc VII) |
|---|---|---|---|---|---|---|
| **1** | **Kael Ryn ↔ Lyra Voss** | Quyền quyết định thay vì "biết sự thật" vs. Quyền tự kiểm chứng & chủ quyền bản sắc | Kael bỏ dở **Hồ sơ Voss** 4 năm trước dưới sức ép của Thane (khựng lại ngay `P04`); vết nhơ Đêm 47 & Lệnh 7 | Lyra cần lối vào điều tra & sức che chắn của Kael; Kael cần khả năng đối chiếu dữ liệu lâm sàng `MNEMOS` của Lyra | Chuyển **Arc V → VI**: Kael đặt quyền công bố Hồ sơ Voss vào tay Lyra | Đầu vào trọng tâm của `LYRA_BOUNDARY_STANCE`: định hình việc Lyra **giữ hay tháo Khóa Chống Nối Tầng `DREAM`** ở Ending III và cách cô phán xét Kael ở Ending II |
| **2** | **Kael Ryn ↔ Orin Kade** | Trật tự quy trình & "ai đó phải ký lệnh" vs. Sinh tồn cụ thể & ghê sợ bàn tay cầm quyền | Cựu thanh tra `SENTINEL` thi hành cưỡng chế vs. Cựu công nhân `LABORA` bị bộ máy nghiền nát, mất một tay | Kael cần đường hàng ngoài hợp đồng & tay nghề phần cứng của Orin; Orin cần người phá hàng rào an ninh & làm chứng trước thể chế | **Arc II (LABORA)** làm chứng trước Rin & **Arc V (SENTINEL)** trước hai chữ ký với Thane | Quyết định khả năng Kael giữ được liên minh cộng đồng tầng dưới (`LABOR_AUTONOMY`) khi tháo mạng vật lý (**Ending I**) hay bị Orin quay lưng nếu nhận ghế giám sát (**Ending II**) |
| **3** | **Kael Ryn ↔ Seraphine Dune** | Trách nhiệm trực tiếp của người bấm nút (hiện trường) vs. Trách nhiệm thiết kế hệ thống (thanh khoản vĩ mô) | Cựu điều tra viên tầng thực thi (từng bị khóa khoang ngủ Cấp 1) vs. Đồng tác giả **Hạn mức Tồn tại** & tác giả bản vá `CAP-V2.4-CROSS`, con gái Darius Dune | Kael cần bản đồ dòng tiền `AURUM` nối các tập đoàn; Seraphine cần chứng cứ thực địa không thể bị xóa từ xa trước khi đối đầu cha | **Cuối Arc III (DOMUS)** sửa/không sửa dữ liệu dân cư & **Arc IV (AURUM)** xử lý nợ và chuỗi lương thực | Quyết định Seraphine **sống/ở lại, rời nhóm hay thiệt mạng** ở Arc IV (7 trường hợp ở hồ sơ 02, mục 5.2) và thái độ của cô trước phương án cải tổ `6/6` (**Ending II**) vs. tháo mạng (**Ending I**) |
| **4** | **Lyra Voss ↔ Orin Kade** | Tính xác thực của ký ức & cảm xúc (`MNEMOS`) vs. Thực tại vật chất & cái ăn cái mặc (`LABORA`) | Hố sâu giai cấp giữa kỹ thuật viên dữ liệu nội bộ và công nhân cơ khí từng đổ máu ở Đấu Trường | Orin cần Lyra kiểm tra dấu sửa firmware/nhật ký; Lyra cần Orin hiểu giới hạn vật lý của điện, làm mát và khóa cách ly trạm `DREAM` | **Arc II (LABORA)** về gói tối ưu cảm xúc công nhân & **Arc VI (MNEMOS)** trước cửa trạm cách ly Dr. Voss | Đầu vào trực tiếp của `LYRA_BOUNDARY_STANCE`: tạo hoặc phá vỡ **mỏ neo thực tại vật chất** giữ Lyra trước sức cám dỗ của **Ending III** |
| **5** | **Lyra Voss ↔ Seraphine Dune** | Bản sắc & sự đồng thuận không thể quy đổi vs. Chi phí cơ hội & nỗi sợ sụp đổ chuỗi cung ứng | Hai người con gái lớn lên dưới di sản của hai người cha tầng tinh hoa (Dr. Voss hôn mê bảo tồn / ý thức trong Matrix vs. Darius Dune ở ghế `AURUM`) | Mọi hồ sơ bị che đều để lại hai vết song song: dấu ký ức (`MNEMOS`) và dấu dòng tiền (`AURUM`) | **Arc IV (AURUM)** khi phát hiện buồng kín chợ đen `DREAM` tuồn lậu & **Arc VI (MNEMOS)** trước ngưỡng `DREAM` | Đầu vào trực tiếp của `LYRA_BOUNDARY_STANCE` (gồm cả biến số mất Seraphine) — định hình cán cân giữa **giữ người sống hôm nay** và **giữ nguyên con người của ngày mai** |
| **6** | **Orin Kade ↔ Seraphine Dune** | Trách nhiệm bằng xương máu (nạn nhân mất tay) vs. Trách nhiệm thiết kế công thức (tác giả `CAP-V2.4-CROSS`) | Cánh tay thuê bao của Orin bị thu theo khung **Hạn mức Tồn tại** cũ của Darius, trước khi có bản vá. Seraphine viết bản vá phạt chéo khiến cùng cơ chế ấy siết thêm nhiều người khác | Orin có mạng lưới công nhân/phụ tùng nhưng thiếu thanh khoản sống còn; Seraphine có bản thiết kế `CLEARING_BRIDGE` nhưng không ai ở tầng dưới tin họ Dune | **Arc IV (AURUM)**: Khoảnh khắc đối mặt **Sora Lin** `[ĐỀ XUẤT]` và câu hỏi *"tên mình trên tờ giấy mất quyền sống"* | Quyết định độ bền của mạng lưới dân sự hậu chiến (`CLEARING_BRIDGE` + `LABOR_AUTONOMY` + `FOOD_BUFFER`) cho **Ending I** và vết thương đạo đức kéo sang Arc V–VII nếu Seraphine chết hoặc rời nhóm |

> **Cơ chế Xung đột Chéo (Cross-Tension) `[ĐỀ XUẤT]`:** Trong trò chơi, giải quyết êm đẹp một cặp thường làm căng dây cặp khác. Ví dụ: Kael chấp nhận làm giả dữ liệu dân cư để cứu ngay Người Không Tồn Tại ở Arc III sẽ kéo gần Orin nhưng làm Seraphine lạnh đi vì sợ đứt phân phối toàn thành phố và khiến Lyra cảnh giác trước thói quen tự ý sửa hồ sơ của anh; ngược lại, ưu tiên giữ ổn định thanh khoản theo lý lẽ của Seraphine ở Arc IV có thể khiến Orin đặt dấu hỏi liệu Kael có đang quay lại làm bản sao mềm mỏng của Thane hay không.

---

## 2. Phân tích Chi tiết Từng Cặp Xung đột

### 2.1. Cặp 1: Kael Ryn ↔ Lyra Voss
*“Kẻ từng đóng nắp một hồ sơ để giữ trật tự và người con gái cần chính hồ sơ đó để biết cha mình còn là cha mình không.”*

#### 1. Gốc rễ bất đồng giá trị & lịch sử
- **Nút thắt lịch sử (Canon khóa):** Bốn năm trước (khi Kael 25 tuổi), Kael là điều tra viên phụ trách rà soát các điểm bất thường quanh **Hồ sơ Voss** nhưng đã tự ý bỏ dở dưới sức ép chỉ thị từ Thane Arkwright. Song song với đó, Kael còn mang hai vết nhơ thật không thể tẩy trắng: ký xác thực đình chỉ `47/47` công dân trong Đêm 47 (năm 22 tuổi, dẫn đến cái chết của Mira Ahn) và báo cáo vị trí trong Lệnh 7 (năm 27 tuổi). Về phía Lyra, cô là cựu kỹ thuật viên ký ức của `MNEMOS` mang nỗi ám ảnh xác minh giấy đồng thuận của cha — **Dr. Voss**, người chỉ đồng thuận liên kết nhận thức hạn chế chứ chưa từng đồng ý hợp nhất cưỡng bức.
- **Xung đột giá trị:** Kael bước vào hành trình với thói quen nghề nghiệp của `SENTINEL`: tin rằng *nắm được sự thật thì mình phải gánh quyết định thay cho những người yếu hơn*. Lyra lại mang vết thương của một kỹ thuật viên hiểu rõ dữ liệu dễ bị cắt xén ra sao: với cô, *người không được xem bản gốc thì không bao giờ có quyền đồng thuận thật sự*. Lyra không ghét Kael vì anh thiếu thiện chí; cô cảnh giác vì anh quá quen với việc tự quyết định xem người khác "chịu nổi" bao nhiêu phần sự thật.

#### 2. Lý do thực dụng giữ họ đi cùng nhau
- Lyra có quyền kỹ thuật đọc sai lệch dấu thời gian, nhật ký lâm sàng và cấu trúc dữ liệu `MNEMOS`, nhưng cô không có lối vào các hồ sơ bảo mật cũ của `SENTINEL` và cũng không đủ sức giữ đường thoát khi bị lực lượng thu hồi hay an ninh truy ép (như ở P04 và C04).
- Kael đọc được quy trình hiện trường, biết cách che chắn mục tiêu sống và hiểu tư duy vận hành của các cấp chỉ huy, nhưng nếu thiếu khả năng đối chiếu dữ liệu gốc của Lyra, anh chỉ nắm được những mảnh suy đoán dễ bị Selene, Darius hay Thane bác bỏ ngay tại bàn đối chất.

#### 3. Đường cong leo thang qua Arc I → VII
- **Arc I (`VITA` — Điều tra):** Quan hệ khởi đầu bằng hợp đồng thực dụng trước cổng bệnh viện (`P04`). Ngay khoảnh khắc Lyra giới thiệu họ **Voss**, **Kael khựng lại nửa giây** *(nhật ký nhân vật mở mục mờ: “Mình đã thấy họ này ở đâu?”; Lyra thấy bàn tay anh dừng lại nhưng không thấy dòng chữ ấy)*, cho phép người chơi đồng hành trực tiếp với nỗi né tránh của Kael thay vì bị giấu góc nhìn. Một mã tham chiếu từ hồ sơ bảo mật `SENTINEL` cũ lướt qua khi Lyra mở cổng dữ liệu lâm sàng; cô âm thầm chép lại để truy sau — **chỉ gợi mầm, chưa đủ xác minh Hồ sơ Voss**. Ở hành lang cấp cứu (`B02`), Lyra chứng kiến Rin hỏi Kael tên Mira Ahn và thấy Kael không trả lời được. Cô nhìn Kael lâu hơn bình thường nhưng không tra hỏi ngay: cô đang bắt đầu đo xem người đi cạnh mình đối diện với quá khứ như thế nào.
- **Arc II (`LABORA` — Thương lượng · cách Arc I ~3–4 tuần):** Khi gói tối ưu cảm xúc (chạy qua băng thông điều tiết hóa sinh bề mặt của `Seed`) khiến công nhân "hết giận" và Rin buộc Kael chọn có công khai tội lỗi Đêm 47 hay không, cách Kael trả lời quyết định nhịp nghi ngờ của Lyra. Nếu Kael né tránh, Lyra càng giữ khoảng cách và tự lưu riêng bản sao dữ liệu.
- **Arc III (`DOMUS` — Sinh tồn · cách Arc II ~4–6 tuần):** Giữa khủng hoảng lương thực Khu 7 (sau trận bảo vệ kho lạnh với **Bram Tallow `[ĐỀ XUẤT]`**) và triệu chứng đám đông phản ứng bình tĩnh đồng nhất bất thường, khi kiểm tra **nhật ký chuyển tải điện & làm mát ngầm của `DOMUS` tại trạm Khu 7**, Lyra **xác minh mảnh đầu tiên của Hồ sơ Voss**: 4 năm trước một nhánh tải làm mát khẩn cấp đã được trích riêng cho một phân vùng biệt lập tại `MNEMOS` kèm lệnh phong tỏa kiểm tra từ mã đơn vị thuộc `SENTINEL`. Nếu Kael rơi vào khoảnh khắc vỡ im lặng sau cái chết của 12 cư dân dãy ngoài Khu 9, Lyra nhận ra anh không vô cảm — nhưng chính điều đó làm câu hỏi *"vậy tại sao anh lại dừng hồ sơ của cha tôi?"* trở nên nặng nề hơn.
- **Arc IV (`AURUM` — Đấu trí tài chính · cách Arc III ~2–3 tuần, tổng ~3–4 tháng):** Cùng Seraphine (hoặc qua **cuốn sổ tính bìa xám bằng giấy thật** chứa bản trích Sổ cái Ẩn gửi lại qua **Marcus** nếu Seraphine chết/rời nhóm) truy dòng tiền ngầm nối khoản chi bảo mật `MNEMOS`–`SENTINEL` và các **buồng kín cục bộ dùng phần cứng `DREAM` tuồn lậu (giới hạn 20 phút)** trên chợ đen, Lyra **khớp được mảnh thứ hai**: **khoản phí niêm phong, ngày duyệt chi và mã đơn vị điều tra cũ của Kael** bốn năm trước. Giữ đúng kỷ luật kiểm định (bởi sổ cái tài chính `AURUM` chưa chứa nhật ký thao tác nội bộ của `SENTINEL`), Lyra chưa kết tội ngay khi chưa cầm bản gốc trong tay và không làm vỡ trận đấu trí với Darius — nhưng niềm tin của cô vào người dẫn dắt nguội lạnh thành thứ quan sát sắc như dao mổ.
- **Arc V (`SENTINEL` — Xét xử) → Chuyển tiếp Arc VI:** Sau khi Kael đối diện Thane và hai chữ ký Đêm 47 / Lệnh 7, kho bản cứng `SENTINEL` mới phơi bày **nhật ký mở/đóng tệp có độ trễ 14 phút (03:58 → 04:12 sáng)** cùng chữ ký đóng hồ sơ năm 25 tuổi của Kael, còn **bản gốc nằm trong két sau bàn Thane** cho thấy tập hồ sơ thiếu một trang. Anh từng dừng tay dưới sức ép chiến dịch của Thane; mọi lớp vỏ che chắn đều rơi xuống. **Cuộc đối chất trực diện về Hồ sơ Voss nổ ra ở ranh giới chuyển Arc V → VI.** Kael không chối bỏ, cũng không viện lý do mệnh lệnh cấp trên; anh đặt toàn bộ bản gốc Hồ sơ Voss — thứ có thể hủy nát chút danh dự còn lại của anh trước cộng đồng và nhóm — vào tay Lyra, **trao hoàn toàn quyền công bố hoặc giữ kín cho cô**.
- **Arc VI (`MNEMOS` — Tranh luận bản sắc):** Hai người bước vào trạm `MNEMOS` trong thế cân bằng mong manh mới — hoặc trong một **hợp đồng sinh tồn bắt buộc** nếu đã rơi vào rạn nứt không hàn gắn *(kể cả khi Lyra vừa công bố Hồ sơ Voss hủy danh dự Kael và ngừng chia sẻ nhật ký, cả Kael, Orin lẫn Lyra vẫn buộc phải đi chung vì chỉ Lyra đủ chuyên môn mở/khóa trạm `DREAM`, nhưng không ai một mình vượt nổi hàng rào phòng sạch `MNEMOS`)*. Trước ý thức của Dr. Voss trong `Consciousness Matrix` (trong khi **cơ thể sinh học của ông vẫn còn sống trong buồng hôn mê bảo tồn lâm sàng tại `MNEMOS`**, nên "trở về" là cắt liên kết tri thức để tỉnh lại trong thân thể suy yếu, không vi phạm luật cấm hồi sinh), câu hỏi đảo ngược: giờ đến lượt Lyra phải đối diện cám dỗ quyết định thay người khác. Cách Kael đứng cạnh — ép cô hay tôn trọng khoảng trống của cô — là phép thử cuối.
- **Arc VII (`Thành phố Trung tâm` — Hội đồng & Core):** Khi `UTOPIA Core` kích hoạt lỗ hổng **Chuỗi Nối tầng Không Đặt lại (*Unreset Relay Cascade*)** trên giao thức đồng bộ kế thừa của `DREAM`, mọi đối thoại tích lũy giữa Kael và Lyra suốt bảy Arc quy tụ vào thời khắc Lyra đứng trước **Khóa Chống Nối Tầng** tại nút trung tâm.

#### 4. Khoảnh khắc đối chất đỉnh điểm & Hai kịch bản hệ quả `[ĐỀ XUẤT]`
- **Đỉnh điểm:** Giao điểm **Arc V → VI**, khi Lyra đặt bảng đối chiếu hai mảnh chứng cứ từ Arc III–IV cùng nhật ký mở tệp `SENTINEL` (độ trễ 14 phút) trước mặt Kael và Kael giao tệp Hồ sơ Voss nguyên bản cho cô toàn quyền định đoạt.
- **Nhánh A — Tin cậy có điều kiện (Lựa chọn công bố hoặc giữ kín đều mang tinh thần đối đẳng):**
  - *Điều kiện hành vi:* Kael thừa nhận tội thật trước Rin (không đổ lỗi cho thủ tục), tôn trọng sự bất định và quyền tự quyết của bệnh nhân/cộng đồng qua các Arc, giao Hồ sơ Voss nguyên vẹn không cắt xén, và ở Arc VI không ép Lyra phải xem cha mình như nạn nhân hay kẻ phản bội.
  - *Hệ quả Arc VII:* Ngay cả khi Lyra chọn **công bố Hồ sơ Voss** (khiến uy tín Kael bị tổn hại thật ngoài xã hội), cô làm vậy để sự thật sạch sẽ chứ không để hủy diệt nhóm. Ở Arc VII, trục này kéo `LYRA_BOUNDARY_STANCE` về mức *Giữ ranh giới*: Lyra giữ chặt **Khóa Chống Nối Tầng**, **khóa đường Ending III** *(chỉ mở nếu người chơi chủ động đi qua nhánh đối thoại buông xuôi cực đoan, báo hiệu ở Arc VI và nhắc lại một lần trước Buồng Lõi — bảo toàn đồng thời bản sắc Lyra lẫn Player Agency)*.
- **Nhánh B — Rạn nứt không hàn gắn (Lyra trở thành đối thủ tư tưởng ngầm):**
  - *Điều kiện hành vi:* Kael liên tục giấu nhẹm trách nhiệm Đêm 47, tự ý làm giả/giấu dữ liệu thay vì minh bạch, hoặc liên tiếp đẩy người dân vào tổn thất nặng nề do thiếu chuẩn bị mà vẫn nhân danh "vì họ", khiến Lyra nhận ra anh vẫn đang hành xử như một phiên bản mềm hơn của Thane.
  - *Hệ quả Arc VII:* Lyra công bố Hồ sơ Voss trong im lặng lạnh giá và ngừng chia sẻ toàn bộ nhật ký `DREAM` với Kael (chỉ duy trì hợp tác tối thiểu để vượt qua hàng rào `MNEMOS` ở Arc VI). Trước lý luận cuối của `UTOPIA Core`, vết nứt với Kael đẩy `LYRA_BOUNDARY_STANCE` sang *Dao động / Nghiêng về tháo khóa*. Tại cao trào Ending III, người chơi vẫn giữ quyền xác quyết cuối: đồng thuận cùng cô nhả Khóa Chống Nối Tầng (mở chiến dịch đồng bộ tự nguyện theo lượt nhiều tháng), phản biện bằng vật chứng đồng thuận hạn chế của Dr. Voss, hoặc tự tay sập cầu dao cách ly vật lý để bảo toàn Ending I/II với cái giá tình đồng đội tan vỡ vĩnh viễn.

#### 5. Đoạn thoại mẫu giàu subtext (8 câu) `[ĐỀ XUẤT]`
*Bối cảnh: Chuyển tiếp Arc V → VI, hành lang cầu thang thoát hiểm mưa lạnh phía sau trung tâm lưu trữ `SENTINEL`. Trên bậc thang giữa hai người đặt tập Hồ sơ Voss đựng trong bìa nhựa chống ẩm, góc phải còn dấu mã đơn vị bị đóng ngang bốn năm trước.*

> **LYRA:** “Anh không xóa dòng mã thời gian ở góc bìa.”
>
> **KAEL:** “Tôi giữ đúng bản cũ.”
>
> **LYRA:** “Bốn năm trước, trước khi đóng nó lại, anh đọc tới đâu?”
>
> **KAEL:** “Hết. Có ba trang.”
>
> **LYRA:** *(lật tới trang cuối, đặt ngón tay dưới chân trang)* “Ở đây ghi ba trên bốn.”
>
> **KAEL:** “Tôi thấy. Tôi ngồi mười bốn phút, rồi không hỏi.” *(đặt chìa khóa mã hóa lên trên bìa hồ sơ, đẩy sang phía cô)* “Mật khẩu phát tán công khai nằm bên trong. Nếu cô gửi đi tối nay, ngày mai không còn ai trong Khu 7 nghe tôi nói nữa.”
>
> **LYRA:** *(không chạm vào chìa khóa, nhìn vệt nước mưa nhỏ xuống góc bìa)* “Anh đưa nó cho tôi để chuộc lỗi, hay để khỏi phải tự chọn thêm một lần nữa?”
>
> **KAEL:** “Để cô là người chọn. Chuyện đó lẽ ra thuộc về cô từ bốn năm trước.”

*Ghi chú `[ĐÃ DUYỆT 29-12-2026 · 2B]`:* Tới đây Lyra chỉ biết hồ sơ thiếu một trang. Nội dung trang bốn để dành cho Arc VI. Kael không viện Thane làm cớ.

*Hàm ý (Subtext):* Lyra không hỏi Kael "có hối hận không" — cô kiểm tra xem anh có đang đẩy trách nhiệm đạo đức sang vai mình hay không. Kael không xin tha thứ; việc anh gọi thẳng tên hậu quả ("không ai nghe tôi nói nữa") vừa là sự thành thật muộn màng, vừa để lộ nỗi sợ lớn nhất của anh: mất quyền dẫn dắt.

---

### 2.2. Cặp 2: Kael Ryn ↔ Orin Kade
*“Bàn tay từng ký lệnh giải tán và cánh tay mất đi trong dây chuyền mà lệnh đó bảo vệ.”*

#### 1. Gốc rễ bất đồng giá trị & lịch sử
- **Nút thắt lịch sử (Canon khóa):** Kael là cựu điều tra viên `SENTINEL` từng thực thi đình chỉ quyền truy cập trong Đêm 47 và báo cáo vị trí trong Lệnh 7; dù anh đã bị gạt ra ngoài lề ở mở đầu Arc I (cửa khoang ngủ báo đỏ), phong thái thẩm tra, phản xạ kiểm soát hiện trường và ngôn ngữ quy trình của anh vẫn đậm mùi bộ máy cưỡng chế. Orin là cựu công nhân kiêm đấu sĩ của `LABORA`, mất một cánh tay trong vòng xoáy nợ nâng cấp và từng làm những việc gây thương tích để tự sống sót.
- **Xung đột giá trị:** Kael tin rằng *một tập thể không có người đứng ra giữ kỷ luật sẽ tự ăn thịt nhau* — nỗi sợ khiến anh rất dễ trượt sang vai trò người kiểm soát (bóng ma dẫn tới Ending II). Orin lại tin rằng *bất cứ ai tự nhận mình đủ sáng suốt để cầm roi thay cộng đồng rồi cũng sẽ biến cộng đồng thành công cụ* — nỗi sợ khiến anh từ chối đứng lên lãnh đạo cuộc nổi dậy ở Arc II dù mình đủ uy tín.

#### 2. Lý do thực dụng giữ họ đi cùng nhau
- Ở Arc I (`P03`, `B03`), Orin không giúp Kael vì cảm tình: anh đổi tuyến vận chuyển ngoài hợp đồng lấy công việc cụ thể cho cộng đồng (như sửa khóa cửa cho người già và đảm bảo phụ tùng y tế được giao sạch). Kael cần đôi mắt cơ khí và mạng lưới tầng dưới của Orin để phân biệt vật tư dùng được thật với thứ chỉ có giấy phép trên giấy.
- Từ Arc II (`LABORA`) trở đi, Orin nhận ra sức lực một mình hay một xưởng nhỏ không chặn nổi bộ máy liên tập đoàn (hóa đơn VITA trừ thẳng vào lương LABORA). Anh cần kỹ năng chiến thuật, khả năng phá vòng vây an ninh và tư cách "người trong cũ dám khai sự thật" của Kael để mở không gian sống cho người lao động.

#### 3. Đường cong leo thang qua Arc I → VII
- **Arc I (`VITA` — Điều tra):** Căng thẳng ngầm ngay lần đầu gặp ở lối công nghiệp (P03). Orin châm chọc thói quen ra hiệu lệnh của cựu thanh tra nhưng thừa nhận Kael biết dùng thân mình *Che chắn* cho người đưa tin và giữ lời khi bảo vệ thiết bị cho ca mổ của Nia. Orin giữ khoảng cách khách đồng hành, chưa gia nhập nhóm cố định.
- **Arc II (`LABORA` — Thương lượng · cách Arc I ~3–4 tuần):** Bùng nổ lần đầu. Khi Rin Ahn đặt câu hỏi về Đêm 47 ngay trước mặt công nhân và yêu cầu Kael làm chứng công khai, Orin buộc phải nhìn thẳng vào kẻ anh đang đi cùng. Đồng thời, chính Orin cũng bị kéo ra ánh sáng khi đối mặt nạn nhân cũ từ thời Đấu Trường (`Taro Vance [ĐỀ XUẤT]`) không chịu tha thứ cho anh — và trong khoảnh khắc từ chối lãnh đạo cuộc nổi dậy (trao cho `Dren Kolar [ĐỀ XUẤT]` rồi thất bại), cả hai nhìn thấy vết nứt của đối phương: Kael sợ buông quyền, còn Orin sợ cầm quyền.
- **Arc III (`DOMUS` — Sinh tồn · cách Arc II ~4–6 tuần):** Áp lực sống còn đẩy bất đồng thành thực hành. Khi tầng hầm Khu 7 đứng trước lựa chọn làm giả dữ liệu để đếm Người Không Tồn Tại hay chờ quy trình của Mara (song song trận giữ kho lạnh với **Bram Tallow `[ĐỀ XUẤT]`**), Orin thúc Kael hành động ngay cho những người đang đói trước mặt. Nếu Kael chọn ưu tiên kỹ sư Kai để giữ trạm nước dẫn tới 12 cư dân thiệt mạng, Orin không mắng chửi Kael giữa lúc anh ngồi im lặng — anh lặng lẽ gánh phần chôn cất và ghi nhớ rằng "người làm chỉ huy luôn phải chọn ai chết trước".
- **Arc IV (`AURUM` — Đấu trí tài chính · cách Arc III ~2–3 tuần):** Orin cảnh giác khi thấy Kael lắng nghe các phương án thanh khoản phức tạp của Seraphine thay vì cắt đứt ngay vòng nợ. Anh lo Kael đang quay lại ngôn ngữ "ổn định trước, con người sau".
- **Arc V (`SENTINEL` — Xét xử):** Đỉnh điểm thử thách lòng tin giữa hai người đàn ông. Trước Thane Arkwright, Đêm 47 và Lệnh 7 hiện ra đầy đủ. Orin đứng cạnh không phải để tha thứ thay Mira hay Rin, mà để nhìn xem Kael sẽ xử lý người thầy cũ bằng luật trả thù, luật bao che hay luật chịu trách nhiệm thật.
- **Arc VI (`MNEMOS` — Tranh luận bản sắc):** Sau khi sự thật Hồ sơ Voss nổ ra, Orin — kẻ từng quen bị đồng đội lợi dụng ở Đấu Trường — lại đánh giá Kael bằng một tiêu chuẩn thực dụng hơn: *anh ta có dám đứng yên nhận đòn từ Lyra mà không rút súng hay trốn chạy không?*
- **Arc VII (`Thành phố Trung tâm` — Hội đồng & Core):** Hai người đứng trước ranh giới cuối cùng về quyền lực. Orin chấp nhận cái giá đắt của việc tháo mạng vật lý (Ending I) nếu cộng đồng giữ được năng lực tự chủ cơ khí (`LABOR_AUTONOMY`) và hạ tầng tối thiểu; anh là người đầu tiên phản đối dữ dội nhất nếu Kael nhận ghế giám sát thỏa thuận `6/6` (Ending II — kể cả theo Phụ lục Giám sát Chéo hay Hiệp ước Trật tự Cứng).

#### 4. Khoảnh khắc đối chất đỉnh điểm & Hai kịch bản hệ quả `[ĐỀ XUẤT]`
- **Đỉnh điểm:** Gồm hai nấc nối tiếp — **Arc II** (khi Rin buộc Kael làm chứng về Đêm 47 giữa công nhân) và **Arc V** (ngay trước cửa phòng phán quyết Thane, khi Orin hỏi thẳng Kael rằng nếu được quay lại phòng điều khiển đêm đó với đủ thời gian hơn, liệu anh có chắc mình sẽ không ký nữa hay không).
- **Nhánh A — Tin cậy có điều kiện (Hai kẻ có vết sẹo canh chừng nhau):**
  - *Điều kiện hành vi:* Kael công khai thừa nhận chữ ký Đêm 47 ở Arc II mà không đổ cho mệnh lệnh, tôn trọng quyết định của công nhân (kể cả những người như Lena sợ mất thu nhập, đẩy `LABOR_AUTONOMY` đạt *Đủ cục bộ* trở lên), và ở Arc V giữ nguyên tắc trách nhiệm hai chữ ký không tha bổng hay hành quyết mù quáng.
  - *Hệ quả Arc VII:* Orin không gọi Kael là bạn thân, nhưng công nhận Kael là "người duy nhất chịu để người khác giật lại chìa khóa khỏi tay mình". Ở Ending I, Orin huy động mạng lưới thợ và cộng đồng giảm thương vong hạ tầng; nếu Kael đi vào Ending II, Orin không theo Kael lên tháp Hội đồng nhưng để lại một lời cảnh báo sắc lạnh rằng chính anh sẽ quay lại nếu Kael biến thành Thane thứ hai.
- **Nhánh B — Rạn nứt không hàn gắn (Liên minh gãy lưng):**
  - *Điều kiện hành vi:* Kael im lặng che giấu Đêm 47 ở Arc II, phớt lờ cảnh báo của công nhân/nạn nhân, hoặc đẩy tình huống Arc V sang kết cục Rin thiệt mạng dưới tay phe cực đoan (chỉ xảy ra khi `SENTINEL_REFORM` *Thiếu* kèm giết Thane. Giấu tội mà không giết Thane khiến Rin bị thương nặng và biệt tích, theo bảng A mục 1.5 của hồ sơ `05`).
  - *Hệ quả Arc VII:* Orin chỉ còn đi tiếp vì Lyra và vì cộng đồng đang chờ hạ tầng bên ngoài; anh từ chối đứng chung chiến tuyến cá nhân với Kael. Ở Ending I, việc huy động các xưởng độc lập gặp sức cản lớn hơn; ở Ending II, Orin cắt đứt hoàn toàn và biến mất vào tầng dưới như hạt giống của một vòng đối kháng mới.

#### 5. Đoạn thoại mẫu giàu subtext (8 câu) `[ĐỀ XUẤT]`
*Bối cảnh: Arc II (`LABORA`), góc xưởng bảo trì sau khi cuộc đình công rơi vào bế tắc và Rin vừa rời đi. Orin đang dùng một tay kẹp tua-vít siết lại khớp cánh tay giả đã rơ; Kael đứng gần cửa, tay vẫn đặt hờ gần chốt khóa.*

> **ORIN:** “Anh đứng chắn cửa kiểu đó làm đám thợ nghĩ sắp có đội kiểm tra vào.”
>
> **KAEL:** *(rút tay khỏi chốt khóa, lùi nửa bước)* “Hành lang bên kia vừa có hai người của bảo hộ hợp đồng đi qua.”
>
> **ORIN:** “Quen mắt nhỉ. Đi đâu anh cũng đếm lối thoát trước khi nhìn mặt người trong phòng.”
>
> **KAEL:** “Còn anh thì cứ thấy ai cầm danh sách là coi như sắp mất thêm một cánh tay nữa.”
>
> **ORIN:** *(khựng tua-vít lại một nhịp, không ngẩng lên)* “Cái tua-vít này trượt ren thì cùng lắm rách da tôi. Chữ ký của anh trượt một dòng thì sao?”
>
> **KAEL:** “Thì có người chết ngoài cửa trạm y tế.”
>
> **ORIN:** *(siết nốt con ốc, tiếng kim loại khẽ kêu cạch)* “Thế nên mai trước mặt Rin, đừng nói câu anh làm để cứu hạ tầng. Đám thợ dưới này nghe câu đó đủ rồi.”
>
> **KAEL:** “Tôi không định nói câu đó.”

*Hàm ý (Subtext):* Orin không đòi Kael khóc lóc xin lỗi — anh đang thử xem Kael còn trốn sau lý lẽ "bảo vệ hệ thống" hay đã chịu đứng trần trụi dưới cái tên của chính mình. Việc Kael rút tay khỏi chốt cửa nhưng vẫn để lộ phản xạ cảnh giới cho thấy anh chưa thể xóa bản năng `SENTINEL` chỉ trong một đêm.

---

### 2.3. Cặp 3: Kael Ryn ↔ Seraphine Dune `[ĐỀ XUẤT MỞ RỘNG]`
*“Người đã từng tự tay khóa cửa đời người khác và người viết ra công thức xác định khi nào cánh cửa ấy bật đèn đỏ.”*

#### 1. Gốc rễ bất đồng giá trị & lịch sử
- **Nút thắt lịch sử:** Kael và Seraphine chưa từng gặp mặt trước Arc I, nhưng cuộc đời họ đã đan chặt qua cấu trúc quyền lực UTOPIA. Khi Kael đứng ngoài cửa khoang ngủ tầng Cấp 1 báo đỏ vì quá hạn mức ở `P01`, chính khung thuật toán **Hạn mức Tồn tại** cùng bản vá hàm phạt chéo `CAP-V2.4-CROSS` do Seraphine trực tiếp viết và ký nghiệm thu là thứ đã từ chối anh. Kael đại diện cho tầng thực thi mặt đất — nơi mọi sai số đều có mùi máu và tên người; Seraphine xuất thân từ tầng thiết kế tài chính tối cao (`AURUM`), quen nhìn sự sinh tồn của hàng triệu người như những dòng thanh khoản liên kết chặt chẽ.
- **Xung đột giá trị:** Kael đánh giá một quyết định bằng *con người cụ thể đang ngã gục ngay trước mặt mình* và sẵn sàng phá quy tắc khi thấy bất công hiển hiện. Seraphine lại tin vào *trách nhiệm thiết kế dài hạn*: theo cô, lòng trắc ẩn bốc đồng mà không tính toán chuỗi cung ứng ngày mai chỉ đổi một cái chết dễ thấy lấy mười cái chết âm thầm hơn ở khu phố kế bên.

#### 2. Lý do thực dụng giữ họ đi cùng nhau
- Ở Arc I (`D04`), Kael cần năng lực đọc dòng phí và cấu trúc hợp đồng của Seraphine (qua kênh liên lạc từ xa thuộc mạng kiểm toán độc lập — nơi cô chủ động bắt máy khi nhận ra mẫu khấu trừ trùng dấu với vụ đồng nghiệp cũ `Milo Krenn [ĐỀ XUẤT]`) để lần ra đường dây nối hóa đơn ghép tim `VITA` sang khấu trừ lương `LABORA`. Không có cô, Kael chỉ nhìn thấy từng vụ án rời rạc.
- Ngược lại, Seraphine biết cha mình — Darius Dune — kiểm soát toàn bộ sổ cái trên mạng `AURUM`. Cô cần một người có bản lĩnh thực địa như Kael đi thu giữ bản gốc vật lý (hóa đơn, nhật ký kho, bằng chứng dòng tiền chảy vào chiến dịch `SENTINEL`) ngoài tầm tay kiểm duyệt của cha cô.

#### 3. Đường cong leo thang qua Arc I → VII
- **Arc I (`VITA` — Điều tra):** Chỉ tương tác qua kênh liên lạc từ xa (`D04`). Giọng nói bình tĩnh, chuẩn xác về kỹ thuật thanh toán của Seraphine khiến Kael thấy hữu dụng nhưng lạnh lẽo — giống giọng các nhà phân tích từng viết báo cáo Đêm 47.
- **Arc II (`LABORA` — Thương lượng · cách Arc I ~3–4 tuần):** Seraphine tiếp tục **hỗ trợ phân tích sơ đồ dòng nợ từ xa ngoài đội hình chiến đấu**, đối chiếu khoản khấu trừ `VITA`–`LABORA`. Khi cô khuyên qua liên lạc không nên hủy ngang toàn bộ hợp đồng khấu trừ vì nhà máy sẽ đóng băng quỹ lương tuần sau (đe dọa những công nhân như Lena), Kael lần đầu chất vấn xem cô đứng về phía người lao động hay đứng về phía sổ cái của cha mình.
- **Arc III (`DOMUS` — Sinh tồn · cách Arc II ~4–6 tuần):** Xung đột thực chất nổi lên rõ rệt khi **Seraphine lần đầu hiện diện thực địa tại Khu 7 vào cuối Arc III** (theo cầu nối thực địa từ tuyến hàng bị kẹt thanh toán của Marcus). Nếu nhóm đã mượn mã căn hộ trống để đếm Người Không Tồn Tại ở tầng hầm (`A04`), cô chỉ phát hiện vết lệch trên tờ kiểm kê khi việc đã rồi (`D04`) và cảnh báo thẳng: lệch số liệu phân phối đột ngột không chỉ là vi phạm luật Mara Quell, mà có thể kéo đứt tuyến cung ứng sang hai khu phố lân cận. Kael đáp rằng nếu hôm đó đứng chờ kiểm toán thì người dưới hầm đã chết trước. Nếu nhóm không mượn mã, hai người bất đồng về việc gửi bản đối chiếu tải lạnh ra ngoài.
- **Arc IV (`AURUM` — Đấu trí tài chính · cách Arc III ~2–3 tuần, tổng ~3–4 tháng):** **Seraphine chính thức gia nhập đầy đủ đội hình chiến đấu từ Arc IV** — tâm điểm của cặp đôi này. Kael đứng cạnh Seraphine khi cô đối mặt cha mình (Darius Dune) và câu hỏi sắc lạnh của ông: *"Nếu con xóa các nghĩa vụ ngay đêm nay, ai sẽ xác nhận các xe lương thực được trả tiền ngày mai?"* Quyết định cuối của Kael tại `AURUM` — chọn xóa nợ đột ngột, duy trì nợ, hay xây dựng kênh thanh toán thay thế (`CLEARING_BRIDGE`) — trở thành thước đo sống còn đối với chính số phận của Seraphine.
- **Arc V (`SENTINEL` — Xét xử):** Nếu Seraphine còn sống và đồng hành, cô là người nhìn rõ nhất sự giống nhau đáng sợ giữa Kael và cha cô: cả hai đều bị ám ảnh bởi cái giá của sự hỗn loạn. Khi sự thật Lệnh 7 và Đêm 47 được phơi bày trước Thane, Seraphine không sốc như người ngoài — cô hiểu quá rõ một hệ thống đẩy người bên trong tới chữ ký đó như thế nào, và chính sự "hiểu" ấy lại làm Kael rợn người. *(Nếu Seraphine đã chết hoặc rời nhóm ở Arc IV, **cuốn sổ tính bìa xám bằng giấy thật** chứa bản trích Sổ cái Ẩn vẫn được chuyển giao qua **Marcus** cho Kael và Lyra để không đứt mạch chứng cứ Lệnh 7 sang Arc V.)*
- **Arc VI (`MNEMOS` — Tranh luận bản sắc):** Khi nhóm chứng kiến ranh giới giữa bản sắc và ký ức trong trạm `MNEMOS`, Seraphine (nếu còn đồng hành) đứng về phía bảo vệ các cơ chế ràng buộc pháp lý – vật lý chống lạm dụng `DREAM`, đối chiếu thẳng với nỗi hoài nghi của Kael về việc liệu luật lệ còn đủ sức kiềm chế Core hay không.
- **Arc VII (`Thành phố Trung tâm` — Hội đồng & Core):** Seraphine là gương soi lớn nhất cho **Ending II**: cô hiểu luật biểu quyết `4/6 – 5/6 – 6/6` và điều lệ Phó Chủ tịch dự khuyết ký quỹ mã xác thực của Hội đồng hơn bất kỳ ai trong nhóm. Cô cũng là người nhìn thấu sớm nhất nếu Kael bắt đầu tự thuyết phục mình rằng ngồi vào ghế giám sát Core là cách duy nhất tránh thảm họa.

#### 4. Khoảnh khắc đối chất đỉnh điểm & Hai kịch bản hệ quả `[ĐỀ XUẤT]`
- **Đỉnh điểm:** **Arc IV (`AURUM`)**, ngay sau khi tài khoản cửa hàng của Marcus bị khóa giữa lúc giao hàng cho Khu 7 và Seraphine đưa bản chứng cứ có thể hạ bệ cha mình — đồng thời xóa sạch toàn bộ địa vị và mạng lưới bảo vệ của chính cô — ra bàn đối chiếu cùng Kael.
- **Nhánh A — Tin cậy có điều kiện (Đồng minh kiến thiết thực tế):**
  - *Điều kiện hành vi:* Kael chuẩn bị kênh thanh toán đối ứng `CLEARING_BRIDGE` đạt mức *đủ cục bộ* hoặc *bền vững* (ở Đường 3 — chuyển tiếp có trụ đỡ, hoặc thậm chí ở Đường 1 — xóa nợ diện rộng nếu `CLEARING_BRIDGE` đã đạt *Bền vững* đủ gánh 72 giờ chuyển mạch), và tôn trọng quyết định tự tay đối mặt cha của Seraphine.
  - *Hệ quả Arc VII:* **Seraphine sống sót**, chấp nhận mất toàn bộ đặc quyền họ Dune và ở lại nhóm với vai trò trụ cột tái thiết. Ở Ending I, cô giúp giữ liên minh sổ đối ứng tối thiểu khi tháo mạng vật lý; ở Ending II, nếu Kael chọn thỏa thuận `6/6` và nhận vai giám sát, cô ở lại phản biện nội bộ nhưng cảnh báo thẳng rằng anh đang lặp lại con đường của Darius và Thane.
- **Nhánh B — Rạn nứt không hàn gắn (Rời nhóm hoặc cái chết mang tính nhân quả):**
  - *Điều kiện hành vi:* Kael áp đặt phương án cực đoan thiếu chuẩn bị (`CLEARING_BRIDGE` ở mức *thiếu*): (i) chọn xóa nợ toàn bộ bất chấp cảnh báo khiến kinh tế sụp đổ dây chuyền trong 72 giờ, bùng phát bạo loạn cướp kho nơi Seraphine bị kẹt và thiệt mạng; hoặc (ii) chọn duy trì cấu trúc nợ để mua ổn định tức thời khi nhóm thiếu đối trọng bảo vệ, khiến Seraphine vỡ mộng, tách khỏi nhóm quay lại đơn độc lần theo dòng tiền mật từ Sổ cái Ẩn nối sang **Lệnh 7** rồi bị phe cực đoan trong `SENTINEL` vây bắt và thủ tiêu trong đêm. *(Khi xóa nợ với `CLEARING_BRIDGE` Đủ cục bộ, Seraphine sống. Cô ở lại trong rạn nứt nếu Kael nhận phần việc tái thiết, rời đội nếu anh từ chối. Khi duy trì nợ mà còn kênh bảo vệ, cô rời tuyến đầu để tự xử lý thanh khoản khu thương mại.)*
  - *Hệ quả Arc VII:* Sự vắng mặt (rời nhóm hoặc cái chết) của Seraphine không làm đứt mạch dữ liệu sang Arc V nhờ **cuốn sổ tính bìa xám** gửi lại qua **Marcus**, nhưng để lại vết sẹo nhân quả nặng nề đè lên cả phần còn lại: nhóm mất trụ cột đối soát ở Arc V–VII (cái giá vật chất của Ending I cao hơn rõ rệt), đồng thời đẩy thẳng biến số mất Seraphine vào đầu vào `LYRA_BOUNDARY_STANCE` và khoét sâu xung đột giữa Kael với Orin cùng Lyra.

#### 5. Đoạn thoại mẫu giàu subtext (8 câu) `[ĐỀ XUẤT]`
*Bối cảnh: Arc IV (`AURUM`), con hẻm hậu cần phía sau cửa hàng Marcus. Màn hình thiết bị đầu cuối nhấp nháy thông báo treo thanh khoản; bên cạnh là hai thùng hàng lương thực cho Khu 7 chưa thể xuất kho vì mã xác thực bị đóng băng.*

> **KAEL:** “Bản công thức của cô vừa khóa cửa kho lương thực cho ba trăm hộ.”
>
> **SERAPHINE:** “Nó khóa một tài khoản quá ngưỡng bảo lãnh. Nếu tôi tắt nó đêm nay mà không có kênh đối ứng, ngày mai bảy kho khác sẽ ngừng nhận hàng vì không ai trả tiền xe.”
>
> **KAEL:** “Vậy cô muốn tôi đứng đây giải thích chuyện xe hàng với đám người đang chờ dưới tầng hầm?”
>
> **SERAPHINE:** *(khóa màn hình thiết bị, ngón tay siết chặt mép máy)* “Tôi muốn anh ngừng nghĩ rằng cứ phá được một cánh cửa là cứu được người phía sau.”
>
> **KAEL:** “Tôi từng giữ cửa đóng đúng quy trình một lần rồi. Bảy năm trước.”
>
> **SERAPHINE:** “...Và giờ anh định trả món nợ đó bằng sinh mạng của cả khu chợ này sao?”
>
> **KAEL:** “Không. Tôi muốn cô mở sổ cái của cha cô để chúng ta không phải chọn giữa hai kiểu chết đói.”
>
> **SERAPHINE:** “Nếu tôi đưa bản gốc cho anh, sáng mai chính tên tôi cũng sẽ chuyển đỏ. Anh có chắc tay anh còn giữ nổi thứ anh sắp mở ra không?”

*Hàm ý (Subtext):* Cả hai đang đánh vào đúng vết thương của nhau mà không dùng từ "tội lỗi": Kael buộc Seraphine phải nhìn thấy con người phía sau công thức của cô, còn Seraphine phơi bày sự thật mà Kael sợ nhất — rằng anh đang cố chuộc tội Đêm 47 bằng những cú phá vỡ liều lĩnh không tính đường lui.

---

### 2.4. Cặp 4: Lyra Voss ↔ Orin Kade `[ĐỀ XUẤT MỞ RỘNG]`
*“Kỹ thuật viên đọc sai lệch của một ký ức và người thợ chỉ tin những gì nắm được trong một bàn tay còn lại.”*

#### 1. Gốc rễ bất đồng giá trị & lịch sử
- **Nút thắt lịch sử:** Khác với ba cặp có liên đới tội lỗi trực tiếp, căng thẳng giữa Lyra và Orin nảy sinh từ **hố sâu giai cấp và thế giới quan nghề nghiệp**. Orin sống bằng vật thể có khối lượng, mùi dầu máy và cơn đau thể xác thật — từ sàn xưởng `LABORA`, sàn đấu cho đến kho phụ tùng chợ đen. Lyra lớn lên trong gia đình học thuật của Dr. Voss và làm việc trong phòng sạch `MNEMOS`, nơi mọi khủng hoảng được ghi nhận qua nhật ký lâm sàng, dấu thời gian và sai lệch dữ liệu ký ức.
- **Xung đột giá trị:** Orin nhìn mọi cuộc tranh luận về "bản sắc", "ký ức" hay "đồng thuận dữ liệu" lúc đầu như thứ xa xỉ của tầng trên — khi người công nhân còn chưa giữ nổi khớp tay giả và bữa tối cho con. Lyra lại thấy nỗi lo đáng sợ nhất đang bò vào chính tầng lớp của Orin mà anh bỏ qua: nếu một gói tối ưu cảm xúc làm người công nhân *không còn thấy giận* trước bất công, họ sẽ tự nguyện làm việc đến kiệt sức mà chẳng cần ai chĩa súng.

#### 2. Lý do thực dụng giữ họ đi cùng nhau
- Ở Arc I (`B03`, `B04`) và Arc II (`LABORA`), Orin nhận ra phần cứng tốt đến đâu cũng vô dụng nếu firmware bên trong cài khóa từ xa hoặc nhật ký hiệu chuẩn bị tráo dấu thời gian — anh cần mắt đọc dữ liệu của Lyra để không vô tình lắp đồ lỗi giết chết người bệnh hay đồng nghiệp.
- Ở chiều ngược lại, Lyra cần đôi tay cơ khí của Orin để hiểu **mặt vật lý của hạ tầng `DREAM` và mạng lưới tập đoàn**: một trạm đồng bộ không thể chạy bằng phép thuật — nó cần nguồn điện, cần làm mát và có chốt cách ly vật lý. Chính sự am hiểu hạ tầng thực tế của Orin giúp Lyra nhiều lần kiểm chứng giới hạn thật của hệ thống thay vì rơi vào hoang mang trừu tượng.

#### 3. Đường cong leo thang qua Arc I → VII
- **Arc I (`VITA` — Điều tra):** Gặp nhau thoáng qua trên tuyến kho phụ tùng (B03) và hành lang kỹ thuật (C02–C04). Orin thấy Lyra quá lạnh và hay hỏi những câu kỳ lạ về cảm xúc bệnh nhân sau trị liệu `DREAM`; Lyra thấy Orin thô ráp nhưng ngạc nhiên vì sự cẩn trọng của anh khi hiệu chuẩn thiết bị y tế cho Nia.
- **Arc II (`LABORA` — Thương lượng · cách Arc I ~3–4 tuần):** Xung đột bộc lộ rõ. Khi Lyra phỏng vấn và ghi chép một công nhân sử dụng gói tối ưu cảm xúc (vận hành qua băng thông điều tiết hóa sinh bề mặt của `Seed`, không cần ghế `DREAM` và không tự trích xuất ý thức) nói *"Tôi không còn giận nữa. Tôi chỉ... làm việc"*, Orin nổi nóng cho rằng cô đang nhìn thợ xưởng như vật mẫu phòng thí nghiệm `MNEMOS`. Lyra không lùi bước: cô chỉ thẳng rằng chính nỗi giận dữ Orin đang mang mới là dấu hiệu anh còn thuộc về chính mình.
- **Arc III (`DOMUS` — Sinh tồn · cách Arc II ~4–6 tuần):** Khoảnh khắc bắt đầu hiểu nhau. Giữa đám đông `DOMUS` bình tĩnh đồng nhất bất thường khi nghe thông báo khẩn cấp (hiệu ứng điều tiết bề mặt qua `Seed`), chính Orin là người nhận ra trước sự rợn người trên nét mặt cư dân — *"họ đứng như đang chờ lệnh bấm giờ ca đêm"* — và quay sang gật đầu với bản ghi chép của Lyra.
- **Arc IV (`AURUM` — Đấu trí tài chính · cách Arc III ~2–3 tuần):** Cả hai đứng chung vai trò "người nhắc mặt đất" khi Kael và Seraphine lao vào trận đấu trí tài chính. Orin giữ đường thoát vật lý khi Lyra đối chiếu các mẫu giao dịch từ các **buồng kín cục bộ dùng phần cứng `DREAM` tuồn lậu (giới hạn 20 phút)** trên chợ đen.
- **Arc V (`SENTINEL` — Xét xử):** Khi Lyra dần khép vòng xác minh Hồ sơ Voss và bắt đầu thu mình, Orin — kẻ từng quen đọc cơn giận kìm nén trên sàn Đấu Trường — nhận ra cô đang chuẩn bị "tung đòn" lên Kael trước cả Kael. Anh không xen vào để bảo vệ Kael, chỉ cảnh báo Lyra đừng tự biến mình thành người đánh cược cả nhóm vì một cú trả đũa.
- **Arc VI (`MNEMOS` — Tranh luận bản sắc):** Đỉnh điểm gắn kết hay đứt gãy của cặp này. Kể cả khi Kael–Lyra vừa rạn nứt dữ dội vì Hồ sơ Voss, Orin là trục thực dụng giữ cả nhóm cùng bước vào `MNEMOS` (chỉ Lyra khóa được trạm `DREAM`, nhưng không ai tự vượt nổi phòng sạch một mình). Trước trạm cách ly vật lý của `DREAM` nơi ý thức Dr. Voss tồn tại trong `Consciousness Matrix` (trong khi cơ thể sinh học ông còn sống trong buồng hôn mê bảo tồn), Orin là người trực tiếp đứng canh chốt ngắt điện và van làm mát (tôn trọng 3 giới hạn kỹ thuật cứng của `DREAM`). Khi Lyra choáng váng trước câu hỏi *"liệu người cha không còn đau đớn đó có còn là cha mình không?"*, chính góc nhìn mộc mạc về vết sẹo và nỗi đau thật của Orin trở thành mỏ neo giữ cô lại mặt đất.
- **Arc VII (`Thành phố Trung tâm` — Hội đồng & Core):** Trước cám dỗ xóa bỏ chia cách của `UTOPIA Core` (Ending III), giọng nói của Orin đại diện cho phía đối lập mạnh nhất với Core: *nỗi đau có nặng thật, nhưng nó là bằng chứng bàn tay này vẫn là của tôi.*

#### 4. Khoảnh khắc đối chất đỉnh điểm & Hai kịch bản hệ quả `[ĐỀ XUẤT]`
- **Đỉnh điểm:** **Arc II (`LABORA`)** (tranh cãi về gói tối ưu cảm xúc và ranh giới phòng thí nghiệm) nối tiếp sang **Arc VI (`MNEMOS`)** ngay bên ngoài cửa thép cách ly của trạm `DREAM`, khi Orin đặt tay lên cầu dao vật lý và hỏi Lyra xem cô muốn gọi người cha tỉnh lại trong thân thể suy yếu với đủ nỗi đau thật hay muốn giữ lại một phiên bản không còn biết đau.
- **Nhánh A — Tin cậy có điều kiện (Mỏ neo thực tại của nhau):**
  - *Điều kiện hành vi:* Qua Arc II–III, nhóm bảo vệ quyền biết sự thật của công nhân thay vì coi họ là số liệu (`LABOR_AUTONOMY` tích cực), đồng thời kiểm chứng nghiêm túc các triệu chứng điều tiết cảm xúc sớm mà không coi nhẹ đời sống vật chất của họ.
  - *Hệ quả Arc VII:* Orin củng cố mạnh `LYRA_BOUNDARY_STANCE` về mức *Giữ ranh giới* — Lyra nhớ tới những con người thô ráp nhưng thật như Orin và chấp nhận sự bất hoàn hảo của thế giới chia cách. Ở Ending I, Lyra phối hợp nhịp nhàng với Orin khi tháo mạng vật lý để không đánh sập các trạm y tế độc lập và (nếu `DREAM_SAFEGUARD` *Bền vững*) tách nguồn cục bộ bảo toàn `Matrix`.
- **Nhánh B — Rạn nứt không hàn gắn (Khoảng cách phòng sạch và tầng hầm):**
  - *Điều kiện hành vi:* Lyra liên tục giữ bí mật dữ liệu vì mất niềm tin (đặc biệt sau khi phát hiện Hồ sơ Voss mà Kael che giấu), hoặc nhóm coi nhẹ tổn thất của công nhân `LABORA` và cư dân `DOMUS` để chạy theo mục tiêu điều tra lớn.
  - *Hệ quả Arc VII:* Orin xem Lyra không khác gì các chuyên gia `MNEMOS` đứng ngoài cơn đau thật của người lao động; Lyra lại nhìn thấy ở sự khép kín của Orin đúng bức tường chia cách không thể vượt qua giữa người với người — kéo `LYRA_BOUNDARY_STANCE` sang *Dao động / Nghiêng về tháo khóa* ở Arc VII.

#### 5. Đoạn thoại mẫu giàu subtext (8 câu) `[ĐỀ XUẤT]`
*Bối cảnh: Arc II (`LABORA`), cuối ca đêm gần trạm phát gói tối ưu cảm xúc. Trên thùng sắt đặt một mô-đun điều tiết đã dùng hết vỏ nhựa còn ấm và chiếc mỏ-lết dính dầu máy của Orin.*

> **ORIN:** “Cô ghi xong chưa? Đứng sát băng chuyền kiểu đó làm họ tưởng bộ phận kiểm định tới cắt thưởng.”
>
> **LYRA:** “Anh ta vừa làm rách ngón tay ở máy dập mà không hề chửi một câu nào.”
>
> **ORIN:** “Chửi để bị trừ ca à? Dưới này ai cũng học cách nuốt giận trước khi học cầm mỏ-lết.”
>
> **LYRA:** *(cầm vỏ mô-đun rỗng lên, xoay phần mã lô hướng về phía anh)* “Nuốt giận thì nhịp tim tăng. Nhịp tim anh ta đứng phẳng suốt hai mươi phút.”
>
> **ORIN:** *(im một giây, nhìn sang dãy công nhân đang xếp hàng đều tăm tắp)* “Cái gói đó giúp họ ngủ được bốn tiếng thay vì thức trắng vì đau khớp. Cô định lấy nó khỏi tay họ rồi đưa cho họ cái gì?”
>
> **LYRA:** “Tôi không có thuốc giảm đau cho họ. Tôi chỉ biết thứ đang tắt đi trong đầu họ không chỉ là cơn đau khớp.”
>
> **ORIN:** *(gõ nhẹ cán mỏ-lết xuống mặt thùng sắt)* “Vậy trước khi cắt cái gì của họ, cô học cách sửa cho xong cái máy dập rò dầu kia đã.”
>
> **LYRA:** “...Chỉ cho tôi chỗ ngắt nguồn của nó.”

*Hàm ý (Subtext):* Orin phòng thủ không phải vì anh ưa công nghệ của `LABORA`, mà vì anh ghét những người tầng trên chỉ ra vấn đề rồi bỏ mặc người dưới gánh hậu quả. Câu cuối của Lyra không tranh cãi thêm bằng lý thuyết mà bước thẳng sang thế giới vật lý của Orin — bước chuyển đầu tiên từ nghi kỵ sang hợp tác thực chất.

---

### 2.5. Cặp 5: Lyra Voss ↔ Seraphine Dune `[ĐỀ XUẤT MỞ RỘNG]`
*“Hai người con gái đều lớn lên dưới bóng của những người cha kiến tạo UTOPIA — một người tìm dấu tích cha trong ký ức, một người phải tự tay phá vỡ di sản cha đang cầm trên tay.”*

#### 1. Gốc rễ bất đồng giá trị & lịch sử
- **Nút thắt lịch sử:** Lyra và Seraphine có nhiều điểm tương đồng đến mức soi rõ phần tối của nhau. Cả hai đều từng là chuyên gia xuất sắc bên trong hai trụ cột quyền lực của UTOPIA (`MNEMOS` và `AURUM`), đều từng tin rằng năng lực kỹ thuật của mình làm thế giới vận hành tốt hơn, và đều phải đối diện với người cha gắn sâu vào kiến trúc hệ thống — **Dr. Voss** (cơ thể sinh học còn sống trong buồng hôn mê bảo tồn tại `MNEMOS`, ý thức trong `Consciousness Matrix`, bị lạm dụng công trình `DREAM` vượt xa sự đồng thuận liên kết hạn chế của ông) và **Darius Dune** (Chủ tịch `AURUM`, tỉnh táo bảo vệ trật tự nợ để giữ thanh khoản toàn xã hội).
- **Xung đột giá trị:** Seraphine quen đo mọi lựa chọn bằng **chi phí cơ hội hữu hình**: *công bố sự thật này cứu được bao nhiêu người và làm đứt chén cơm của bao nhiêu người?* Lyra lại mang vết bỏng từ ngành ký ức: *một khi chấp nhận đánh đổi sự thật và quyền đồng thuận lấy hiệu quả ổn định, ta đang mở đúng cánh cửa mà `MNEMOS` và `UTOPIA Core` dùng để tước bỏ con người.*

#### 2. Lý do thực dụng giữ họ đi cùng nhau
- Mọi sự che giấu liên tập đoàn ở UTOPIA luôn để lại **hai đường dấu vết bổ khuyết nhau**: dấu dữ liệu lâm sàng/ký ức mà chỉ Lyra lần được và dấu thanh khoản/bảo lãnh tài chính mà chỉ Seraphine giải mã được. Từ bảng thống kê loại tên bệnh nhân không đủ tiền tái khám ở `VITA` (`B01`), hợp đồng khấu trừ `LABORA` (`D04`), cho đến các **buồng kín cục bộ dùng phần cứng `DREAM` tuồn lậu** rao bán "trải nghiệm đồng bộ" ở `AURUM` (Arc IV) và kinh phí niêm phong quanh Hồ sơ Voss, hai cô gái không thể ghép đủ bức tranh nếu thiếu nửa kia.

#### 3. Đường cong leo thang qua Arc I → VII
- **Arc I (`VITA` — Điều tra):** Chưa gặp trực tiếp; chỉ đối chiếu dữ liệu qua kênh liên lạc từ xa ở `D04`. Lyra tôn trọng tốc độ và độ sắc của Seraphine nhưng sớm cảm thấy lạnh người trước cách cô gọi sinh mạng bệnh nhân bằng thuật ngữ thanh toán.
- **Arc II–III (`LABORA` → `DOMUS`):** Ở Arc II, cả hai vẫn phối hợp qua kênh phân tích từ xa (Seraphine chưa vào đội chiến đấu); tới **cuối Arc III**, khi Seraphine xuống thực địa Khu 7, hai người lần đầu mặt đối mặt và lập tức va chạm về giới hạn công bố: Seraphine muốn kiểm soát thời điểm tung bằng chứng để tránh hoảng loạn dây chuyền; Lyra nghi ngờ mọi lý do "chưa phải lúc công bố" vì đó chính là cái cớ đã chôn vùi Hồ sơ Voss suốt bốn năm.
- **Arc IV (`AURUM` — Đấu trí tài chính):** Bước ngoặt kép khi Seraphine chính thức vào đội hình chiến đấu. Một mặt, chính Seraphine phát hiện dòng tiền chảy qua các **buồng kín cục bộ `DREAM` tuồn lậu (giới hạn 20 phút, làm mát cục bộ)** và bàn giao dữ liệu dòng tiền bảo mật giúp Lyra khớp **Mảnh 2 Hồ sơ Voss** (khoản phí niêm phong + ngày duyệt chi + mã đơn vị cũ của Kael) — đẩy quan hệ hai người tới mức thấu hiểu chuyên môn sâu sắc *(nếu Seraphine chết hoặc rời nhóm ở cuối Arc IV, dữ liệu này vẫn tới tay Lyra qua **cuốn sổ tính bìa xám bằng giấy thật** được **Marcus** gửi lại)*. Mặt khác, khi Seraphine đứng trước lựa chọn phản bội cha mình (Darius Dune), Lyra nhìn thấy tấm gương tương lai của chính mình ở Arc VI: *cắt bỏ niềm tin vào người cha mà mình từng kính trọng.*
- **Arc V (`SENTINEL` — Xét xử):** Nếu Seraphine còn sống và ở lại nhóm, cô là người duy nhất nhận ra sự thay đổi lạnh lẽo trong ánh mắt Lyra trước cả khi Lyra đối chất Kael về Hồ sơ Voss — bởi Seraphine hiểu cảm giác vừa phát hiện người mình tin tưởng nhất từng ký tên lên nỗi đau của mình.
- **Arc VI (`MNEMOS` — Tranh luận bản sắc):** Nếu Seraphine đi tới đây cùng nhóm, cô chứng kiến Lyra đối mặt Dr. Voss trong `Consciousness Matrix`. Hai cô gái đổi vị trí cho nhau: ở Arc IV, Lyra từng hỏi Seraphine sao còn chần chừ trước cha mình; giờ ở Arc VI, Seraphine lặng lẽ đứng ngoài cửa cách ly vật lý và nhắc Lyra rằng ngay cả khi một người cha sai hay chọn ở lại, con gái ông vẫn có quyền bước tiếp mà không mang trọn di sản của ông.
- **Arc VII (`Thành phố Trung tâm` — Hội đồng & Core):** Hai trí tuệ kỹ trị của nhóm đứng trước ba ngã rẽ tối hậu. Seraphine nhìn rõ cái giá hạ tầng của Ending I và cơ chế thỏa thuận `6/6` của Ending II; Lyra nhìn rõ cái giá bản sắc của Ending III. Cuộc đối thoại giữa hai người trước ngưỡng Core là tiếng chuông phản biện sắc nhất giúp người chơi nhìn trọn cả ba bi kịch.

#### 4. Khoảnh khắc đối chất đỉnh điểm & Hai kịch bản hệ quả `[ĐỀ XUẤT]`
- **Đỉnh điểm:** **Arc IV (`AURUM`)**, khi hai người cùng nắm trong tay chứng cứ dòng tiền chảy qua các buồng kín chợ đen `DREAM` nối sang dữ liệu `MNEMOS`–`SENTINEL` và tranh luận gay gắt việc công bố ngay (nguy cơ làm sụp niềm tin chuỗi cung ứng) hay giữ lại làm đòn bẩy ép Darius/Hội đồng.
- **Nhánh A — Tin cậy có điều kiện (Hai người con gái tự tháo bóng cha mình):**
  - *Điều kiện hành vi:* Seraphine sống sót và chọn minh bạch bằng chứng ở Arc IV với phương án chuyển tiếp `CLEARING_BRIDGE` đủ vững; Lyra chia sẻ dữ liệu kiểm chứng về `DREAM` với Seraphine thay vì giấu kín.
  - *Hệ quả Arc VII:* Tại Arc VI–VII, sự hiện diện của Seraphine — người đã dám đánh mất tất cả tài sản và địa vị để giữ quyền chọn của bản thân thay vì chạy trốn vào sự an toàn của cha — trở thành lực cản mạnh mẽ củng cố `LYRA_BOUNDARY_STANCE` về mức *Giữ ranh giới*, đồng thời giúp hai người thiết kế phương án giảm sốc tốt nhất trong điều kiện thực tế cho Ending I hoặc kiểm soát điều khoản minh bạch ở Ending II.
- **Nhánh B — Rạn nứt không hàn gắn (Hoặc dư chấn từ cái chết/sự rời đi của Seraphine):**
  - *Điều kiện hành vi:* Hai người bất đồng không thể hóa giải về việc giữ hay tung dữ liệu ở Arc IV, hoặc Seraphine rời nhóm/thiệt mạng do lựa chọn cực đoan của Kael tại `AURUM`.
  - *Hệ quả Arc VII:* Nếu Seraphine rời đi vì thất vọng, Lyra mất đi người phản biện ngang tầm trí tuệ duy nhất trong nhóm; nếu Seraphine thiệt mạng trong bạo loạn xóa nợ hay bị phe cực đoan `SENTINEL` thủ tiêu khi tách nhóm đơn độc điều tra dòng tiền mật Lệnh 7, biến số mất Seraphine tác động trực tiếp vào đầu vào `LYRA_BOUNDARY_STANCE`: cái chết của người phụ nữ từng muốn tính toán mọi rủi ro bằng lý trí khiến Lyra càng thêm hoài nghi khả năng sống sót của con người trong một thế giới rời rạc — đẩy cô tiến sát hơn về *Dao động / Nghiêng về tháo khóa* ở Arc VI–VII.

#### 5. Đoạn thoại mẫu giàu subtext (8 câu) `[ĐỀ XUẤT]`
*Bối cảnh: Arc IV (`AURUM`), căn phòng đối chiếu nhỏ sau giờ giới nghiêm. Trên bàn trải hai tờ bản in đặt sát nhau: bản sao kê dòng tiền của các buồng kín cục bộ "trải nghiệm đồng bộ" tuồn lậu ở `AURUM` và bản nhật ký dấu thời gian bị cắt của `MNEMOS`.*

> **SERAPHINE:** “Khoản chi bảo mật này chạy qua hai công ty vỏ bọc trước khi chạm tới kho lưu trữ của các cô. Nếu tung ra đêm nay, toàn bộ quỹ bảo lãnh y tế khu nam sẽ bị đóng băng để kiểm toán.”
>
> **LYRA:** “Giống như cách họ đóng băng hồ sơ cha tôi suốt bốn năm để 'tránh gây hoang mang'?”
>
> **SERAPHINE:** “Hồ sơ cha cô đã nằm yên trong kho lưu trữ bốn năm nay rồi. Còn người ở khu nam cần xe gạo chạy vào lúc năm giờ sáng.”
>
> **LYRA:** *(dừng tay, đặt thẳng tờ nhật ký `MNEMOS` lên trên bản sao kê của Seraphine)* “Cô nói chuyện nghe giống hệt Darius hơn cô tưởng đấy.”
>
> **SERAPHINE:** *(im lặng hai nhịp, không gạt tờ giấy ra)* “Ông ấy dạy tôi đếm người chết trước khi ký giấy. Chuyện đó không biến mất chỉ vì tôi bỏ ra khỏi tháp `AURUM`.”
>
> **LYRA:** “Còn cha tôi dạy tôi rằng bất kỳ chữ ký nào thiếu trang phụ lục đều là một lời nói dối.”
>
> **SERAPHINE:** “Vậy cho tôi tới sáng mai để chuyển xong tuyến thanh toán dự phòng. Rồi cô muốn gửi bản in đó đi đâu cũng được.”
>
> **LYRA:** “Tới năm giờ sáng. Quá một phút, tôi tự gửi bản sao của tôi.”

*Hàm ý (Subtext):* Hai người thực chất đang nói về nỗi sợ thừa kế sai lầm của cha mình. Lyra đánh vào nỗi sợ lớn nhất của Seraphine ("giống Darius"), và thay vì cãi lại, Seraphine thừa nhận nó một cách tỉnh táo — đổi lại một thỏa hiệp có hạn chót cụ thể thay vì lời hứa suông.

---

### 2.6. Cặp 6: Orin Kade ↔ Seraphine Dune
*“Cánh tay giả bị giữ làm con tin và bàn tay về sau siết chặt thêm cái khóa ấy.”*

#### 1. Gốc rễ bất đồng giá trị & lịch sử
- **Nút thắt lịch sử (Canon khóa):** Đây là đường đứt gãy giai cấp sắc nhọn nhất trong cả đội hình. Orin mất một cánh tay và bị đẩy vào vòng xoáy sinh tồn tàn nhẫn ở `LABORA` (từ dây chuyền lao động sang Đấu Trường rồi vận chuyển hàng nguy hiểm) vì đúng cơ chế **nợ – nâng cấp – khấu trừ lương tự động** nối từ `VITA` sang `LABORA` và `AURUM`. Seraphine không phải một người ngoài cuộc vô can: cô là con gái Chủ tịch `AURUM`, người, trên nền **Hạn mức Tồn tại** có sẵn, đã trực tiếp viết/ký nghiệm thu bản vá **hàm phạt chéo `CAP-V2.4-CROSS`** — công thức về sau siết thêm nhiều người lao động như Orin xuống bên dưới ranh giới tín dụng được phép sống bình thường.
- **Xung đột giá trị:** Orin tin vào **trách nhiệm cá nhân mang sức nặng thân xác**: ai làm hỏng thì tự chìa tay chịu đòn, không ẩn sau thuật ngữ "bảo đảm thanh toán". Seraphine tin vào **trách nhiệm thiết kế hệ thống**: xin lỗi bằng cảm xúc không nuôi sống nổi ai; cách duy nhất để trả nợ cho một công thức sai là xây ra một công thức thay thế chịu được tải thực tế.

#### 2. Lý do thực dụng giữ họ đi cùng nhau
- Orin có thể sửa khóa, giữ kho phụ tùng và tập hợp công nhân ngoài hệ thống, nhưng ngay cả các cửa hàng nhỏ như của Marcus hay xưởng độc lập ở `LABORA` vẫn cần dòng thanh toán tin cậy để mua nguyên liệu và lương thực — thiếu đầu óc tài chính của Seraphine, cộng đồng tự chủ của Orin sẽ chết ngạt trong vòng vài tuần.
- Seraphine có bản thiết kế cầu nối thanh toán thay thế (`CLEARING_BRIDGE`), nhưng với họ Dune gắn trên tên mình, không một công nhân hay tiểu thương tầng dưới nào dám đưa sổ sách cho cô nếu thiếu một người có uy tín thực địa như Orin đứng ra bảo đảm bằng chính công việc cụ thể.

#### 3. Đường cong leo thang qua Arc I → VII
- **Arc I (`VITA` — Điều tra):** Cú va chạm mở màn ở `D04`. Qua kênh liên lạc từ xa, khi thấy hóa đơn bảo trì `VITA` bị trừ thẳng khỏi lương công nhân `LABORA`, Seraphine gọi đó là *"cơ chế bảo đảm thanh toán"*; Orin cắt ngang bằng câu gọi thẳng bản chất: *"Tôi gọi nó là giữ một cánh tay làm con tin."* Một nhịp im lặng ngắn của Seraphine (*"...Đưa tôi mã hợp đồng"*) gieo mầm cho toàn bộ cung chuyển hóa giữa hai người.
- **Arc II (`LABORA` — Thương lượng · cách Arc I ~3–4 tuần):** Seraphine vẫn hỗ trợ phân tích hồ sơ đình công qua **kênh liên lạc từ xa** (chưa ra sàn xưởng trực tiếp). Chính qua cách cô đọc vanh vách các điều khoản khấu trừ và tỷ lệ phạt tự động không cần mở tài liệu tham khảo, Orin nhận ra cô không chỉ "hiểu" hệ thống nợ; cô từng **viết** nó.
- **Arc III (`DOMUS` — Sinh tồn · cuối Arc III, cách Arc II ~4–6 tuần):** **Cuối Arc III**, khi Seraphine lần đầu xuống thực địa Khu 7 theo cầu nối từ tuyến hàng bị đóng băng, cô bước vào tầng hầm của Người Không Tồn Tại và nhìn thấy mặt người thật của những dòng mã "không đủ hạn mức" cô từng tối ưu. Orin không giảng đạo cho cô — anh chỉ đưa cô bê một thùng nước sạch qua lối hầm thấp để cô tự nghe tiếng thở của những người sống ngoài bảng kê.
- **Arc IV (`AURUM` — Đấu trí tài chính · cách Arc III ~2–3 tuần):** Cao trào đối chất giữa hai người khi Seraphine chính thức vào đội chiến đấu. Sau khi Seraphine gặp chủ xưởng sửa máy lạnh nhỏ **Sora Lin** `[ĐỀ XUẤT]` — con nợ bị nghiền nát bởi chính hàm phạt chéo `CAP-V2.4-CROSS` do tay cô viết (bà hoàn toàn không biết cô là tác giả bản vá) — và đối đầu Darius, Orin đặt trước mặt cô câu hỏi xé toạc mọi khoảng cách đạo đức: *"Cô có biết cảm giác khi nhìn thấy tên mình trên một tờ giấy nói rằng cô không còn quyền sống không?"* Seraphine không chạy trốn câu hỏi đó — cô thừa nhận mình không biết, và chấp nhận để Orin chứng kiến lúc cô tự tay đốt sạch con đường quay về tháp `AURUM`.
- **Arc V (`SENTINEL` — Xét xử):** Nếu Seraphine còn sống và ở lại nhóm, sự kính trọng khó nhọc giữa hai người bắt đầu nảy mầm — không phải vì Orin xóa tội cho quá khứ của cô, mà vì anh thấy cô không còn dùng tiền hay danh phận họ Dune để né đòn nữa. Nếu Seraphine đã thiệt mạng hoặc rời nhóm ở Arc IV, Orin mang một khoảng lặng nặng nề khi cầm trên tay cuốn sổ tính bìa xám của cô do Marcus chuyển lại: anh không ngờ mình lại thấy trống vắng trước sự biến mất của người từng siết chặt thêm đúng cái khung đã lấy mất cánh tay anh.
- **Arc VI (`MNEMOS` — Tranh luận bản sắc):** Hai người từng ở hai cực giai cấp lại tìm thấy tiếng nói chung bất ngờ trước dự án của `MNEMOS`: cả hai đều từng bị chính "tài năng" và "khả năng chịu đòn" của mình biến thành công cụ của tập đoàn, nên cả hai đều phản đối việc đánh đổi con người thật lấy sự yên ổn vô trùng.
- **Arc VII (`Thành phố Trung tâm` — Hội đồng & Core):** Nếu cả hai cùng đi tới đích, liên minh thợ cơ khí – kiến trúc sư tài chính của Orin và Seraphine là minh chứng sống động nhất trong game rằng một nền văn minh hậu độc quyền có thể vận hành bằng thỏa thuận ngang hàng thay vì sự phụ thuộc tuyệt đối.

#### 4. Khoảnh khắc đối chất đỉnh điểm & Hai kịch bản hệ quả `[ĐỀ XUẤT]`
- **Đỉnh điểm:** **Arc IV (`AURUM`)**, ngay sau khi **Sora Lin** `[ĐỀ XUẤT]` rời đi mà không biết tác giả thuật toán là ai, Orin đối chất Seraphine bằng câu hỏi về tờ giấy tước quyền tồn tại — buộc cô lựa chọn giữa việc tiếp tục ẩn danh dưới vai "nhà cải cách an toàn" hay tự phơi bày vai trò tác giả bản vá khi mở kênh thay thế `CLEARING_BRIDGE`.
- **Nhánh A — Tin cậy có điều kiện (Liên minh hai bàn tay dựng lại mặt đất):**
  - *Điều kiện hành vi:* Seraphine công khai thừa nhận phần trách nhiệm thiết kế của mình (không núp bóng "chỉ sửa lỗi của cha"), cùng nhóm hoàn thiện `CLEARING_BRIDGE` đạt trạng thái *đủ cục bộ* hoặc *bền vững* để bảo vệ tiểu thương như Marcus và công nhân `LABORA` (cả Đường 3 lẫn Đường 1 khi `CLEARING_BRIDGE` *Bền vững*).
  - *Hệ quả Arc VII:* Orin không bao giờ nói câu "tôi tha thứ cho cô", nhưng anh bắt đầu trao cho cô danh sách thật của các xưởng độc lập và hợp tác xã dân sự — điều anh chưa từng giao cho bất kỳ ai mang họ tập đoàn. Ở Ending I, liên minh Orin–Seraphine giữ cho hệ thống phân phối và sửa chữa ngoài mạng (`CLEARING_BRIDGE` + `LABOR_AUTONOMY`) không sụp đổ hoàn toàn sau khi tháo mạng vật lý; ở Ending II, cả hai trở thành đối trọng dân sự nhắc Kael về giới hạn quyền lực.
- **Nhánh B — Rạn nứt không hàn gắn (Hố sâu giai cấp hóa thành vết sẹo vĩnh viễn):**
  - *Điều kiện hành vi:* Seraphine trốn tránh việc nhận trách nhiệm trước các nạn nhân nợ, hoặc lựa chọn của Kael tại Arc IV đẩy `CLEARING_BRIDGE` vào mức *thiếu* (hoặc duy trì nợ thiếu đối trọng bảo vệ) dẫn tới kết cục Seraphine rời nhóm hoặc thiệt mạng (trong bạo loạn xóa nợ thiếu cầu nối / bị phe cực đoan `SENTINEL` thủ tiêu khi tách nhóm đơn độc điều tra dòng tiền mật Lệnh 7).
  - *Hệ quả Arc VII:* Nếu Seraphine rời nhóm, Orin khóa chặt lòng tin với mọi nhân vật xuất thân tầng tinh hoa, bác bỏ thẳng thừng mọi thỏa thuận cải tổ từ trên xuống ở Hội đồng (phản đối gay gắt Ending II). Nếu Seraphine thiệt mạng trong hỗn loạn do nhóm không chuẩn bị kịp cầu nối, chính Orin cũng bị dội ngược nhận thức: cơn giận giai cấp một mình không đủ giữ cho người sống sót qua sáng hôm sau.

#### 5. Đoạn thoại mẫu giàu subtext (8 câu) `[ĐỀ XUẤT]`
*Bối cảnh: Arc IV (`AURUM`), phòng đối chiếu nhỏ sau khi chủ xưởng sửa máy lạnh nhỏ **Sora Lin** `[ĐỀ XUẤT]` vừa bước ra ngoài mà không biết Seraphine là tác giả bản vá cắt hạn mức. Trên bàn còn bỏ lại bản sao tờ thông báo đình chỉ in trên giấy nhiệt gấp làm tư, mực in đã nhòe ở nếp gấp.*

> **ORIN:** “Lúc bà ấy cảm ơn cô vì chịu đọc hộ tờ giấy, sao cô không nói ai viết cái công thức in trên đó?”
>
> **SERAPHINE:** “Nói ra có làm tài khoản nhập hàng của bà ấy mở lại sớm hơn một phút nào không?”
>
> **ORIN:** “Không. Nhưng ít nhất bà ấy không phải cúi đầu cảm ơn đúng người đã khóa cửa xưởng nhà mình.”
>
> **SERAPHINE:** *(đặt lòng bàn tay lên tờ giấy nhiệt, giữ phẳng nếp gấp)* “Tôi đang viết lại luồng thanh toán để tháng sau không còn ai nhận tờ giấy này nữa. Chuyện đó nặng hơn một lời thú tội.”
>
> **ORIN:** “Cô có biết cảm giác khi nhìn thấy tên mình trên một tờ giấy nói rằng mình không còn quyền sống không?”
>
> **SERAPHINE:** *(im lặng hồi lâu, nhìn sang cổ tay giả bằng kim loại của Orin rồi dời mắt xuống tờ giấy)* “...Không.”
>
> **ORIN:** “Tốt. Đừng bao giờ giả vờ là cô biết.”
>
> **SERAPHINE:** “Tôi không giả vờ. Nhưng ngày mai khi ra trước hội tiểu thương, tôi sẽ ký tên thật của mình vào bản giải trình lỗi công thức cũ — anh có đứng đó làm chứng không?”

*Hàm ý (Subtext):* Orin không muốn Seraphine khóc lóc ăn năn; anh buộc cô thừa nhận khoảng cách đạo đức không thể lấp bằng trí thông minh. Lời đề nghị ký tên thật của Seraphine là bước ngoặt lớn nhất của cô: lần đầu tiên cô chấp nhận đặt thân phận thật vào rủi ro thay vì đứng sau thuật toán.

---

## 3. Tác động Liên kết lên Hai Điểm Rẽ Cuối Game (Lyra & Seraphine) `[ĐỀ XUẤT]`

Để tránh phình biến trạng thái, tránh tước đoạt quyền người chơi (Player Agency) hoặc biến kết cục thành nút bấm độc đoán, 6 cặp xung đột trên hội tụ vào **8 Biến Trường tồn xuyên suốt game** (`MEDICAL_REDUNDANCY`, `CIVIL_MANDATE`, `RIN_RECORD`, `LABOR_AUTONOMY`, `FOOD_BUFFER`, `CLEARING_BRIDGE`, `SENTINEL_REFORM`, `DREAM_SAFEGUARD`) và quy tụ trực tiếp vào hai điểm rẽ then chốt của nửa sau trò chơi:

### 3.1. Cơ chế Nhân quả cho Quyết định Khóa Bảo vệ của Lyra (Ending III — Hợp nhất vào `LYRA_BOUNDARY_STANCE`)
Quyết định giữ hay tháo **Khóa Chống Nối Tầng** (*Unreset Relay Cascade*) của Lyra tại nút trung tâm ở Arc VII không tách rời thành một bộ điểm riêng, mà **3 trục quan hệ có Lyra cùng biến số mất/rời nhóm của Seraphine là đầu vào trực tiếp cấu thành trục tâm lý duy nhất `LYRA_BOUNDARY_STANCE`** (*Giữ ranh giới / Dao động / Nghiêng về tháo khóa*, đồng bộ tuyệt đối với `01_Ho_so_Kael_Lyra.md`):

| Trục quan hệ đầu vào | Nếu nghiêng về Tin cậy có điều kiện | Nếu nghiêng về Rạn nứt không hàn gắn |
|---|---|---|
| **Kael ↔ Lyra** | Kael thừa nhận tội thật, trao toàn quyền công bố Hồ sơ Voss ở Arc V→VI, tôn trọng sự bất định của Lyra trước Dr. Voss ở Arc VI | Kael né tránh trách nhiệm Đêm 47/Hồ sơ Voss, tự quyết thay người khác → Lyra tin rằng sự chia cách luôn dẫn tới che giấu và phản bội |
| **Lyra ↔ Orin** | Orin kéo Lyra về mỏ neo cơ thể và đời sống thật (nỗi đau là bằng chứng tự chủ) | Hai người lệch pha giữa phòng sạch và tầng hầm → Lyra mất niềm tin vào khả năng thấu hiểu giữa các giai cấp |
| **Lyra ↔ Seraphine** *(+ biến số mất/rời nhóm của Seraphine)* | Seraphine còn sống và dám tự bỏ di sản cha để giữ quyền chọn → củng cố lập trường bảo vệ bản sắc của Lyra | Seraphine rời đi hoặc thiệt mạng trong hỗn loạn thiếu cầu nối / bị thủ tiêu đơn độc → tác động trực tiếp vào `LYRA_BOUNDARY_STANCE`, củng cố nỗi sợ rằng thế giới rời rạc không thể tự cứu mình |

- **Luật Khóa Ending III thống nhất (khớp `01_Ho_so_Kael_Lyra.md`):**
  - Khi cả ba trục nghiêng về *Tin cậy có điều kiện* (kết hợp nền hạ tầng đủ vững từ 8 Biến Trường tồn), `LYRA_BOUNDARY_STANCE` chốt ở mức ***Giữ ranh giới***: Lyra kiên quyết giữ chặt Khóa Chống Nối Tầng, **khóa đường Ending III** *(trừ khi người chơi chủ động đi qua nhánh đối thoại buông xuôi cực đoan báo hiệu ở Arc VI và nhắc lại một lần trước Buồng Lõi, để thuyết phục cô rằng cả tháo mạng lẫn `6/6` đều vô vọng)*.
  - Khi từ hai trục trở lên rơi vào *Rạn nứt không hàn gắn* (hoặc mất Seraphine đi kèm biến hạ tầng *Thiếu*), `LYRA_BOUNDARY_STANCE` chuyển sang ***Dao động*** hoặc ***Nghiêng về tháo khóa***, mở nhánh xác quyết Ending III tại cao trào. Lúc này **người chơi vẫn giữ toàn quyền xác quyết cuối**: (i) đồng thuận cùng cô nhả Khóa Chống Nối Tầng (kích hoạt chiến dịch đồng bộ tự nguyện theo lượt kéo dài nhiều tháng), (ii) dùng bản ghi đồng thuận hạn chế của Dr. Voss thuyết phục cô dừng tay, hoặc (iii) tự tay sập cầu dao cách ly vật lý để bảo toàn Ending I/II với cái giá quan hệ Kael–Lyra rạn vỡ vĩnh viễn.

### 3.2. Dư chấn sau lựa chọn của Seraphine ở Arc IV

Tra [hồ sơ Orin và Seraphine, mục 5.2](./02_Ho_so_Orin_Seraphine.md) để xác định điều kiện, số phận và tác động lên từng cặp quan hệ. Bảng này cũng quy định cách chuyển cuốn sổ bìa xám cho Lyra và Kael khi Seraphine vắng mặt.

Khi viết cảnh tiếp theo, phân biệt việc rời đội chiến đấu với việc cắt liên lạc. Seraphine có thể tiếp tục phản biện từ bên ngoài nếu còn kênh đối thoại. Dùng cột cuối của bảng cùng ba trục ở mục 3.1 để xác định phản ứng của Lyra.

---

## 4. Nhịp Cảnh Đời thường Nội bộ Nhóm (Camp / Transit Beats) `[ĐỀ XUẤT]`

Mỗi Arc bố trí **một cảnh nghỉ ngắn không chiến đấu** (khoảng 2–4 phút chơi tương tác trên bản đồ HD-2D), vận hành theo nhịp **Sequel (`Reaction → Dilemma → Decision`)** nhằm xả áp sau cao trào chính trị/chiến đấu, nuôi dưỡng xung đột nội bộ nhóm qua vật dụng đời thường và đáp ứng quy chuẩn tối thiểu 2 cảnh đời thường mỗi Arc khi kết hợp với các cảnh NPC địa phương (như Nia muốn về trường, Orin sửa khóa ở Arc I).

### Beat 01 (Arc I — `VITA`): “Bản sao không có tên chị”
- **Vị trí:** Hành lang chờ khu phẫu thuật lúc gần sáng, sau cảnh gặp Rin (`B02`) và/hoặc sau trận Ysen Hale `[ĐỀ XUẤT 0.1]` (`C04`), trước khi rời sang `LABORA`.
- **Thành viên:** **Kael** & **Lyra** (khớp cấu hình Arc I; kèm chi tiết gián tiếp là tiếng chốt khóa hành lang Orin vừa sửa kêu êm và bản sao hóa đơn đầu tiên Seraphine vừa gửi qua kênh từ xa).
- **Vật dụng & HD-2D / Âm thanh:** Hai cốc nước lọc nguội từ máy rót công cộng; tờ bảng kê 47 cái tên nhàu mép của Mira (hoặc bản ghi chép tên Mira Ahn mà Kael tự viết lại lên mặt sau phiếu gửi đồ); tiếng nhịp máy theo dõi phòng bệnh xa xa đều đặn.
- **Nhịp Sequel:**
  - *Reaction:* Kael không uống nước mà gấp rồi mở mép tờ phiếu có tên Mira Ahn; Lyra nhận ra bàn tay anh hơi run lần đầu kể từ khi phá cổng bảo vệ — và nhớ lại thoáng khựng nửa giây kỳ lạ của Kael khi nghe họ "Voss" ở `P04`.
  - *Dilemma:* Lyra cân nhắc có nên hỏi thẳng về mã tham chiếu hồ sơ `SENTINEL` cô vừa thấy lướt qua ở `P04` hay chưa. Hỏi sớm có thể khiến Kael dựng tường phòng thủ ngay trước khi họ lần được dấu vết tiếp theo.
  - *Decision:* Lyra giữ lại mảnh mã tham chiếu cho riêng mình, chỉ đẩy cốc nước về phía Kael và hỏi xem ở `LABORA` anh định giải thích bản hóa đơn trừ lương như thế nào. Khoảng im lặng báo hiệu sự hợp tác có điều kiện chính thức bắt đầu.

### Beat 02 (Arc II — `LABORA` · cách Arc I ~3–4 tuần): “Khớp tay lạnh dầu”
- **Vị trí:** Xưởng bảo trì cơ khí đã tắt đèn dây chuyền cuối ca đêm, sau sự kiện Orin từ chối lãnh đạo cuộc nổi dậy và người thay thế (`Dren Kolar [ĐỀ XUẤT]`) thất bại.
- **Thành viên:** **Orin** & **Kael** (trọng tâm), **Lyra** ngồi ở bàn sắt góc phòng hiệu chỉnh máy đo nhịp tim/âm thanh thu được từ khu tối ưu cảm xúc (Seraphine vẫn chỉ hỗ trợ phân tích qua kênh liên lạc từ xa ở Arc II).
- **Vật dụng & HD-2D / Âm thanh:** Chậu dầu rửa khớp tay giả mùi hăng, giẻ lau dính mạt sắt, bóng đèn dây tóc vàng đong đưa tạo bóng dài trên sàn gạch dầu; tiếng máy dập từ phân xưởng bên kia vọng lại chậm rãi.
- **Nhịp Sequel:**
  - *Reaction:* Orin lau khớp tay đến khi lớp sơn xước lộ kim loại trắng, né ánh nhìn về phía bảng ca làm có tên người thay thế vừa bị bắt/thất bại.
  - *Dilemma:* Orin tự giằng co giữa hai nỗi sợ: đứng lên cầm đầu sẽ biến mình thành kẻ áp đặt giống quá khứ Đấu Trường, còn đứng ngoài thì nhìn người khác gánh họa thay.
  - *Decision:* Kael không khuyên Orin làm thủ lĩnh mà chỉ đưa anh một cuộn băng vải sạch và nhận trách nhiệm mang bản khai chứng cứ lên tuyến vận chuyển sang `DOMUS`. Orin lần đầu đồng ý đi cùng nhóm lâu dài — không phải dưới quyền Kael, mà để "tự mắt canh chừng xem anh làm gì tiếp theo".

### Beat 03 (Cuối Arc III — `DOMUS` · cách Arc II ~4–6 tuần): “Mười hai suất cơm thừa”
- **Vị trí:** Phòng máy bơm tầng hầm Khu 7 lúc khuya vào **cuối Arc III**, sau khi cơn đỉnh điểm bão lạnh và trận giữ kho lạnh với **Bram Tallow `[ĐỀ XUẤT]`** vừa lắng xuống (ngay sau khoảnh khắc vỡ im lặng của Kael nếu 12 cư dân thiệt mạng khi ưu tiên giữ kỹ sư Kai) và **Seraphine lần đầu xuống hiện diện thực địa tại Khu 7** nhờ cầu nối từ tuyến tiếp tế của Marcus.
- **Thành viên:** **Cả bốn người** (lần đầu bộ tứ cùng ngồi trực diện trong một căn phòng kín trước khi Seraphine chính thức vào đội chiến đấu ở Arc IV; trọng tâm là **Kael ↔ Seraphine** và **Lyra ↔ Orin**).
- **Vật dụng & HD-2D / Âm thanh:** Khay khẩu phần khô phát thừa được xếp gọn trên nắp thùng máy bơm còn rung nhẹ; bản in **nhật ký chuyển tải điện & làm mát ngầm `DOMUS`** tại trạm Khu 7; tiếng nước chảy trong đường ống cũ đan xen tiếng gió rít qua khe cửa hầm.
- **Nhịp Sequel:**
  - *Reaction:* Kael ngồi dựa tường, không ăn, không biện minh. Seraphine nhìn khay khẩu phần thừa rồi lặng lẽ đặt tay lên nắp thùng lạnh — lần đầu cô thấy con số phân bổ trong bảng tính có mùi hơi ẩm tầng hầm.
  - *Dilemma:* Nhóm đứng trước câu hỏi có nên tiếp tục phanh phui dòng tiền lên `AURUM` khi mỗi bước đi đều đang làm rung chuyển sự sống mong manh của dân cư như Khu 7 hay không.
  - *Decision:* Orin đẩy phần nước sang trước mặt Kael mà không nói lời an ủi sáo rỗng; Lyra ghim **Mảnh 1 Hồ sơ Voss** cô vừa tách được từ **nhật ký chuyển tải điện & làm mát ngầm `DOMUS`** (nhánh làm mát trích riêng 4 năm trước sang phân vùng biệt lập tại `MNEMOS` kèm lệnh phong tỏa mã đơn vị `SENTINEL`) vào sổ tay; Seraphine mở bản đồ chuỗi tín dụng `AURUM` đặt giữa sàn. Cả nhóm chốt mục tiêu truy thẳng nguồn khóa thanh khoản thay vì chỉ vá từng trạm nước.

### Beat 04 (Arc IV — `AURUM` · cách Arc III ~2–3 tuần, tổng Arc I → IV ~3–4 tháng): “Tờ biên lai phai mực”
- **Vị trí:** Kho hàng phía sau tiệm tạp hóa của Marcus lúc đêm khuya, sau khi cửa hàng bị khóa tài khoản và trước phiên đấu trí trực diện với Darius Dune.
- **Thành viên:** **Orin** & **Seraphine** (trọng tâm), **Kael** đứng gác ngoài cửa hông, **Lyra** kiểm tra bản sao giao dịch các **buồng kín cục bộ dùng phần cứng `DREAM` tuồn lậu** ở góc bàn.
- **Vật dụng & HD-2D / Âm thanh:** Cuộn biên lai giấy nhiệt in dòng thanh toán bị từ chối đã bắt đầu phai chữ dưới hơi ấm bóng đèn; chiếc ghế gỗ thấp khập khiễng; tiếng còi xe tải chở hàng dừng chờ ngoài cổng chợ đêm.
- **Nhịp Sequel:**
  - *Reaction:* Seraphine lần đầu tháo chiếc ghim cài áo mang ký hiệu tầng điều hành `AURUM` cất vào túi trong khi nhìn dãy thùng hàng không thể xuất của Marcus. Orin im lặng sửa lại chân ghế gỗ lung lay bằng miếng chêm sắt.
  - *Dilemma:* Seraphine đối mặt sự thật rằng phản bội cha đồng nghĩa đốt sạch lưới an toàn cuối cùng của chính mình và đẩy các tiểu thương vào giai đoạn chuyển tiếp đầy rủi ro nếu `CLEARING_BRIDGE` chưa đủ vững.
  - *Decision:* Orin đưa cho Seraphine tờ biên lai giấy nhiệt đã gấp gọn — *"cầm lấy để sáng mai gặp ông ta đừng quên chữ trên giấy này mờ nhanh hơn vết sẹo"*. Seraphine giữ tờ giấy trong túi áo và ấn định giờ mở sổ cái công khai.

### Beat 05 (Arc V — `SENTINEL`): “Bìa hồ sơ dưới mưa”
- **Vị trí:** Cầu thang thoát hiểm ẩm nước bên ngoài trung tâm lưu trữ `SENTINEL`, ngay sau phiên xét xử Thane Arkwright và hai chữ ký Đêm 47 / Lệnh 7 — làm cầu nối trực tiếp sang Arc VI (`MNEMOS`).
- **Thành viên:** **Kael** & **Lyra** (trọng tâm ở chiếu nghỉ trên); **Orin** (và **Seraphine**, nếu còn sống và ở lại nhóm) đứng gác tầng dưới, tôn trọng không gian đối chất riêng.
- **Vật dụng & HD-2D / Âm thanh:** Tập **Hồ sơ Voss** gốc lấy từ két của Thane, kẹp thêm bản in từ kho `SENTINEL` (**nhật ký mở/đóng tệp với độ trễ 14 phút lúc 03:58 → 04:12 sáng**) trong bìa nhựa chống thấm, ánh đèn hành lang màu trắng lạnh hắt qua màn mưa giống ánh đèn Đêm 47 nhưng ở vị thế đảo ngược; tiếng mưa gõ đều lên mái tôn lối thoát hiểm.
- **Nhịp Sequel:**
  - *Reaction:* Cơn căng thẳng sau cuộc đối đầu Thane vừa lắng xuống lập tức bị thay thế bằng sự tĩnh lặng sắc lạnh của Lyra khi cô rút ra hai mảnh đối chiếu từ Arc III–IV đặt cạnh bản cứng gốc.
  - *Dilemma:* Kael phải chọn giữa việc biện giải cho quyết định bỏ dở bốn năm trước hay trao toàn bộ bản gốc và mật khẩu công bố cho Lyra dù biết danh dự mình sẽ vỡ nát. Về phía Lyra, cô phải chọn có công bố ngay hay giữ lại để tập trung vào trạm `MNEMOS` phía trước.
  - *Decision:* Kael đẩy bìa hồ sơ và quyền công bố sang phía Lyra; quyết định của Lyra (công bố ngay hay giữ kín có điều kiện) chốt lại trạng thái quan hệ cặp 1 trước khi bước vào lãnh địa của Ilyana Sorell và Dr. Voss *(kể cả trong nhánh rạn nứt không hàn gắn, cả hai vẫn chốt hợp đồng sinh tồn bắt buộc để vượt hàng rào phòng sạch `MNEMOS` và khóa trạm `DREAM`)*.

### Beat 06 (Arc VI — `MNEMOS`): “Hai mươi phút cách ly”
- **Vị trí:** Hành lang hệ thống làm mát phía ngoài cửa thép cách ly vật lý của trạm `DREAM`, trong đúng khoảng nghỉ bắt buộc sau một phiên lâm sàng **20 phút** (thể hiện hữu hình giới hạn kỹ thuật cứng của `DREAM`: nhiệt lượng, điện năng và khóa vật lý không tín hiệu xuyên qua).
- **Thành viên:** **Lyra** & **Seraphine** (trọng tâm); **Orin** kiểm tra đồng hồ áp suất ống làm mát đầu hành lang, **Kael** đứng canh chốt khóa cách ly vật lý. *(Biến thể nhân quả nếu Seraphine đã rời nhóm hoặc thiệt mạng ở Arc IV: **Orin** bước tới ngồi cạnh Lyra thay vị trí đối thoại, nhấn mạnh sự vắng mặt đau đớn của Seraphine và mỏ neo thân xác thật.)*
- **Vật dụng & HD-2D / Âm thanh:** Đồng hồ đếm chu kỳ làm mát phát tiếng tích-tắc đều, hơi lạnh bốc khói mờ quanh van đồng thau; **chiếc máy ghi âm băng từ cơ học cỡ lòng bàn tay của Dr. Voss** (với đoạn băng bị xước nhẹ ở phút thứ bảy, hoàn toàn ngoại tuyến — tạo song ánh trực tiếp với cuộn băng Nolan Sorell của Ilyana) đặt trên đầu gối Lyra.
- **Nhịp Sequel:**
  - *Reaction:* Sau lần chạm mặt ý thức cha mình trong `Consciousness Matrix` (trong khi cơ thể sinh học của ông vẫn nằm trong buồng hôn mê bảo tồn lâm sàng) và nghe ông thừa nhận sự bất định (*"nếu cha về, cha sẽ mất tất cả những gì cha đã học được ở đây"*), Lyra lần đầu buông xuống vẻ lạnh tĩnh kỹ thuật viên.
  - *Dilemma:* Cắt liên kết để kéo cha tỉnh lại trong thân thể suy yếu mà không biết người bước ra có còn trọn vẹn là ông, hay tôn trọng lựa chọn ở lại của ông và chấp nhận mất cha vĩnh viễn — câu hỏi cũng chính là hình chiếu thu nhỏ của lựa chọn cuối cùng trước **Khóa Chống Nối Tầng** ở Arc VII.
  - *Decision:* Không ai đưa cho Lyra đáp án thay cô. Seraphine (hoặc Orin) chỉ nhắc lại trải nghiệm buông bỏ bóng hình quá khứ của chính mình, để Lyra tự bấm dừng cuộn băng, cất **chiếc máy ghi âm cơ học** vào túi áo và đứng dậy bước về phía cánh cửa dẫn tới **Thành phố Trung tâm (Arc VII)** — trạng thái nội tâm `LYRA_BOUNDARY_STANCE` của cô lúc này phản ánh trực tiếp toàn bộ hành trình quan hệ nhóm mà người chơi đã gây dựng.

---

## 5. Các bản vá đã đối chiếu và đề xuất triển khai

Các mục dưới đây ghi lại nguồn bản vá. Áp dụng phạm vi đã duyệt ở [mục lục 1.2](./00_TONG_HOP_Character_Arc_1.2_De_xuat.md) khi dùng các ví dụ để viết cảnh.

1. **Thiết kế xung đột chi tiết cho 3 cặp mở rộng & ràng buộc Arc VI:** `Kael ↔ Seraphine` (trách nhiệm bàn tay vs. trách nhiệm bản vá phạt chéo `CAP-V2.4-CROSS`), `Lyra ↔ Orin` (xác thực ký ức vs. mỏ neo vật chất), `Lyra ↔ Seraphine` (hai người con gái dưới bóng di sản cha tinh hoa), cùng hợp đồng sinh tồn bắt buộc để cả nhóm bước vào `MNEMOS` kể cả khi rạn nứt không hàn gắn.
2. **Lịch gia nhập đội hình của Seraphine (`5B(i)`) & Downtime Calendar (`7C`):** Hỗ trợ từ xa Arc I–II, hiện diện thực địa lần đầu vào cuối Arc III (`DOMUS`), chính thức vào đội chiến đấu từ Arc IV (`AURUM`); khoảng nghỉ Arc I → IV kéo dài ~3–4 tháng.
3. **Hợp nhất Player Agency & Ma trận 7 trường hợp của Seraphine (`5C`, `6A–6C`):** 3 trục quan hệ có Lyra + biến số mất/rời nhóm của Seraphine đi thẳng vào đầu vào `LYRA_BOUNDARY_STANCE` cùng 8 Biến Trường tồn (`LABOR_AUTONOMY` thống nhất) và luật khóa Ending III khớp `01`; tra 7 trường hợp ở hồ sơ 02, mục 5.2 kèm cơ chế chuyển giao **cuốn sổ tính bìa xám** qua **Marcus** chống đứt mạch Arc IV → V.
4. **Chuẩn hóa vật chứng Hồ sơ Voss & biểu tượng nhân vật (`7A`, `M5`, `B.3#3`, `B.3#5`, `B.3#6`):** Kael khựng lại nửa giây ở `P04` khi nghe họ Voss; Mảnh 1 Arc III thống nhất là **nhật ký chuyển tải điện & làm mát ngầm `DOMUS`** (sau trận **Bram Tallow `[ĐỀ XUẤT]`**); độ trễ 14 phút dời sang nhật ký mở tệp ở kho bản cứng `SENTINEL` Arc V, bản gốc nằm trong két của Thane; **máy ghi âm băng từ cơ học của Dr. Voss** thay bức ảnh cũ tại Beat 06.
5. **6 đoạn thoại mẫu giàu subtext** (mỗi cặp 8 câu, gắn vật dụng cụ thể) và **6 Nhịp Cảnh Đời thường Nội bộ Nhóm (Beat 01 – Beat 06)** phân bổ đều từ Arc I đến Arc VI theo nhịp `Sequel`.
