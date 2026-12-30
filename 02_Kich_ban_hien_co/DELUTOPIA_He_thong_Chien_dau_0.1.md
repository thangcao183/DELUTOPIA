# DELUTOPIA · Hệ thống Chiến đấu, Trang bị và Phép thử trên giấy

**Phiên bản:** Hệ thống Chiến đấu 0.1 · **Trạng thái:** `[ĐỀ XUẤT 0.1]` · Tài liệu thử nghiệm trên giấy trước khi chốt thông số GDD.  
**Căn cứ:** [Tài liệu bàn giao viết lại](../04_Tong_hop/DELUTOPIA_Ban_giao_Antigravity.md), [World Bible Tập 6](../04_Tong_hop/World_Bible/06_Chien_dau_Hiem_nguy_va_Di_san_Chien_tranh.md), [World Bible Tập 7](../04_Tong_hop/World_Bible/07_Ke_dich_va_Dai_canh_7_Arc.md) và [Ma trận Boss cảm xúc 1.2](./Character_Arc_1.2_De_xuat/05_Boss_Cam_xuc_va_Bieu_hien_Bien.md).  
**Lưu ý canon:** Toàn bộ chỉ số (`VIT`, `PWR`, `AGI`, `TEC`, `RES`, `FOC`), công thức thử, cây kỹ năng và chuỗi lượt dưới đây là **đề xuất triển khai `0.1`** chưa khóa thông số GDD. Các ranh giới canon vẫn giữ nguyên: đội hình chiến đấu từng Arc (Seraphine chỉ vào đội chiến đấu từ Arc IV), ranh giới vũ lực phi sát thương của bảo vệ tập đoàn so với `SENTINEL`, giới hạn Orin ép lực tối đa hai lượt liền ở Arc III và ba giới hạn của `DREAM`.

---

## 1. Mục tiêu thiết kế: Sửa lỗi “làm đúng một động tác đúng lượt”

Ba bản đề cương Arc I–III ban đầu bảo vệ tốt ý nghĩa tự sự, nhưng trong thực chiến dễ đẩy người chơi vào thế **giải đố một đáp án duy nhất**: địch làm A → người chơi bắt buộc bấm B để tránh thua. Bản thiết kế này mở lại quyền chủ động của một JRPG theo lượt thực thụ:

1. **Chủ động tấn công và phá bộ phận:** Người chơi không chỉ ngồi chờ đỡ đòn. Mọi đối thủ lớn (khung trợ lực, tay máy, cầu trục, cụm quan sát, đội hình khiên) đều có **bộ phận riêng để đánh vỡ, tháo chốt hoặc ngắt mạch** — nhưng mỗi cách phá để lại **hệ quả vật lý khác nhau trên chiến trường** (phá chốt ray nhanh nhưng hỏng ray của cáng kế tiếp; đánh gãy khung Kors nhanh nhưng khiến anh khuỵu xuống sàn gang).
2. **Chiến đấu phi sát thương vẫn phải dữ dội:** Quật ngã bằng xung chấn, khóa khớp thủy lực, xả áp làm chệch cầu trục, chặt đứt đường chỉ điểm cảm biến — nhịp va chạm vẫn căng, dứt khoát và đã tay mà không biến nhóm Kael thành sát thủ.
3. **Thắng trận mở cửa cho lựa chọn, không quyết định thay dân:** Cấp độ và trang bị giúp đội hình sống sót, giữ mục tiêu và mua thêm thời gian kiểm chứng, nhưng **tuyệt đối không thay thế quyền quyết định của bệnh nhân, công nhân hay cư dân** và không xóa bỏ vai trò của tám biến trường tồn.

---

## 2. Chỉ số thử, tiến triển và vòng lặp lượt

### 2.1. Sáu chỉ số thử nghiệm `[ĐỀ XUẤT 0.1]`

Chưa khóa công thức cân bằng hay trần cấp độ; sáu chỉ số định hình rõ rệt lối chơi và cách phối đồ:

| Mã | Tên | Vai trò trong trận |
|---|---|---|
| **`VIT`** | Chịu tải | Sinh lực, độ bền khi hứng đòn che chắn đồng đội và ngưỡng chịu lực khi giữ tải hạ tầng. |
| **`PWR`** | Lực chấn | Sức công phá giáp, tốc độ bẻ chốt/phá bộ phận và độ nặng của đòn phản công. |
| **`AGI`** | Nhịp lượt | Thứ tự hành động trên thanh lượt, khả năng đọc trước đòn và né vùng hỏa lực chia cắt. |
| **`TEC`** | Kỹ thuật | Độ chính xác của đầu dò có dây, tốc độ cô lập cảm biến, đối soát trụ thanh toán và hạn chế quá nhiệt đồ tiền chiến. |
| **`RES`** | Vững nhịp | Kháng hiệu ứng làm phẳng cảm xúc (`Seed` / xung `DREAM`), giữ mỏ neo ký ức và chống bị cuốn vào lệnh gộp ngoài ý muốn. |
| **`FOC`** | Chuẩn nhịp | Mở rộng cửa sổ phản công (*Counter*), tăng hệ số combo giữa hai thành viên và hạ nguy cơ kẹt khớp của đồ ngoại tuyến. |

### 2.2. Ba tài nguyên chiến trường thay cho thanh MP đơn điệu

- **Thế đứng & Độ bền Bộ phận (*Stance / Part Integrity*):** Đánh trúng điểm yếu hoặc phản công đúng nhịp làm gãy thế đứng đối thủ, mở một lượt **Lộ chốt (*Exposed*)** để tháo bộ phận sạch sẽ mà không phá nát cả cỗ máy.
- **Nhịp Tổ hợp (*Chain Meter*):** Khi một thành viên tạo mở góc (Lyra đánh dấu điểm yếu, Kael phản đòn bật khiên, Orin khóa trục, Seraphine đảo lượt), đồng đội hành động kế tiếp được kích hoạt **Đòn Phối hợp (*Combo Follow-up*)** không tốn thêm lượt phụ.
- **Tải Hạ tầng (*Environment Load*):** Mỗi trận lớn có một đồng hồ vật chất riêng (áp suất làm mát phòng mổ Arc I, nhiệt dư lò ép Arc II, độ kín ống lạnh Arc III, đồng hồ chốt sổ Arc IV, vạch đạn thật Arc V, nhiệt dàn làm mát Arc VI).

### 2.3. Tiến triển theo mục tiêu (*Objective EXP*)

Người chơi lên cấp, nhận điểm nâng chỉ số và điểm mở nhánh kỹ năng dựa trên **mục tiêu hoàn thành** thay vì số kẻ địch bị đánh gục:

- Giữ nguyên máy móc dân sự hoặc tách bộ phận sạch không gây tàn phế cho đối thủ thưởng **ngang hoặc cao hơn** việc phá hủy cưỡng bức.
- Giải cứu mục tiêu sống, hoàn thành đối chiếu chứng cứ ngay trong trận và hoàn thành nhiệm vụ đời thường/công tác kỹ thuật ngoài trận đều cấp EXP và linh kiện nâng cấp.

---

## 3. Bộ tứ nhân vật và hai nhánh phát triển song song `[ĐỀ XUẤT 0.1]`

Đội hình chiến đấu tuân thủ tuyệt đối lộ trình canon: **Arc I** (Kael + Lyra; Orin hỗ trợ môi trường) → **Arc II–III** (Kael + Lyra + Orin; Seraphine hỗ trợ từ xa ở Arc I–II và chỉ tới thực địa cuối Arc III) → **Arc IV–VII** (cả bộ tứ).

| Nhân vật | Vũ khí & Vòng lặp đặc trưng | Nhánh A (Chủ động / Phản kích) | Nhánh B (Giữ tải / Bảo toàn) |
|---|---|---|---|
| **Kael Ryn** | **Dùi cui xung chấn + Khiên phản ứng:** Đọc đòn địch, che chắn để bật phản công hoặc chia tải mở lối cho đồng đội. | **Phản công khi đỡ (*Counter-Break*):** Che đúng nhịp sẽ bật ngược xung chấn làm lộ chốt vũ khí/khung địch, mở lượt cho Lyra hoặc Orin tách bộ phận sạch. | **Giữ tải thay đồng đội (*Anchor Brace*):** Hứng phần tải vật lý hoặc hỏa lực cho đồng đội (giúp Orin giảm áp lực khớp hoặc giữ cáng/ống lạnh), kéo giãn khoảng trống để cả đội vận hành mục tiêu. |
| **Lyra Voss** | **Đầu dò có dây + Mỏ neo băng từ:** Cô lập cảm biến/thiết bị trong phạm vi một phòng, chỉ điểm yếu và phơi bày độ lệch dấu giờ. | **Cô lập Mạch (*Circuit Isolate*):** Cắt liên kết giữa cụm quan sát, tay máy và nguồn cấp; phá thế phối hợp của đội địch và tắt khả năng gọi tiếp viện. | **Nhịp Đồng chứng (*Pulse Anchor*):** Ổn định đồng hồ làm mát/máy tim, hóa giải trạng thái làm phẳng cảm xúc và khuếch đại đòn phối hợp khi khai thác điểm yếu đã đánh dấu. |
| **Orin Kade** | **`Offline Rig` thay đầu công tác:** Trước trận (hoặc tốn 1 lượt chuẩn bị tại chỗ) lắp **Piston** (phá giáp/bẻ chốt), **Kẹp** (khóa trục/ghì khung) hoặc **Cáp** (kéo người/kéo ngã từ xa). | **Xung Lực Ép (*Hydraulic Press*):** Tận dụng Piston và Kẹp để phá giáp nặng nhanh; đánh đổi sức ép lớn lấy **Tích áp khớp (*Joint Stress*)** — quá ngưỡng sẽ kẹt khớp mất 1 lượt xả áp. *(Ở Arc III giữ luật cứng: ép lực nặng tối đa hai lượt liền.)* | **Chia Tải Cơ khí (*Load Rigging*):** Dùng Cáp và Kẹp chèn trục, đỡ cầu bảo trì, giữ cửa kho và gánh cùng đối thủ mà không làm vỡ thiết bị dân sự. |
| **Seraphine Dune** *(từ Arc IV)* | **Thiết bị đối soát cầm tay + Sổ giấy:** Dự trữ tài nguyên lượt (*Escrow*), hoán đổi thứ tự hành động và mở cửa sổ combo. | **Đảo Nhịp Đối soát (*Turn Reallocate*):** Đẩy đồng đội lên hành động trước đòn hiểm của địch, đóng băng nguồn phụ của đội cưỡng chế và kích hoạt combo liên hoàn. | **Cầu Dự phòng (*Contingency Reserve*):** Dồn tài nguyên giữ trụ thanh toán, cấp nguồn tạm cho máy dân sự và bảo toàn chế độ dự phòng cho đồ `UTOPIA` khi bị quét khóa quyền. |

### Cơ chế kế thừa khi Seraphine vắng mặt (Arc V–VII)

Nếu Seraphine tử vong hoặc rời nhóm sau Arc IV, **ô vị trí thứ tư để trống thật** (kể cả trong phiên nhận thức Arc VI–VII — không dựng bóng ảo có lượt). Kael hoặc Lyra kế thừa **thiết bị đối soát cầm tay** của cô, mở khóa hai lệnh cơ bản (*Cầu Chuyển Mạch* và *Đóng Băng Bảo Lãnh* dạng rút gọn, không có *Đảo Nhịp* toàn phần), kết hợp sự trợ chiến tình huống từ **Vela Korr** (Arc V/VII nếu cải cách đủ vững) và **Solen Vane** (Arc VII nếu giữ được niềm tin ở Arc VI).

---

## 4. Phối hợp ba dòng trang bị và cơ chế báo rủi ro

Chi tiết bối cảnh của ba dòng trang bị nằm ở [World Bible Tập 6, mục 3](../04_Tong_hop/World_Bible/06_Chien_dau_Hiem_nguy_va_Di_san_Chien_tranh.md). Ở tầng gameplay, mỗi nhân vật có **3 khe trang bị**: *Công cụ chính*, *Khung/Phụ kiện đỡ* và *Mạch/Chốt phụ trợ*.

- **Phối hợp tự do:** Ví dụ Kael có thể cầm **dùi cui xung chấn `UTOPIA`** (nhanh, phản công chuẩn) kèm **chốt chuyển cơ học `Ngoại tuyến`** (khi SENTINEL thu hồi quyền ở Arc V, dùi cui mất tính năng quét tự động nhưng vẫn xả xung bằng công tắc tay) và **tụ nhiệt `Tiền chiến`** (mở một đòn phá giáp cực mạnh mỗi 3 lượt, quá tay sẽ làm nóng tay cầm).
- **Quy tắc báo trước rủi ro (Chống khóa cứng):** Trước khi bước vào khu vực có cổng khóa quyền (sân kho AURUM Arc IV, hành lang SENTINEL Arc V) hoặc chiến trường dễ cháy nổ (phòng làm mát Arc VI), hộp chuẩn bị hiển thị rõ biểu tượng cảnh báo (*“Tính năng xác thực `UTOPIA` có nguy cơ bị treo tại khu vực này”*) và gợi ý gắn chốt cơ học hoặc đổi sang đồ `Ngoại tuyến` trong kho.

---

## 5. Chiến đấu trong phiên nhận thức sâu: “Phối hợp hoàn hảo” (Arc VI–VII)

Chỉ kích hoạt trong các phiên `DREAM` nối dây (trạm Solen ở Arc VI, khu phố mẫu và Buồng Lõi ở Arc VII), với đồng hồ **20:00** và nhiệt độ dàn làm mát luôn nằm trên màn hình.

1. **Nấc 0 — Tách biệt (Mặc định):** Bốn nhân vật (hoặc ba nếu Seraphine vắng) ra lệnh riêng từng người theo đúng thứ tự lượt. Nhịp chậm hơn đối thủ đồng bộ, đòi hỏi tính toán kỹ — nhưng **luôn có đường thắng sạch**.
2. **Nấc 1 — Đồng nhịp (*Sync Link*):** Xuất hiện như một lựa chọn tự nguyện rõ ràng khi hai người chạm ngưỡng áp lực (ví dụ trong phiên thử Arc VI hoặc cứu hộ mô phỏng Arc VII). Cho phép hai nhân vật gộp phản ứng (một động tác đỡ đòn vốn cần hai lượt riêng lẻ). Giao diện hiện rõ chú thích: *“Tăng tốc phản xạ · Bắt đầu chia sẻ biên cảm giác trong phiên.”*
3. **Nấc 2 — Phối hợp hoàn hảo (*Unified Command*):** Nếu người chơi tiếp tục đồng ý mở rộng đồng bộ trong khu phố mẫu Arc VII, tên từng thành viên trên bảng lệnh dần thu lại thành **một thanh lệnh chung duy nhất** — cả đội hành động trước đối thủ một nhịp, không còn sai số, không còn độ trễ.
4. **Ba chốt bảo vệ tuyệt đối quyền người chơi:**
   - Nút **Tách riêng (*Break Sync*)** luôn sáng ở vị trí cố định trên bảng lệnh, bấm được bất kỳ lượt nào mà không bị làm mờ hay trốn chuột.
   - Người chơi không bị phạt thua ngay khi bấm tách; trận chỉ trở lại độ khó thực của Nấc 0.
   - **Thử nghiệm ở khu phố mẫu không mở Khóa Chống Nối Tầng thật**, và không bao giờ dùng hiệu ứng giao diện để tước mất quyết định cuối cùng của người chơi.

---

## 6. PHÉP THỬ TRÊN GIẤY (Paper Playtest Verification)

Theo yêu cầu ở mục 3 của [tài liệu bàn giao](../04_Tong_hop/DELUTOPIA_Ban_giao_Antigravity.md): **“Đổi một nâng cấp từ phản công sang giữ tải ở trận Kors và sân kho; nếu cả hai vẫn phải bấm cùng chuỗi thao tác, phải sửa trận.”**

### 6.1. Phép thử 1 — Trận Kors Venn (Arc II `C02–C03`, Sàn ép Phân xưởng 4)

- **Đội hình:** Kael, Lyra, Orin (Seraphine hỗ trợ đối chiếu điều khoản từ xa qua liên lạc, không có lượt chiến đấu).
- **Thiết lập đối thủ & môi trường:** Kors Venn mặc khung trợ lực nặng + 2 thợ kỹ thuật + áp lực nhiệt lò ép & dây chuyền. **Luật đọc đòn của Kors:** Kors nhận ra vai Orin hạ xuống trước cú đấm nặng; nếu Orin dùng đòn nặng lặp lại hai lượt liên tiếp vào mặt trước, Kors sẽ **ghì Orin vào lưới chắn** (khóa lượt và dồn tải ngược vào khung).
- **Mục tiêu thắng sạch (thưởng EXP ngang nhau):** Vô hiệu hóa sức ép của khung trợ lực mà **không làm hỏng lò ép**, **không đánh gãy trục đỡ khiến Kors khuỵu tàn phế**, rồi cùng đỡ móc cầu trục mở bàn đàm phán.

| Lượt | **Hướng Build A — Nâng cấp Phản công khi đỡ (*Counter-Break*)** | **Hướng Build B — Nâng cấp Giữ tải thay đồng đội (*Anchor Brace*)** |
|---|---|---|
| **Chuẩn bị đầu trận** | Kael gắn nâng cấp *Phản công khi đỡ* trên dùi cui xung chấn; Orin lắp đầu **Piston**; Lyra chọn nhánh *Cô lập Mạch*. | Kael gắn nâng cấp *Giữ tải thay đồng đội*; Orin lắp đầu **Kẹp khóa trục**; Lyra chọn nhánh *Nhịp Đồng chứng*. |
| **Lượt 1** | **Kael** bước vào thế *Che chắn Phản công* trước mũi húc của Kors (mồi Kors ra đòn trước thay vì ép Orin đấm). **Lyra** dùng đầu dò có dây cô lập bộ tiếp áp trên tường để cắt nguồn phụ của hai thợ. **Orin** chưa ra đòn nặng vào Kors — dùng Piston đẩy lùi bệ kích phụ bên cánh trái, giữ dây chuyền không lệch ray. | **Orin** dùng Kẹp *Khóa trục khung* ngay từ đầu, chấp nhận chịu lực đè ngang thay vì đấm (không kích hoạt phản xạ đọc vai của Kors). **Kael** lập tức kích hoạt *Giữ tải thay đồng đội* san sẻ áp lực cho Orin để khớp `Offline Rig` không chạm ngưỡng kẹt. **Lyra** quét điểm mòn ở chốt vai Kors. |
| **Lượt 2** | Kors húc vào khiên Kael → **Kael bật Phản công xung chấn đúng nhịp**, làm gãy thế đứng Kors và mở trạng thái *Lộ chốt* ở bộ kích thủy lực bên hông. **Orin** tung *Đòn Phối hợp* chích Piston đúng điểm lộ, **tách rời bộ kích khỏi khung mà trục cột sống vẫn nguyên vẹn** (Kors lảo đảo nhưng vẫn tự đứng được). **Lyra** mở liên lạc nhận bản đối chiếu điều khoản của Seraphine. | Kors bị Kẹp của Orin ghì cứng hai tay nên không thể tiến lên phòng van, nhưng tải cầu trục dồn mạnh xuống sàn gang. **Kael** giữ nhịp tải cùng Orin mở ra khoảng trống bên sườn không có khiên chắn. **Lyra** áp sát điểm mòn vừa quét, dùng đầu dò có dây **ngắt riêng mạch cảm xúc & van xả khung** ngay trên lưng Kors. |
| **Lượt 3 (Móc cầu trục & Pha kẹt hai lửa)** | Người của Edda lẻn vào tủ máy phụ và nhóm quá khích lao vào cầu dao tổng. Do Kors đã mất bộ kích phụ, **Lyra** rảnh tay chạy sang *Cách ly Cục bộ* khóa tủ dữ liệu ngăn Edda; **Orin** dùng Piston chặn cửa cầu dao; **Kael** dùng lợi thế phản công vừa mở để đặt bản dự thảo an toàn trước mặt Kors khi vết máu rỉ trên vai anh lộ ra. | Nhờ Kael và Orin đang giữ vững trục tải chính giữa sàn, **Kors** nhận ra chốt vai mình đang cắt vào da mà không đau và thấy cả hai người kia đang gánh móc cầu trục cho chính tổ thợ của anh. **Kael** chuyển tải cho Kors cùng đỡ móc, **Orin** rảnh một tay rút chốt khung cứu vai Kors, còn **Lyra** phát bản đối chiếu của Seraphine buộc toán quá khích dừng tay. |
| **Kết quả kiểm thử** | **ĐẠT:** Chuỗi hành động xoay quanh *Mồi đòn → Bật phản công mở chốt → Tách bộ kích sạch*. Không lặp đòn nặng của Orin; Kors vẫn đứng vững. | **ĐẠT:** Chuỗi hành động xoay quanh *Khóa trục → San tải chống kẹt khớp → Mở góc sườn cắt mạch lưng → Cùng đỡ móc*. Hoàn toàn khác Build A về thứ tự lệnh, vị trí nhân vật và điểm phá. |

---

### 6.2. Phép thử 2 — Trận Sân Kho Lạnh số 7 / Bram Tallow (Arc III `C01–C04`)

- **Đội hình:** Kael, Lyra, Orin (Seraphine chưa có lượt chiến đấu; chỉ tới Khu 7 sau trận).
- **Thiết lập trận:** **Trận Sinh tồn Đếm ngược 6–8 lượt (không có thanh máu boss)**. Hai chỉ số sinh tồn: *Độ kín Ống Khí lạnh* (trên lưới sắt tầng hầm) và *Nhiệt độ Tầng hầm Khu 7*. **Luật cứng:** Orin **không ép lực nặng quá hai lượt liền** (`Chèn trục` / `Khóa cửa thép` là động tác nặng); lượt thứ ba liền nhau sẽ làm kẹt khớp bắt buộc xả áp.
- **Lợi ích từ chuẩn bị xã hội:** Nếu `LABOR_AUTONOMY` từ *Đủ cục bộ* trở lên (van/bơm của Kai đã lắp), đồng hồ kéo rộng lên 8 lượt và giảm sụt áp trạm bơm; nếu `FOOD_BUFFER` đạt ngưỡng, mở lựa chọn *Mở khoang số 3 chia phần* ở lượt cuối thay vì khóa sập cửa đẩy Khu 9 ra tuyết.

| Giai đoạn | **Hướng Build A — Nâng cấp Phản công khi đỡ (*Counter-Break*)** | **Hướng Build B — Nâng cấp Giữ tải thay đồng đội (*Anchor Brace*)** |
|---|---|---|
| **Linh kiện chuẩn bị** | Kael: *Phản công khi đỡ* + dùi cui xung chấn; Orin: lắp đầu **Cáp kéo** (giảm số lần phải ép lực trực diện); Lyra: *Cô lập Mạch*. | Kael: *Giữ tải thay đồng đội* + khiên rộng; Orin: lắp đầu **Kẹp khóa trục** (giữ cửa & vá ống); Lyra: *Nhịp Đồng chứng*. |
| **Lượt 1–2 (Mũi cắt nhiệt đầu tiên)** | Bram đưa máy cắt nhiệt vào chốt cửa số 2. **Kael** đứng chắn trực diện mồi mũi cắt rồi **bật Phản công** đánh văng bình nhiên liệu phụ của máy cắt, cắt tốc độ phá cửa xuống một nửa. **Orin** dùng **Cáp** kéo lệch xe kéo hàng của dân phòng (động tác trung bình, chưa tiêu suất ép lực nặng). **Lyra** cô lập van phụ máy nén để cứu điện cho trạm bơm Kai. | **Orin** dùng Kẹp *Chèn trục cửa số 2* (ép lực nặng #1) và *Vá khớp ống rò* (ép lực nặng #2). **Kael** dùng *Giữ tải thay đồng đội* đỡ thay một phần áp lực cửa thép, đồng thời dùng bộ đàm điều cáng cứu hộ tầng dưới. **Lyra** ổn định xung nhiệt cho trạm Kai. |
| **Lượt 3–4 (Nhịp nghỉ khớp & Tuyết mù)** | Dân phòng Khu 9 đổi hướng tràn sang đường ống hông. **Orin** lúc này mới dùng lượt ép lực nặng đầu tiên khóa van hông, còn **Kael** quay về thế phản công đánh bật hai dân phòng mang xà beng khỏi ống lạnh mà không gây thương tích nặng. **Lyra** mở điểm yếu trên tấm khiên tự chế của nhóm cắt nhiệt. | Do Orin đã chạm trần **2 lượt ép lực nặng liền nhau**, ở lượt 3 **Orin bắt buộc chuyển sang xả áp khớp / hỗ trợ nhẹ**, nhường toàn bộ vị trí giữ chốt cửa cho **Kael** (nhờ nhánh *Giữ tải* giúp Kael đứng trụ được một lượt thay Orin mà cửa không bật tung). Lượt 4 Orin hồi khớp quay lại khóa ống chính. |
| **Lượt 5–6+ (Cầu chì nổ & Ngã rẽ chia phần)** | Lợi thế nhịp phản công giúp mũi cắt nhiệt của Bram dừng sớm trước khi chạm ống lạnh chính; cả đội còn đủ thể lực mở khoang số 3 (nếu đủ dự trữ) hoặc khóa sập an toàn mà không vỡ ống. | Lợi thế giữ tải giúp nhiệt độ tầng hầm và độ kín ống giữ ở mức cao nhất suốt cơn bão; cả đội cầm cự vững qua cú nổ cầu chì rồi đối diện Bram trước xe kéo hàng. |
| **Kết quả kiểm thử** | **ĐẠT:** Build A đánh chủ động vào **tốc độ phá cửa của địch** bằng phản công và kéo cáp từ xa, ít đụng trần kẹt khớp của Orin. | **ĐẠT:** Build B đánh theo **nhịp luân phiên giữ tải 2–1–2** giữa Orin và Kael để bảo vệ tuyệt đối ống lạnh và nhiệt tầng hầm. Hai build bấm hai chuỗi hoàn toàn khác nhau. |

---

### 6.3. Phép thử 3 — Ba đường rìa (*Edge Paths*)

| Đường chơi thử | Điều gì xảy ra thực tế | Cách hệ thống bảo đảm vẫn thắng được mà không mất sức nặng |
|---|---|---|
| **Dùng đồ `UTOPIA` tối đa** | Mạnh, nhanh và mượt suốt Arc I–III (khiến người chơi cảm nhận rõ vì sao khó buông tiện nghi của UTOPIA). Tới Arc IV (khóa ví AURUM) và Arc V (SENTINEL thu hồi quyền dịch vụ), các chức năng quét tự động và khuếch đại gắn `Seed` bị tắt. | Cảnh báo trước cửa vào Arc IV–V cho phép gắn **chốt chuyển cơ học** (giữ 70% công suất cơ bản) hoặc đổi sang món `Ngoại tuyến` trong kho. Không bao giờ kẹt không đánh nổi boss. |
| **Dùng đồ `Ngoại tuyến` toàn phần** | Chậm hơn và phải bảo trì chốt/dầu giữa các chặng; Orin và Kael phải canh tải kỹ hơn ở Arc I–III. Tới Arc V, khi SENTINEL cắt toàn bộ xác thực mạng, cả đội **không mất một kỹ năng nào**. | Phần thưởng tự sự và chiến thuật rõ ràng cho người chấp nhận gánh nặng tự chủ ngay từ đầu. |
| **Vắng Seraphine sau Arc IV** | Ô nhân vật thứ tư trống hoàn toàn ở Arc V–VII (kể cả trong phiên sâu Arc VI–VII). Mất kỹ năng *Đảo Nhịp* và nội tại *Đòn Bẩy Đối Soát* toàn phần — trận Arc V–VII nặng hơn một nấc. | Kael/Lyra giữ **thiết bị đối soát cầm tay** (2 lệnh thao tác hạ tầng cơ bản) + **Vela Korr** trợ chiến ở Pha 2 Arc V (nếu cải cách đủ) và **Solen Vane** hỗ trợ kỹ thuật ở Arc VII (nếu giữ được ở Arc VI). |
