# UTOPIA World Bible · Tập 3: Thành phố, người sống trong đó và các phe

**Phiên bản:** World Bible 0.3 · **Trạng thái:** tài liệu tiền sản xuất · Cập nhật theo hướng viết lại đã duyệt ngày `30-12-2026`. Ý nghĩa của các dòng *Nguồn* nằm trong [mục lục](./00_INDEX_UTOPIA_World_Bible.md).

**Dùng tập này khi** cần biết một cảnh diễn ra ở đâu, hai mặt thẳng đứng giữa khu phố yên bình và hạ tầng khổng lồ bên dưới, ai có mặt, và họ bất đồng với nhau vì chuyện gì. Luật của `Seed`, `DREAM` và `ELYSIUM` ở [Tập 2](./02_Cong_nghe_Mang_va_DREAM.md). Lịch từng Arc ở [Tập 1](./01_Lich_su_va_Dong_thoi_gian.md). Kẻ địch và đại cảnh chiến đấu ở [Tập 7](./07_Ke_dich_va_Dai_canh_7_Arc.md).

---

## 1. Thành phố bốn tầng và hạ tầng bên dưới

UTOPIA là một siêu đô thị duy nhất, lớn lên quanh những hạ tầng đầu tiên được sửa lại sau chiến tranh. Chỗ nào có điện và nước sớm thì thành trung tâm. Chỗ nào có muộn thì thành rìa. Bốn mươi bảy năm sau, khoảng cách ấy vẫn còn, chỉ khác là giờ nó được gọi là Cấp.

Người ở tầng trên không cần độc ác mới sống yên được. Họ chỉ cần không nhìn xuống. Căn hộ Cấp 2 luôn ấm, có cây trên ban công và nắng sạch ngoài sân trường — những khu phố thật sự khiến người chơi hiểu vì sao con người muốn sống trong UTOPIA và bảo vệ nó. Thế nhưng ngay bên dưới lớp gạch lát êm ái ấy là **những giếng cơ sinh học và công nghiệp sâu hàng chục tầng**: bể nuôi nội tạng dưới VITA, hố lò ép và cầu trục dưới LABORA, guồng hút nước ngầm khổng lồ dưới Khu 7, và đáy tháp làm mát khổng lồ dưới Thành phố Trung tâm. Mỗi cỗ máy đáng sợ đó đều tồn tại để giữ cho một căn bếp ở tầng trên có nước ấm và một đứa trẻ có nhịp tim đều.

```mermaid
flowchart TD
    CORE["Thành phố Trung tâm: Buồng Lõi, phòng Hội đồng, tháp AURUM, phòng sạch MNEMOS, tổng hành dinh SENTINEL"]
    TIER2["Vành đai Cấp 2: phân khu kiểu mẫu DOMUS, Bệnh viện Trung tâm VITA, trường học chuẩn"]
    TIER1["Khu Cấp 1: khoang ngủ thuê bao, xưởng LABORA, Khu 7 và Khu 9, chợ của Marcus"]
    TIER0["Khu Cấp 0 và các tầng hầm: Người Không Tồn Tại, xưởng của Orin"]
    INFRA["Ban Hạ tầng Chung: điện trục, làm mát, cáp"]
    OUT["Bên ngoài: vùng đệm và các khu định cư"]

    CORE --> TIER2 --> TIER1 --> TIER0
    INFRA -.-> CORE
    INFRA -.-> TIER2
    INFRA -.-> TIER1
    TIER0 -.->|"nhiệt thừa, nước phụ, phụ tùng cũ"| TIER1
    OUT -.->|"khoáng, hợp chất, hạt giống cây"| TIER1
```

| Tầng | Ai giữ cửa | Nhìn và nghe thấy gì |
|---|---|---|
| **Trung tâm** | Cổng sinh trắc và `Seed` bậc cao. Ban Hạ tầng Chung giữ điện, làm mát và cáp trục. | Kính và đá sáng, không một vết ẩm. Hành lang rộng, luôn 21°C dù bên ngoài đang bão. Không có quảng cáo, chỉ có bảng trạng thái màu lam trầm. |
| **Cấp 2** | Gần như không ai. Người ta tuân thủ vì mọi thứ chạy tốt. | Ban công có cây, đèn đường vàng ấm, cửa mở bằng một cái chạm. Quanh trạm `DREAM` đôi khi có một giai điệu chữa lành lệch đúng một phách. |
| **Cấp 1** | Máy quét ở mọi góc. Bảo vệ của từng tập đoàn chỉ mang công cụ phi sát thương trong khuôn viên của mình. Vũ khí thật là việc của SENTINEL. | Quảng cáo rực rỡ bên trên, bê tông ẩm và dầu máy bên dưới. Tiếng bíp ở cổng không bao giờ dứt. Đèn xanh, vàng, đỏ gắn ngay trước cửa từng khoang ngủ và cửa tiệm. |
| **Cấp 0 và tầng hầm** | Người ở đó tự giữ. Phe Cấp Tiến và phe Tiếp Quản cùng qua lại. | Đèn dây tóc chập chờn, đèn pin cầm tay, ống nước rỉ. Không có máy quét. Thay vào đó là ổ khóa cơ, sổ bút chì, con dấu gỗ và những thứ sửa được bằng cờ-lê. |

Sóng `Seed` phủ từ Cấp 1 lên tới Trung tâm. Nó đủ để mở cửa, trả tiền và làm dịu tâm trạng, không đủ để đọc ký ức hay nối hai ý thức.

*Nguồn. Khóa: Cấp 1, Cấp 0, sáu tập đoàn. Duyệt 1.2: Ban Hạ tầng Chung, quyền vũ lực, hai băng thông. Đề xuất 0.1: Cấp 2 và mọi chi tiết thị giác, âm thanh.*

### 1.1. Bao nhiêu người

Những con số này để giữ tỉ lệ khi dựng cảnh, không để đọc thành thoại.

| Nhóm | Ước tính | Là ai |
|---|---:|---|
| Trung tâm | 200 nghìn | Người làm cho Hội đồng và gia đình họ. |
| Cấp 2 | 3,5 triệu | Bác sĩ, kỹ sư, kiểm toán viên. |
| Cấp 1 | 9 triệu, khoảng ba triệu hộ | Thợ, bảo vệ, tiểu thương. Trong đó chừng 50 nghìn là thợ hợp đồng từ Bên Ngoài. |
| Cấp 0 | 1 triệu | Còn tên trong sổ, nhưng hạn mức đã bị cắt bớt. |
| **Cộng trong sổ** | **13,7 triệu** | |
| Ngoài sổ | khoảng 300 nghìn | DOMUS công bố số không. Con số này là của Edda. |
| Bên Ngoài | khoảng 1 triệu | Không ai đếm chắc. SENTINEL đoán theo số bếp lửa nhìn thấy từ trên cao. |

**Ba trăm nghìn người ngoài sổ gồm ba nhóm.** Chừng 150 nghìn từ Bên Ngoài lọt vào và ở lại. Chừng 90 nghìn từng có tên rồi bị đình chỉ. Chừng 60 nghìn sinh ra dưới hầm và chưa bao giờ có tên. Ba nhóm ở chung một tầng hầm mà không giống nhau. Người bị đình chỉ muốn lấy lại thứ đã mất. Người từ ngoài vào thấy cái hầm này đã ấm hơn nhà cũ. Bọn trẻ thì không biết phải đòi cái gì.

**Thành phố lớn lên thế nào.** Lúc ngừng bắn có khoảng 6 triệu người. Bốn năm sau là 9 triệu, vì ai còn đi được đều đi về phía có đèn. Rồi Mara đóng sổ. Từ đó dân số tăng chậm, gần như chỉ nhờ trẻ con sinh trong những nhà có tên và người già sống rất lâu.

- **“Khu” là một đơn vị chia hàng, không phải một quận.** Mỗi khu có vài nghìn người ăn chung một kho lạnh. Khu 9 có 1.400 cư dân. Nhiều quận đánh số lại từ đầu, nên thành phố có không chỉ một Khu 7. Người ở đây nói “Khu 7 mình” là đủ hiểu.
- **Tầng hầm Khu 7 có vài trăm người.** Đủ ít để cô phụ bếp nhớ mặt, đủ nhiều để làm vỡ một bảng kê.
- **Mười hai người chết ở dãy ngoài Khu 9 không hiện lên bảng của thành phố.** Đó là lý do phải có ai đó đếm bằng tay.

*Nguồn. Duyệt 1.2: 1.400 cư dân Khu 9. Duyệt 29-12-2026: dân số trong sổ, 300 nghìn người ngoài sổ, cách đánh số khu. Đề xuất 0.1: ba nhóm ngoài sổ, dân số Bên Ngoài, đà tăng dân.*

### 1.2. Bên ngoài

Không có bức tường nào. Hết dãy tháp thủy canh cuối cùng là **vùng đệm**: ruộng bỏ hoang, đường ray còn dùng một chiều, vài trạm bơm có lính SENTINEL gác. Xa hơn là **các khu định cư**, khoảng sáu mươi nơi sống sót sau chiến tranh, ven biển hoặc quanh những mỏ cũ. Người thành phố gọi chung là Bên Ngoài. Ở Cấp 2, phần lớn chưa từng gặp ai từ đó tới. Ở Cấp 1, có thể họ đang đứng cạnh một người như thế trong hàng cháo mà không biết.

| Nơi | Bao nhiêu người | Sống bằng gì |
|---|---:|---|
| Khu định cư | khoảng 800 nghìn. Nơi lớn nhất vài chục nghìn, nơi nhỏ nhất hai trăm. | Mỏ khoáng, muối, đánh cá, ươm hạt giống cây. |
| Trong vùng đệm và trên đường | khoảng 150 nghìn | Nhặt sắt, chăn dê, chở hàng thuê, trồng khoai trên ruộng cũ. |
| **Ba trạm chờ** sát cổng | khoảng 60 nghìn. Riêng Trạm chờ Bắc 25 nghìn. | Chờ. |

- **Họ bán** khoáng hiếm cho mạch cấy ghép, hợp chất nền cho thuốc và hạt giống cây. Đây là “vật tư nhập khẩu” mà AURUM siết để ép VITA.
- **Họ không nhận `Cred` của một người.** Họ chỉ nhận giấy bảo lãnh của AURUM, vì trong nhiều chục năm đó là lời hứa duy nhất chưa bị nuốt. Đây là một phần thật trong lý lẽ của Darius.
- **Họ không cứu được ai ở quy mô lớn.** Nếu thành phố sập ở Ending I, không có đoàn xe nào từ ngoài tới.
- **Ai cũng được phép rời đi.** Cổng ra không khóa. Chỉ có điều ra khỏi vùng phủ sóng thì không còn nơi nào bảo trì van tim, và thẻ khẩu phần hết hạn sau ba mươi ngày. Mỗi năm vẫn có vài trăm người đi. DOMUS xóa họ khỏi sổ bằng đúng thủ tục dành cho người chết.

**Ngoài đó khó ở chỗ nào**

- **Nước.** Giếng gần mỏ có vị kim loại, giếng ven biển thì mặn. Màng lọc chỉ có trong thành phố, hai năm phải thay một lần. Khu nào đổi không kịp thì nhìn răng trẻ con là biết.
- **Thuốc.** Một vết cắt ở chân có thể giết người trong chín ngày. Phụ nữ sắp sinh viết sẵn tên cho đứa bé, phòng khi mình không kịp gọi. Sống trung bình khoảng năm mươi tuổi, trong khi bên trong là một trăm hai mươi.
- **Mùa đông.** Không có kho lạnh nên không giữ được thức ăn qua hè, không có lưới điện nên không giữ được hơi ấm qua đông. Mỗi nhà có một cái tủ chỉ để đựng củi, và ai cũng nhìn tủ củi của nhà khác. Bão lạnh ở Arc III đi qua đây trước khi tới thành phố.
- **Điện.** Vài tiếng mỗi tối từ tua-bin cũ. Hỏng một ổ bi là tối cả làng, có khi cả mùa, vì ổ bi do LABORA làm.
- **Đường.** SENTINEL gác đường ray và trạm bơm, không gác người. Giữa hai khu định cư có những đoạn phải trả tiền cho kẻ có súng, và năm nào kẻ có súng cũng là một người khác.
- **Người.** Ai trẻ và khỏe thì đã đi về phía có đèn. Nhiều khu chỉ còn ông bà, trẻ con và một thầy thuốc già không dám ốm.

**Vì sao bốn mươi bảy năm rồi vẫn vậy.** Đất và nước hỏng từ chiến tranh, chuyện đó không ai cố ý. Phần còn lại thì có người được lợi. Thành phố mua quặng thô và bán lại màng lọc, ổ bi, thuốc. Một khu từng xin mua cả dây chuyền làm màng lọc. AURUM trả lời là không có mẫu bảo lãnh cho loại hàng ấy. Câu trả lời đúng sự thật, và ba lần xin sau cũng vậy.

**Thứ họ còn giữ được.** Ngoài đó không ai có `Seed`. Người ta họp ở sân để chia nước và cãi nhau tới khuya. Đám tang kéo ba ngày, ai cũng khóc to. Có những người già được con xin cho suất vào mà không chịu đi. Họ bảo ở đây ít ra còn biết ai lấy nước của mình. Số ấy ít thôi. Đừng dựng họ thành những người khôn ngoan hơn, vì con họ vẫn đang ho.

*Nguồn. Duyệt 1.2: vùng đệm phía Bắc trong ký ức của Mara, vật tư nhập khẩu, bão lạnh từ ngoài thành phố. Duyệt 29-12-2026: khung chung của Bên Ngoài, hàng họ bán, giấy bảo lãnh, quyền rời đi. Đề xuất 0.1: con số, các khó khăn, ba trạm chờ.*

### 1.3. Vì sao ai cũng muốn vào

Ban đêm, từ Trạm chờ Bắc nhìn thấy cả thành phố sáng. Người mẹ nào ở đó cũng từng bế con ra chỉ cho nó xem.

- **Để đứa bé khỏi chết.** Phần lớn đơn xin vào bắt đầu từ một cơn sốt. Bên trong, cơn sốt ấy là ba ngày thuốc.
- **Để được già.** Ngoài đó gặp một người tám mươi tuổi thì cả làng ra xem. Trong thành phố, tám mươi tuổi còn điều hành một tập đoàn.
- **Vì nước nóng.** Người ta nói về mười hai phút nước nóng buổi sáng như nói về một phép lạ, và thật ra họ không sai.
- **Vì ngủ được.** Không phải canh cửa, canh củi hay canh con đường. Có người chỉ xin vào để được ngủ một đêm liền.
- **Vì những thùng hàng gửi về.** Người đã vào không gửi được tiền, nên họ gửi thuốc, kim khâu, ổ bi giấu trong thùng rỗng theo chuyến tàu quặng. Trong thùng không có lá thư nào kể về Hạn mức Tồn tại. Họ ngại kể. Người ở nhà mở thùng, thấy đồ tốt, rồi viết đơn.

**Nếu biết trước cái giá, họ có vào nữa không?** Hầu hết vẫn vào. Bạn kể với họ rằng trong kia trễ nợ là khoang ngủ khóa cửa, họ sẽ hỏi lại: có cả khoang ngủ à? Đây là chỗ khó nhất cho nhóm Kael. Cái mà nhóm muốn từ chối là cái người ta đi bộ hai trăm cây số để xin.

*Nguồn. Khóa: thành tựu thật của UTOPIA. Đề xuất 0.1: toàn bộ mục 1.3.*

### 1.4. Vào bằng cách nào, và vì sao bị từ chối

Ai cũng có thể đi bộ vào thành phố. Vấn đề là sau đó. Không có `Seed` thì không cửa nào mở, không quầy nào bán, không ai được phép phát cháo cho bạn. Tuần tra gặp thì đưa về trạm chờ. Thành phố không cần tường. Nó chỉ cần không biết bạn là ai.

Muốn vào đúng cách thì nộp đơn ở trạm chờ. Mỗi năm có khoảng 90 nghìn lá đơn và chừng 6 nghìn suất. Số suất do Hội đồng biểu quyết `4/6` mỗi mùa thu.

| Đường vào | Mỗi năm | Phải đổi gì |
|---|---:|---|
| **Hợp đồng lao động**, LABORA | 5 nghìn | Từ 16 đến 30 tuổi, khỏe, đi một mình. Được cấy `Seed` ngay ở cổng và nợ phí cấy mười hai năm. Mất việc thì có ba mươi ngày để tìm việc khác hoặc quay ra. |
| **Người nhà bảo lãnh**, AURUM | 600 | Người trong sổ gánh nợ thay. Người mới trễ một kỳ thì cả hai nhà cùng chớp vàng. |
| **Nhận con nuôi**, DOMUS | 400 | Dưới mười tuổi và phải có hộ nhận. Cha mẹ ký giấy không tìm lại. |

Ngoài ra, Selene giữ riêng khoảng 300 giường mỗi năm cho người không có sổ. Chữa xong thì họ phải về. Bà không ghép tim cho họ, vì ngoài kia không ai bảo trì được quả tim. Bà biết từng ca bị từ chối, và chưa bao giờ nhờ ai ký thay.

**Sáu lý do bị gạt**

| Lý do | Ai gạt | Phần đúng của nó | Người bị gạt thấy gì |
|---|---|---|---|
| **Hết suất** | DOMUS | Mara từng mở cổng một lần, và gần nửa trại đã chết. Mỗi miệng ăn thêm phải có một khay thật. | Kho vẫn chất đầy sau hàng rào. |
| **Không ai bảo lãnh** | AURUM | Không có lịch sử nợ thì không ai biết người này có trả hay không. | Muốn có lịch sử nợ thì phải ở trong đó trước đã. |
| **Có bệnh** | VITA | Năm +9, một đợt sốt đi theo đoàn người vào đã giết hơn hai nghìn người ở Cấp 1. | Đứa bé bị từ chối vì chính cơn ho đã đưa nó tới đây. |
| **Quá tuổi, quá yếu** | LABORA | Hợp đồng tính theo số năm còn làm được. | Ba mươi mốt tuổi là già. |
| **Khu có tiền sự** | SENTINEL | Có khu từng giấu những toán cướp tàu thật. | Một người làm, cả khu chờ năm năm. |
| **Đã từng rời đi** | DOMUS | Tên bị xóa để không ai lĩnh hộ khẩu phần. | Trong sổ họ là người đã mất, và người đã mất thì không nộp đơn được. |

Tờ trả lời không ghi lý do nào trong số này. Nó chỉ ghi: *“Hồ sơ chưa phù hợp với định mức kỳ này.”* Năm bàn, mỗi bàn đóng một dấu, và không bàn nào nói không. Người ta cầm tờ giấy ấy ra ngoài, gấp lại cẩn thận, vì kỳ sau phải nộp kèm.

**Có một lý do không ai viết ra.** Cần có người đứng ngoài. Quặng rẻ vì ngoài đó không ai mặc cả nổi. Còn bên trong, mỗi khi có người than về hạn mức, thế nào cũng có người khác nói: *“Hay là ra trạm chờ mà ở?”* Câu ấy luôn được nói đùa.

*Nguồn. Khóa: các ngưỡng phiếu. Duyệt 1.2: trại tị nạn trong quá khứ của Mara. Đề xuất 0.1: số đơn, số suất, ba đường vào, giường của Selene, sáu lý do, đợt sốt Năm +9.*

### 1.5. Đưa vào cảnh

Đây là các móc có thể dùng. Chúng không thêm Arc và không thêm biến. Móc ở Arc II đã đưa vào `P04`, `B03` và `D01`. Các Arc khác chưa dùng.

- **Arc I.** Trên hành lang VITA có một người phụ nữ ngồi với đứa con đã khỏi, túi buộc sẵn. Ngày mai hết hạn giường. Cô xin Lyra tờ hướng dẫn uống thuốc, rồi xin thêm mấy tờ nữa cho cả làng.
- **Arc II.** Trong Xưởng 4 có sáu thợ hợp đồng từ Bên Ngoài. Họ không ký đình công, cũng không ký chống. Mất việc thì họ có ba mươi ngày. Dren tưởng họ hèn, cho tới khi có một dòng bảo vệ họ và họ ký ngay dưới tên anh.
- **Arc III.** Thane bỏ phiếu chống vì sợ một kho mở ra sẽ kéo cả ba trạm chờ về phía cổng. Nỗi sợ ấy có thật: Trạm chờ Bắc nằm gần đúng chỗ trại cũ của Mara. Trong tầng hầm Khu 7 có người từ đó vào. Nghe gió đổi tiếng, họ là người đầu tiên đi nhét giẻ vào khe cửa.
- **Arc IV.** Darius đưa Seraphine xem xấp giấy bảo lãnh. *“Con xé tờ này thì ngoài kia không ai bán cho ta một cân quặng nào nữa.”* Ở tiệm Marcus, có người mua kim khâu bằng nửa tháng lương để gửi về nhà.
- **Ending I.** Cổng không còn ai đếm. Người ở trạm chờ đi vào đúng lúc kho đang cạn. Họ là thêm miệng ăn, và cũng là những người duy nhất biết sống qua mùa đông mà không có điện.
- **Ending II.** Số suất tăng lên tám nghìn. Bản tin gọi đó là một bước tiến.
- **Ending III.** Người ta kéo cáp và dựng trạm `DREAM` ngay tại trạm chờ. Lần đầu tiên sau bốn mươi ba năm, không ai bị từ chối.

**Viết sao cho đúng.** Đừng dùng người ở trạm chờ để dạy nhóm Kael biết ơn, cũng đừng dùng họ để kết tội thành phố trong một câu. Cho họ một việc đang dở: vá túi, đổi chỗ trong hàng, tập cho con đọc đúng tên mình.

*Nguồn. Duyệt 1.2: phiếu của Thane ở Arc III, trại cũ của Mara. Đề xuất 0.1: toàn bộ các móc.*

---

## 2. Bảy địa điểm của chiến dịch

Mã cảnh theo ba đề cương [Arc I](../../02_Kich_ban_hien_co/UTOPIA_Arc_I_VITA_Scene_Outline_0.1.md), [Arc II](../../02_Kich_ban_hien_co/UTOPIA_Arc_II_LABORA_Scene_Outline_0.1.md) và [Arc III](../../02_Kich_ban_hien_co/UTOPIA_Arc_III_DOMUS_Scene_Outline_0.1.md). Arc IV–VI chưa có đề cương, nên phần của chúng lấy từ [gói nhân vật 1.2](../../02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/00_TONG_HOP_Character_Arc_1.2_De_xuat.md) và sẽ được chỉnh khi viết cảnh. Khi đề cương và tập này khác nhau về bố trí một căn phòng, theo đề cương.

### 2.1. Khoang ngủ Cấp 1 và Bệnh viện VITA · Arc I

**Đi qua.** Khoang ngủ `P01` · hành lang hậu cần `P02` · lối công nghiệp `P03` · cổng bệnh viện `P04` · phòng Nia `A01` · khu trị liệu `DREAM` `A02` · phòng trực của Thorne `A03` · khu tiếp nhận `A04` · phòng họp y đức `A05` · kho dữ liệu `B01` · hành lang cấp cứu `B02` · kho phụ tùng `B03` · phòng thử nghiệm `B04` · phòng Hội đồng bệnh nhân `B05` · trung tâm liên lạc `B06` · sảnh mổ, tầng kỹ thuật và cầu kính `C01`–`C04` · trạm khóa cục bộ `C05` · trước phòng ghép và lối về `D01`–`D04`.

**Không khí.** Khoang ngủ chật, máy quay đặt thấp, ánh sáng trắng xám. Tiếng máy từ chối Kael nhỏ hơn tiếng *tách* khi người hàng xóm mua gói cao hơn mở được cửa. Không có nhạc.

Bệnh viện là một nơi đang cứu người thật, đừng dựng nó thành hang ổ. Phòng Nia đầy nắng, và mã thuê bao in mờ trên kính cắt ngang vệt nắng ấy. Hành lang `B02` trắng gắt, Kael đứng nửa người trong bóng khi không trả lời được Mira tên là gì. Trận với Ysen Hale trên cầu kính dùng chính nhịp máy tim làm nhạc nền, và nhịp ấy vỡ mỗi khi điện tụt.

**Luật của chỗ này.** Dưới sàn `C02` có ba tuyến: điện dự phòng, làm mát, khóa truy cập. Máy tim của Nia dùng chung một phần lưới với trạm `DREAM`, nên phải chuyển tải xong mới được cách ly trạm. Ở trạm luôn thấy đồng hồ 20:00, tủ làm mát và công tắc ngắt dây.

**Vật nên có trong khung hình.** Vết sẹo nhấp đỏ trên cổ tay Kael. Bức vẽ sân trường và đôi giày của Nia. Khay dụng cụ mổ bị khóa. Tờ hóa đơn trên tay Elin Senn. Ổ khóa Orin vừa thay ở `P03`. Ổ đĩa bị rút nóng, dấu vết của Edda ở `B06`. Tấm bảng nứt kính của Rin.

**Đổi theo `MEDICAL_REDUNDANCY`.** *Thiếu:* tủ phụ tùng dán niêm phong đỏ, máy phát chớp tắt. *Đủ cục bộ:* kệ linh kiện có chữ ký của Orin và người hiệu chuẩn. *Bền vững:* một trạm bảo trì riêng sáng đèn cạnh cánh nam.

### 2.2. Trạm phân phối số 9 và Trạm y tế phụ số 4 · Đêm 47, bảy năm trước

**Đi qua.** Sân trước Trạm số 9 (20:43–21:15) · lối phía đông · trung tâm chỉ huy SENTINEL (21:08, rồi 05:36) · cổng Trạm y tế phụ số 4 (21:32) · bệnh viện khu nam (02:18). Theo [bản lưu cảnh Đêm 47](../../02_Kich_ban_hien_co/UTOPIA_Dem_47_Ban_luu_canh.md).

**Không khí.** Mưa nặng hạt. Màn hình quảng cáo hứa một cuộc sống xứng đáng, ánh sáng của nó loang trên mặt nhựa ướt, nơi vài trăm người đứng giơ mã khiếu nại. Không có tiếng súng. Chỉ có tiếng loa giải tán rít lên khiến người ta tưởng là súng, tiếng xe không người lái trượt phanh chắn mất lối thoát, và sau đó là tiếng mưa trên mái kính phòng cấp cứu.

**Luật của chỗ này.** Trạm chỉnh áp bên cạnh thật sự cấp điện dự phòng cho hai cơ sở y tế. Lý do của Thane là thật, và Kael đã đọc cảnh báo trước khi ký. Khi anh xin khôi phục quyền, lệnh bảo lãnh được duyệt ngay, nhưng một tuyến xe vẫn bị trạng thái phong tỏa cũ chặn lại mười bảy phút.

**Vật nên có trong khung hình.** Bảng dữ liệu của Mira. Bốn mươi bảy cổ tay cùng chuyển đỏ. Dòng *Chưa hoàn tất* nhấp nháy ngoài cửa trạm y tế. Dòng *Trật tự được khôi phục* lúc gần sáng, cạnh mã `47-19`.

### 2.3. Tổ hợp LABORA · Arc II

**Đi qua.** Quầy giao ca `P01` · cầu thang khu trọ `P02` · cổng kho của Taro `P03` · nhà thay đồ `P04` · sàn ép `A01` · phòng y tế xưởng `A02` · bếp tập thể `A03` · kho xuất `A04` · văn phòng Garrick `A05` · cổng chính `B01` · bàn phát thanh `B02` · bàn xếp lịch `B03` · phòng giữ đồ `B04` · sân giao hàng `B05` · sàn gang và lò ép `C01`–`C04` · bàn giao ca `D01` · xưởng bảo trì `D02` · bảng ca `D03` · bến xuất `D04`. Đấu trường Năng suất cũ chỉ ghé trong việc phụ `L-S03`.

**Không khí.** Dầm thép cao, sàn lưới gang hắt ánh cam của lò. Phòng y tế thì huỳnh quang xanh, sạch và im. Dưới tất cả là tiếng máy dập đều đặn nối thẳng từ cảnh cuối Arc I. Đấu trường cũ chỉ là một nhà kho cải tạo, vẫn còn bảng điểm ca cũ và những vết hàn vá trên sàn. Đừng dựng nó thành đấu trường La Mã.

**Luật của chỗ này.** Lò ép không được nguội quá bốn tiếng. Nếu nguội, bốn trăm người của phân xưởng bị trừ lương tự động, và nhiều người trong số đó đang trả phí bảo trì VITA bằng chính lương ấy. Gói cảm xúc ca đêm chạy qua `Seed`, không cần ghế. Xưởng của Orin chạy bằng điện tái chế và đồ cơ khí, không khóa từ xa được.

**Vật nên có trong khung hình.** Chậu dầu rửa khớp và bộ cờ-lê dẹt. Thẻ ca đã hủy có những vết khía của Orin. Chiếc nẹp vai lệch của Taro. Thẻ giấy nửa ca. Chiếc kẹp đỏ kẹp vào những dòng chưa ai nhận. Vỏ mô-đun cảm xúc còn ấm cạnh vệt máu khô, trên vai một người không hề thấy giận.

**Đổi theo `LABOR_AUTONOMY`.** *Thiếu:* lưới chắn SENTINEL ngoài cổng, tủ gói cảm xúc bị vét sạch. *Đủ cục bộ:* nút dừng riêng cho từng khung, có giờ nghỉ giữa kíp. *Bền vững:* trạm bảo dưỡng do thợ quản, hợp đồng tách tiền công khỏi phí y tế, tủ gói cảm xúc dán niêm chờ kiểm định.

### 2.4. Khu 7 và Khu 9 · Arc III

**Đi qua.** Bếp Khu 7 `P01` · trạm bơm của Kai `P02` · phòng học tạm hoặc trạm xá `P03` · sân giặt trên nóc kho `P04` · đường nhận hàng `A01`, `A02` · tầng hầm dưới lưới sắt `A03`, `A04` · phòng điều phối của Mara `A05` · các tuyến cứu trợ và chiếc thang sang Khu 9 `B01`–`B04` · cửa kho `B05` · sân Kho Lạnh số 7 `C01`–`C04` · bếp dã chiến và phòng máy bơm `D01`–`D04` · quảng trường kiểu mẫu `D05` · tiệm Marcus `D06`.

**Không khí.** Xanh thép, xám bê tông, tuyết mỏng. Người chơi đi qua cùng một tấm lưới sắt từ hai phía: trên là sân bốc hàng, dưới là giường ngủ của người ta. Gió rít qua khe cửa. Tiếng máy bơm chạy đều, và chính tiếng ấy còn lại một mình trong khoảnh khắc Kael ngồi im nếu mười hai người đã chết. Sáng hôm sau, quảng trường kiểu mẫu rất đẹp. Loa báo cắt bốn mươi phần trăm khẩu phần của riêng phân khu này, và cả trăm người tản đi cùng một nhịp chân. Ở ba góc sân, ba người không quen nhau lần lượt buột miệng đúng một câu: *“Cắt đi một chút cho nhẹ lòng.”*

**Luật của chỗ này.** Kho tự chạy được 72 giờ. Khủng hoảng do nhiều thứ cộng lại: bão từ ngoài vào, sổ nhân khẩu đã đóng băng từ lâu, phụ tùng LABORA chậm mấy tuần. Trạm chuyển tải ngầm thuộc Ban Hạ tầng Chung giữ nhật ký một nhánh làm mát trích riêng sang MNEMOS bốn năm trước. Đó là Mảnh 1 của Hồ sơ Voss, mở ở `D04`.

**Vật nên có trong khung hình.** Chiếc bát đẩy thêm từ gầm quầy. Dây vải buộc trên tay vịn. Tủ tranh kẹt bản lề, chỉ có Nia bên cạnh khi `NIA_STATUS` cho phép. Sổ bút chì và chiếc ca bốn vạch của dân tầng hầm, giống hệt chiếc ca trong ngăn bàn Mara. Mười hai suất khô trên nắp thùng, chỉ ở nhánh dãy ngoài không được cứu.

**Đổi theo `FOOD_BUFFER`.** *Thiếu:* kệ trống một nửa, hầm cài then. *Đủ cục bộ:* ống sưởi phụ của Kai dẫn hơi ấm xuống hầm. *Bền vững:* giàn rau dưới đèn tái chế và xe đẩy rau tươi. Rau chỉ xanh khi nhóm quay lại sau nhiều tuần, không bao giờ trong 72 giờ bão.

### 2.5. Khu chợ và tháp AURUM · Arc IV

**Đi qua.** Tiệm Marcus và sân bốc hàng có ba trụ thanh toán, nơi đấu với Corvus Bell · kho sau tiệm · xưởng sửa máy lạnh của Sora Lin · chợ đêm và bãi xe lạnh · các buồng `DREAM` lậu sau dãy kho cao cấp · tháp giao dịch của Darius Dune.

**Không khí.** Trên tháp là đá bóng và ánh đồng lạnh. Dưới chợ là đèn hổ phách, hơi súp, mái bạt ướt. Máy quét hóa đơn kêu dồn dập. Khi một tài khoản bị đóng băng, tiếng cửa cuốn hạ xuống nặng hơn mọi lời cảnh báo.

**Luật của chỗ này.** Mọi chuyến hàng cần AURUM xác nhận mới rời bãi. Buồng `DREAM` lậu vẫn cần dây, điện, làm mát và chỉ chạy được hai mươi phút.

**Vật nên có trong khung hình.** Biên lai giấy nhiệt đang phai trên mặt bàn ố nước của Sora Lin. Chiếc ghim AURUM Seraphine tháo ra cất vào túi. Cuốn sổ bìa xám, thứ sẽ tới tay Lyra và Kael qua Marcus nếu Seraphine không còn ở đó. Thiết bị đối soát cầm tay của cô.

**Đổi theo `CLEARING_BRIDGE`.** *Thiếu:* cửa cuốn kéo nửa, xe lạnh chết máy. *Đủ cục bộ:* một cuốn sổ đóng dấu của ba chủ kho đặt cạnh máy quét. *Bền vững:* bốn con dấu của trạm y tế độc lập, xưởng LABORA, kho DOMUS và mạng Marcus, cùng tiếng mặc cả buổi sáng.

### 2.6. Tổng hành dinh SENTINEL · Arc V

**Đi qua.** Trạm gác · hành lang phòng kính giữ nhân chứng · sảnh điều phối, chính căn phòng Kael đã ký trong Đêm 47 · phòng Thane và chiếc két sau bàn · kho bản cứng · cầu thang thoát hiểm phía sau kho.

**Không khí.** Sạch, thấp, không trang trí. Bản đồ hạ tầng hắt ánh lam lên mặt bàn thép xước. Giày đinh vang trong hành lang hẹp. Mưa gõ mái tôn, giống Đêm 47, chỉ khác là lần này Kael đứng ngoài mưa.

**Luật của chỗ này.** Kho bản cứng không nối mạng nên không ai xóa được từ xa. Trong kho có nhật ký mở tệp với mười bốn phút của Kael (03:58 → 04:12) và biên bản dòng tiền Lệnh 7. Bản gốc Hồ sơ Voss thì không ở đó, nó nằm trong két của Thane. Lyra cần cả hai.

**Vật nên có trong khung hình.** Dòng `ĐÃ XÁC THỰC BỞI KAEL RYN — 47/47` còn lưu trên màn hình cũ. Bản báo cáo Kael tự viết lúc 05:36. Tấm kính nứt khi tổ của Draxen đánh vào. Bìa nhựa đựng bản gốc, trang cuối ghi *3/4*. Hồ sơ chuyển tù nhân sang MNEMOS.

**Đổi theo `SENTINEL_REFORM`.** *Thiếu:* thép gai, loa giải tán, biển khiếu nại bị gỡ. *Đủ cục bộ:* lối cấp cứu sơn vạch xanh, bảng ghi số hiệu người trực. *Bền vững:* phòng tiếp khiếu nại, nơi mỗi lệnh cần hai chữ ký, một của sĩ quan và một của dân sự.

### 2.7. MNEMOS · Arc VI

**Đi qua.** Sảnh trị liệu · văn phòng Ilyana · hành lang dàn làm mát và cửa thép cách ly · trạm `DREAM` của Solen Vane · phân vùng bảo tồn mật của `Consciousness Matrix` · buồng kính nơi Dr. Voss nằm.

**Không khí.** Màn hình chia đôi. Một nửa là phòng máy lạnh màu lam, ống đồng bốc khói, đồng hồ 20:00 và đồng hồ nhiệt. Nửa kia là không gian trong phiên, ghép từ phòng làm việc cũ của gia đình Voss, có những khoảng thời gian bị cắt. Đồng hồ và dây cáp luôn ở trong tầm nhìn, để người chơi không bao giờ tưởng đây là phép thuật.

**Luật của chỗ này.** Phiên có 11 hoặc 12 người, tùy Seraphine còn đi cùng không. Core đẩy xung qua cáp trục làm dàn làm mát quá nhiệt. Kéo cần gạt thì xung tắt hẳn. Dr. Voss vẫn thở trong buồng kính. “Trở về” nghĩa là cắt liên kết để tỉnh lại trong thân thể ấy, không phải hồi sinh.

**Vật nên có trong khung hình.** Máy ghi âm của Dr. Voss, băng xước ở phút thứ bảy. Cuộn băng của Nolan trong hộp chì. Đồng hồ bấm giờ vạch đỏ trên tay Ilyana. Trang 4 với dấu thời gian lệch sáu tiếng.

**Đổi theo `DREAM_SAFEGUARD`.** *Thiếu:* trạm nối thẳng cáp trục, người bước ra cười giống nhau. *Đủ cục bộ:* hộp khóa cam và giấy đồng thuận ở một số trạm. *Bền vững:* mọi trạm lớn có khóa riêng, do đội Solen và kỹ thuật viên dân sự cùng giữ.

### 2.8. Thành phố Trung tâm, đáy tháp lạnh và khu phố mẫu ELYSIUM · Arc VII `[ĐỀ XUẤT 0.1]`

**Đi qua.** Kíp ăn và trạm bàn giao ca đáy tháp làm mát · cầu nối ba cụm hạ tầng · trạm `DREAM` có dây mở vào khu phố mẫu `ELYSIUM` · phòng sáu chiếc ghế của Hội đồng · hành lang Khóa Chống Nối Tầng và Buồng Lõi.

**Không khí.** Từ đáy tháp làm mát nhìn ngược lên, từng tầng đèn thành phố bật sáng lần lượt khi dòng nước lạnh dâng tới — quy mô đủ làm con người thấy mình bé nhỏ trước cỗ máy mình tự dựng. Trái ngược hoàn toàn, bước qua trạm có dây vào khu phố mẫu `ELYSIUM`, người chơi gặp một buổi sáng nắng ấm: chăn phơi ngoài ban công, con kênh nhỏ, hàng xóm đứng xem người ta khiêng cây đàn mắc ở khúc ngoặt cầu thang. Cuối cùng mới tới Buồng Lõi tối sạch, không trang trí, nơi mọi tiếng ồn đô thị lặng hẳn.

**Vật nên có trong khung hình.** Bảng ký bàn giao ca máy lạnh ở đáy tháp. Chiếc đĩa men xanh bên rá gạo trong căn bếp mẫu. Sáu chiếc ghế ngang nhau không ghế nào cao hơn. Khóa Chống Nối Tầng bằng kim loại nguội đặt ngay tầm tay Lyra.

### 2.9. Tuyến dân sự xuyên Arc: Hai mẹ con Khu 7 `[ĐỀ XUẤT 0.1]`

Một gia đình bình thường nối thẳng từ thành tựu của UTOPIA trên mặt đất tới câu hỏi cuối của `ELYSIUM` (giọng văn mẫu ở [Gõ cửa](../../02_Kich_ban_hien_co/DELUTOPIA_ELYSIUM_Go_cua_0.1.md)):

- **Arc I (`VITA`, phòng phục hồi cạnh `A01`–`A02`):** Người mẹ đang tập dùng đôi tay phục hồi kẹp chiếc thìa và nhặt sạn trong gạo; hạt gạo bị bóp vụn, hai mẹ con cùng cười rồi người con nhặt nốt trước khi đi làm. Khi nhóm quay lại sau cao trào (`D03`), đôi tay phục hồi hoạt động vững hơn và bà tập cài khuy áo cho con — không phủ nhận giá trị thật của VITA và không buộc tuyến này vào sinh tử của Nia. *(Đồng bộ bệnh sử: đôi tay phục hồi tốt nhờ gói can thiệp VITA, nhưng chứng thoái hóa vận động thân dưới/chi dưới không thuộc gói Cấp 1 vẫn tiếp tục tiến triển theo thời gian.)*
- **Arc III (`DOMUS`, bếp Khu 7 & trạm bơm):** Chứng suy yếu thân dưới khiến người mẹ dần phải nằm yên trên giường sát vách; dù đôi tay phục hồi vẫn khéo, vì nằm ngửa khó xoay người và giữ ấm hai tay dưới chăn nên bà quen co đầu gối lấy gót chân gõ vào chân vách gọi con. Người con xin mang phần cháo về cho mẹ (`P01`), ngủ gục trong ca trực ban ngày phụ canh bơm (`B03`, 06:00–16:00 ngày 3), rồi được đổi ca về căn hộ cạnh phòng mẹ vào tối `B04`. Trong đêm `B04–B05`, máy bơm ngừng hẳn và đồng hồ cơ ghi nhận giờ dừng. Gặp lại sau bão (`D01`), cô chỉ hỏi Kael máy bơm ngừng lúc mấy giờ — giữ kín hoàn toàn chi tiết đêm ấy cho tới [Gõ cửa](../../02_Kich_ban_hien_co/DELUTOPIA_ELYSIUM_Go_cua_0.1.md).
- **Hậu kỳ:** Ở Ending I (tùy chuẩn bị), hai mẹ con có thể phải chia ca trực để giữ máy khu phố. Ở Ending II, người mẹ nhận đôi tay đã hiệu chỉnh lại. Ở Ending III (`ELYSIUM`), mẹ sang trước sáu tuần và tự xin hệ thống thêm sạn vào gạo để thấy ngón tay mới còn nhặt được; rồi khi ranh giới bắt đầu rò, cả hai cùng sống lại đêm tiếng gót chân gõ vào vách từ hai phía đối diện.

*Nguồn mục 2. Khóa: Đêm 47, giới hạn của `DREAM`, tình trạng Dr. Voss chỉ đồng thuận liên kết hạn chế. Duyệt 1.2: tên nhân vật, tám biến, các mảnh Hồ sơ Voss, sổ bìa xám. Duyệt 30-12-2026: định hướng đại cảnh hạ tầng và khu phố mẫu `ELYSIUM`. Đề xuất 0.1: bố cục, ánh sáng, âm thanh, đạo cụ, mục 2.8 và tuyến hai mẹ con Khu 7.*

---

## 3. Ai sống thế nào

| | Cấp 2 | Cấp 1 | Cấp 0 | Ngoài sổ |
|---|---|---|---|---|
| **`Seed`** | Xanh. Hiếm khi bị hỏi giấy tờ. | Xanh, nhưng một kỳ phí trễ là vàng. | Bị cắt bớt: không vay mới, không vào Cấp 2. | Đỏ. Vẫn còn cơ thể, trí nhớ và ý chí. |
| **Chỗ ngủ** | Căn hộ có nắng, sưởi quanh năm. | Khoang thuê theo kỳ, hoặc căn hộ chật ở Khu 7, Khu 9. | Nhà trọ cũ quanh xưởng, khóa cơ. | Tầng hầm, kho kỹ thuật bỏ hoang. |
| **Khi ốm** | Gói trọn đời. `DREAM` đúng chuẩn. | Ghép được, nhưng quả tim là của VITA cho tới khi hết trả góp. | Không đủ tiền tái khám nên biến khỏi thống kê. | Bác sĩ dám bảo lãnh, hoặc trạm tự quản. |
| **Kiếm sống** | Bác sĩ, kỹ sư, kiểm toán viên. | Thợ nâng cấp, bảo vệ, tiểu thương. Lương bị trừ trước khi cầm. | Thợ tự do, người giao hàng ngoài hợp đồng. | Đổi công: vá ống, bốc hàng, sửa khóa. |
| **Sợ nhất** | Mất thứ cha mẹ họ đã đổi bằng cả chiến tranh. | Mất một ca làm. Ba ngày không lương là đủ rớt hạn mức. | Mất cái dụng cụ cuối cùng. | Bị quên, và bị người khác nói thay. |

### 3.1. Vì sao người ta bảo vệ UTOPIA

Những người đứng chắn trước nhóm Kael không bị tẩy não. Họ đã tính, và phép tính của họ đúng với đời họ.

- **Ở VITA**, có người sống thêm hơn hai mươi năm nhờ một quả tim ghép. Ysen Hale từng thấy con mình qua khỏi trong chính bệnh viện này, và cũng từng thấy người ta chết vì firmware bẻ khóa.
- **Ở LABORA**, Lena làm ba ca một ngày cho con học trường tốt. Kors Venn đứng dậy được nhờ khung trợ lực. Taro Vance căm Orin, và vẫn phải xin tăng ca để trả tiền khám cái vai Orin đánh gãy.
- **Ở DOMUS**, cuốn sổ khắt khe của Mara là lý do con họ chưa bao giờ phải cào đáy nồi.
- **Ở AURUM**, Marcus mở được tiệm nhờ một khoản vay duyệt đúng hạn. Corvus Bell đi thu nợ để mười tám hộ bên nhà vợ không bị tịch thu.
- **Dưới bóng SENTINEL**, người già ở Cấp 1 còn nhớ thời bệnh viện mất điện vì cướp.
- **Ở MNEMOS**, năm trăm bệnh nhân của nhóm Solen Vane còn sống nhờ hai mươi phút ấy.

*Nguồn. Khóa: thành tựu của sáu tập đoàn, địa vị Người Không Tồn Tại. Duyệt 1.2: các nhân vật và hoàn cảnh của họ. Đề xuất 0.1: bảng bốn cột.*

---

## 4. Các phe

Không phe nào là một khối. Trong mỗi tập đoàn và trong chính những người bị xóa đều có người muốn những điều trái ngược.

### 4.1. Người Bị Xóa

**Phe Cấp Tiến, Rin Ahn, khoảng 22–24 tuổi.** Rin muốn mọi sự thật được công khai, kể cả tên Kael. Anh giữ tấm bảng 47 hồ sơ của chị, tổ chức biểu tình và làm chứng. Anh không bao giờ tha thứ cho Kael, và không cần ai xin hộ. Điểm mù của anh là đôi khi muốn công bố ngay, trước khi những người như Lena hay một bệnh nhân van cũ kịp có đường lui.
- Arc I: hỏi tên chị ở `B02`, đòi công bố hợp đồng ở `D04`. Arc II: đòi Kael làm chứng, thúc Orin lên bục. Arc III–IV: báo tin về người của Edda, sớm hay muộn tùy Kael đã nhận trách nhiệm tới đâu. Arc V: nhân chứng, và có thể mất mạng. Arc VII, nếu còn sống: chất vấn lá phiếu ở Ending II, lập kho lưu trữ ở Ending I, giữ một trạm đã gạt cầu dao ở Ending III.

**Phe Tiếp Quản, Edda Vorn.** Edda không muốn bỏ độc quyền. Edda muốn quản nó giỏi hơn. Người của phe này sao firmware, gom hợp đồng, mua lại quỹ và trả tiền đúng hẹn, nên nhiều người thật lòng thấy họ dễ chịu hơn Rin. Điểm mù là chưa bao giờ hỏi những người được quản có muốn không.
- Arc I: sao firmware ở `B06`, làm bùng báo động trước trận Ysen. Arc II: trả hộ thợ một kỳ phí, đổi lấy chìa khóa quỹ ở `B04`. Arc IV: chào mua `CLEARING_BRIDGE` khi `CIVIL_MANDATE` *Thiếu*. Arc V: giành hồ sơ Đêm 47 với Rin để mặc cả một chiếc ghế. Arc VII: tranh quyền quản hạ tầng sau Ending I.

**Số đông còn lại.** Họ muốn cháo nóng, cửa đóng được và con sống qua mùa lạnh. Họ sửa ống, ghi sổ, tránh cả SENTINEL lẫn người đi chiêu mộ. Người giao bệnh án ở `P02`, bà cụ có ổ khóa mới ở `P03`, cô phụ bếp ở Khu 7 đều thuộc nhóm này. Họ hay bị người khác phát ngôn thay, kể cả bởi nhóm Kael.

### 4.2. Các tổ chức dân sự

- **Hội đồng bệnh nhân VITA** có ít nhất ba lập trường: tin VITA, muốn chuyển chuẩn ngay, và dùng thiết bị cũ nên sợ cả hai. Họ được giám sát thử nghiệm, đòi kiểm toán và cử người chứng kiến. Họ không có quyền bãi nhiệm Selene, và không bỏ phiếu thay cho ca mổ của Nia.
- **Thợ LABORA** chia ba. Nhóm giữ thu nhập có Kors và Lena. Nhóm đình công trẻ có Dren Kolar. Bên ngoài biên chế là các xưởng tự sửa quanh Orin.
- **Khu 7 và Khu 9.** Nhà Nia ở Khu 7. Kai, các hộ có sổ và đại diện tầng hầm cùng giữ Khu 7. Bram Tallow giữ Khu 9. Hai bên là đối thủ trước cửa kho, và có thể thành người đổi hàng cho nhau khi `FOOD_BUFFER` từ *Đủ cục bộ*.
- **Mạng tiểu thương** xoay quanh Marcus, có Sora Lin và mười tám hộ nhà vợ Corvus.

### 4.3. Hai nửa của SENTINEL

**Vela Korr**, Phó Chỉ huy Kiểm tra Nội bộ, tin rằng trật tự chỉ đứng được khi có người ngoài nhìn vào. Vela mang hồ sơ nội bộ tới phiên xử, và là Phó Chủ tịch dự khuyết đã đăng ký mã của ghế số 5.

**Draxen Mael**, Đội trưởng Tác chiến Đặc biệt, tin rằng để lộ Đêm 47 thì không còn ai sợ SENTINEL nữa. Phe của Draxen thủ tiêu Seraphine nếu cô một mình lần theo tiền Lệnh 7, và nhắm vào Rin ở Arc V.

Nếu Kael giết Thane khi `SENTINEL_REFORM` *Thiếu*, Draxen **chặn việc chuyển giao**. Draxen không có mã, nên không ngồi vào ghế được, chỉ khiến không ai khác ngồi được. Ghế số 5 bỏ trống, và Hội đồng không thể đủ sáu phiếu. Nếu Thane giữ lời hoặc rút lui, Draxen là người cản cửa Buồng Lõi ở Ending I.

### 4.4. Nhóm Kael và những người ở quanh

- **Kael Ryn** và **Lyra Voss** đi cùng nhau từ `P04` Arc I. **Orin Kade** là khách ở Arc I, vào nhóm từ Arc II. **Seraphine Dune** giúp từ xa ở Arc I–II, tới Khu 7 cuối Arc III, chiến đấu từ Arc IV.
- **Aris Thorne** mổ cho Nia, và có thể là người gửi tin nhắn nặc danh ở `P01`. **Dr. Ivo Park** đánh giá phương án bảo trì và chỉ nhận thử khi người tham gia được quyền rút lui. **Elin Senn** quyết định cùng bác sĩ, sau khi Nia được giải thích.
- **Ysen Hale**, nếu được thuyết phục bằng chứng cứ, giữ an toàn hành lang về sau, nhưng vẫn phản đối mở chuẩn tràn lan.
- **Kai** giữ nước, **Marcus** giữ hàng và sổ. **Solen Vane** là đối thủ ở Arc VI. Nếu đã thấy trang 4 và thấy Core vượt mặt Ilyana, anh giao mã Khóa Chống Nối Tầng và có thể giúp ở Arc VII.

Không ai trong số họ là người hâm mộ của nhóm. Họ giúp vì việc ấy cũng là việc của họ.

*Nguồn. Khóa: Rin, Edda, thẩm quyền Hội đồng bệnh nhân, tên và vai trò 16 nhân vật mở rộng. Duyệt 1.2: diễn biến từng Arc, hai nửa SENTINEL. Đề xuất 0.1: Ivo Park và Elin Senn trong từng cảnh.*

---

## 5. Khi các phe gặp nhau

### 5.1. Tra nhanh

| Cặp | Chuyện giữa họ |
|---|---|
| Hội đồng – Vela | Hội đồng cần Vela như một cái van xả. Vela theo Hiến chương và phản đối quỹ đen. |
| Hội đồng – Draxen | Dùng khi cần, sợ khi hết cần. |
| Hội đồng – Edda | Khinh là kẻ trộm công nghệ. Edda chỉ muốn ngồi vào chỗ họ. |
| Vela – Draxen | Một trong hai sẽ không còn ở SENTINEL. |
| Vela – Rin | Rin không tin bộ đồng phục. Vela vẫn giữ mạng cho Rin. |
| Draxen – Rin | Truy sát. |
| Draxen – Edda | Từng đụng độ, vẫn có thể mặc cả ngầm. |
| Rin – Edda | Công khai hồ sơ, hay giữ làm vốn mặc cả. Cũng là chuyện ai được nói thay Người Bị Xóa. |
| Dân sự – Rin | Cùng nỗi đau, nhưng không muốn thành khẩu hiệu. |
| Dân sự – Edda | Sợ một độc quyền mới. |
| Dân sự – SENTINEL | Hợp tác được khi cải cách đứng vững, sợ hãi khi không. |
| Kael – mọi người | Ai cũng dùng được anh trong chốc lát. Không ai nợ anh sự tha thứ. |

### 5.2. Bốn vết nứt của Arc VII

Mỗi kết thúc đều làm vỡ một điều gì đó giữa những người từng đứng cùng phía.

1. **Ai quản sau khi tháo mạng.** Ở Ending I, sáu tập đoàn mất công cụ điều phối trong một đêm. Edda đã có sẵn firmware, danh sách và người. Nếu `CIVIL_MANDATE` *Thiếu*, Edda thắng, vì sáng hôm sau chỉ có người của Edda tới sửa máy.
2. **“Ai cho anh quyền rút phích cắm của tôi?”** Người Cấp 2 và bệnh nhân van cũ không biết ơn. Mức sống lùi lại hàng chục năm dù chuẩn bị tốt đến đâu. Nếu Nia còn sống mà `MEDICAL_REDUNDANCY` *Thiếu*, nhà em cũng có quyền hỏi câu ấy.
3. **Điện cho `Matrix`.** Giữ được vài trăm ý thức nghĩa là Khu 7 và Khu 9 phải bớt sưởi. Ở mức *Đủ cục bộ*, chính các ý thức bên trong chọn ai ở lại, nhưng người bên ngoài vẫn phải trả tiền điện. Nếu tắt hết, Lyra, Kael và Solen sẽ mang chuyện đó theo cách khác nhau.
4. **Ghế giám sát và những ốc đảo.** Ở Ending II, Rin hoặc Orin hỏi Kael có thấy mình đang ký lại Đêm 47 không. Ở Ending III, những nơi đã gạt cầu dao vẫn nhớ, vẫn cãi nhau, và mỗi tháng vắng thêm vài người.

*Nguồn. Khóa: ba kết thúc. Duyệt 1.2: vai trò các phe ở Arc VII, `DREAM_SAFEGUARD` ba mức. Đề xuất 0.1: bảng tra nhanh, lời diễn đạt bốn vết nứt.*

---

## 6. Khi có bốn bản gốc còn thiếu

Đối chiếu tên các nhân vật mở rộng và tuổi bốn CEO với `Character 1.1` và `1.2`, thông số 12 người trong 20 phút với `Story 0.8`, và lời thoại Đêm 47 với kịch bản gốc. Danh sách bản gốc ở [PROJECT_PROGRESS](../../PROJECT_PROGRESS.md).
