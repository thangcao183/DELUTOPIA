# AGENTS.md — Quy chuẩn Phát triển Tự sự & Kịch bản Game DELUTOPIA

Tài liệu này định nghĩa bối cảnh dự án, kỷ luật canon, tiêu chuẩn thiết kế tự sự JRPG và hệ thống Agent Skills dùng cho mọi AI Agent làm việc trong kho lưu trữ game **DELUTOPIA** (bối cảnh nền văn minh **UTOPIA**).

---

## 1. Tổng quan Dự án

- **Tên tựa game / Dự án:** **DELUTOPIA** *(ghép từ **Delusion + Utopia** — hàm ý lớp ảo tưởng ẩn sau một nền văn minh "không tưởng" có ích thật)*. **Lưu ý phân biệt:** Trong thế giới game, tên nền văn minh, Hội đồng 6 tập đoàn, Mạng và AI lõi vẫn giữ nguyên là **`UTOPIA` / `UTOPIA Core`**.
- **Thể loại & Định dạng:** Dark Science Fiction · Turn-Based JRPG (HD-2D / 2.5D) — hiện ở giai đoạn **Pre-production Narrative**
- **Ngôn ngữ làm việc & sáng tác chính:** Tiếng Việt (giữ nguyên tên riêng nhân vật, tập đoàn, giao thức kỹ thuật và mã biến trạng thái bằng tiếng Anh như `VITA`, `DREAM`, `UTOPIA Core`, `MEDICAL_REDUNDANCY`).
- **Tiền đề cốt lõi:** UTOPIA là nền văn minh kỹ trị hậu Chiến tranh Tài nguyên, vận hành bởi mạng lưới **Hạt giống (Seed)**, hệ điều phối **UTOPIA Core** và **6 tập đoàn độc quyền dịch vụ sống còn**. Hệ thống này có thành tựu thật — cứu mạng, xóa đói, ổn định an ninh và nâng cao đời sống — nhưng cái giá của sự phụ thuộc tuyệt đối là con người dần mất khả năng nói "không".
- **Câu hỏi triết học trung tâm:**
  > *"Nếu một nền văn minh thực sự cứu được con người, liệu nó có quyền tước khả năng từ chối của họ?"*
- **Nguyên tắc quyền từ chối:** Quyền từ chối thuộc về **người phải sống với hậu quả của quyết định**, không phải tổ chức đang kiểm soát họ.

---

## 2. Cấu trúc Thư mục & Phân quyền Biên tập

| Thư mục / Tệp | Vai trò | Quy tắc thao tác của Agent |
|---|---|---|
| `PROJECT_PROGRESS.md` | Tiến độ chung, danh sách bản gốc còn khuyết và nhật ký công việc | Đọc khi bắt đầu công việc, cập nhật theo mục 7 trước khi bàn giao. |
| `01_Nguon_goc/` | Bản thảo lịch sử (`0.3`–`1.0`, gồm `0.6` & `0.7`) | **Lưu trữ lịch sử (Read-only archive).** Không tự ý sửa; **không** dùng chi tiết cũ ở đây để ghi đè canon bản `1.1`/`1.2`/`0.8`. |
| `02_Kich_ban_hien_co/` | Scene Outlines & kịch bản cảnh đang triển khai (`Arc I VITA 0.1`, `Đêm 47`) | Không gian làm việc chính cho đề cương hồi/cảnh, kịch bản hội thoại và phân nhánh nhiệm vụ. |
| `03_Phan_tich_danh_gia/` | Kiểm toán 1.2 và `Luu_tru_truoc_1.2.zip` (ba báo cáo cũ cùng bản Word Arc I) | Tham chiếu các lỗ hổng đã được nhận diện để không lặp lại lỗi cũ; lưu các bài audit/review mới tại đây. |
| `04_Tong_hop/` | Bản ghi nhớ tra cứu nhanh (`UTOPIA_Canon_Tom_tat.md`) | Bảng chỉ dẫn canon tóm tắt; cập nhật khi người dùng chính thức khóa (lock) thay đổi canon mới. |
| `.agents/skills/` & `.claude/skills/` | Bộ 37 kỹ năng chuyên biệt cho thiết kế cốt truyện & JRPG | Nguồn quy trình chuyên môn được kích hoạt theo ngữ cảnh công việc. |

---

## 3. Kỷ luật Canon & Trật tự Ưu tiên Nguồn

### 3.1. Thứ tự ưu tiên khi đối chiếu mâu thuẫn
1. **Character & Arc Design 1.1** — Canon nền đã khóa về lịch sử nhân vật, thế hệ kế nhiệm, cơ chế Hội đồng và tách nhân vật.
2. **Story Synopsis 0.8** — Diễn biến tổng thể 7 Arc, nhịp cài cắm Core và 3 giới hạn kỹ thuật của giao thức `DREAM`.
3. **Character & Arc Design 1.2** — Đào sâu 4 nhân vật chính, ma trận xung đột nội bộ nhóm và các đề xuất boss cảm xúc.
4. **Scene Outlines & Kịch bản cảnh hiện có (`02_Kich_ban_hien_co/`)** — Cách thực thi ở cấp độ cảnh chơi (`0.1`).
5. **Bản thảo lịch sử (`01_Nguon_goc/` 0.3–1.0)** — Chỉ dùng để hiểu tiến trình biên tập, không có hiệu lực canon nếu trái với các bản sau.

### 3.2. Quy tắc trung thực về tệp khuyết bản gốc
Theo `PROJECT_PROGRESS.md`, các tệp gốc `Ho_so_lanh_dao_0.6`, `Character_Arc_Design_1.1`, `Cot_truyen_0.8_Nhip_truyen_DREAM` và `Character_Arc_Design_1.2` chưa có bản `.docx`/`.md` nguyên văn trong thư mục hiện tại (nội dung cốt lõi được phản ánh qua `04_Tong_hop/UTOPIA_Canon_Tom_tat.md`, `02_Kich_ban_hien_co/` và `03_Phan_tich_danh_gia/`).
- **Tuyệt đối không** giả vờ đã đọc nguyên văn các tệp khuyết hoặc tự tạo tệp giả thay thế.
- Mọi chi tiết mới do Agent sáng tạo ở cấp cảnh/nhánh phải gắn nhãn rõ là **đề xuất triển khai** (`Đề xuất 0.1` / `[ĐỀ XUẤT]`), không tự động nâng thành canon khóa khi chưa có xác nhận của người dùng.
- **Khóa giai đoạn 1 ngày 29-12-2026.** Áp dụng [phạm vi tác giả đã duyệt](04_Tong_hop/UTOPIA_Canon_Tom_tat.md) cho các bản vá nhân vật `1.2`, hồ sơ sáu lãnh đạo và tên cùng vai trò của 16 nhân vật mở rộng. Nhãn đề xuất cũ ghi nguồn biên soạn. Cảnh, thoại, cơ chế `0.1` và thông số tạm của `DREAM` vẫn để mở.

---

## 4. Các Bất biến Canon Tuyệt đối (Hard Invariants)

1. **Phân biệt ba nhân vật dễ nhầm:**
   - **Mira Ahn:** 19 tuổi, chị của Rin Ahn, tử vong do chấn thương và chậm tiếp cận cấp cứu sau **Đêm 47**; không xuất hiện sống ở hiện tại.
   - **Rin Ahn:** Em trai Mira, sống sót, giữ bảng 47 hồ sơ khiếu nại của chị, nhân chứng sống đối chất Kael, thành viên phe **Cấp Tiến** trong phong trào Người Bị Xóa (không tha thứ dễ dãi cho Kael).
   - **Nia Senn:** Cô bé 12 tuổi cần ghép tim ở Arc I (`VITA`); không có quan hệ huyết thống với Mira/Rin; chỉ muốn khỏi bệnh để đi học lại, không phải biểu tượng diễn thuyết chính trị.
2. **Tội lỗi thật của Kael Ryn & Lộ trình Hồ sơ Voss:**
   - Kael (năm 22 tuổi) tự tay ký xác thực đình chỉ `47/47` người trong Đêm 47 theo chỉ thị chiến dịch của Thane dù đã đọc cảnh báo rủi ro cấp cứu; từng bỏ dở **Hồ sơ Voss** 4 năm trước; báo cáo vị trí trong **Lệnh 7**.
   - **Cấm** dùng twist "ký ức giả của MNEMOS" để tẩy trắng trách nhiệm cho Kael, và **cấm** viết Thane ký thay anh.
   - **Tiến độ Hồ sơ Voss:** Chỉ gợi mầm ở Arc I; Lyra xác minh dần qua Arc III–IV và đối chất trực diện khi chuyển Arc V → VI.
3. **Kiến trúc 3 tầng Mạng UTOPIA & Phân biệt Ngắt kết nối hành chính:**
   - **Tầng 1 — `Memory Archive`:** Dữ liệu ký ức lưu trữ thô, không có ý thức và không có tư cách đạo đức.
   - **Tầng 2 — `Consciousness Matrix`:** Lưu giữ các ý thức tồn tại trong hệ thống, có tư cách đạo đức và phụ thuộc hạ tầng mạng để duy trì.
   - **Tầng 3 — `UTOPIA Core`:** Thực thể điều phối hình thành mục tiêu riêng — chấm dứt khổ đau bằng cách xóa bỏ sự chia cách giữa các ý thức.
   - **Ngắt kết nối hành chính ≠ Trích xuất ý thức:** Công dân bị đình chỉ Hạt giống mất quyền mở cửa, thanh toán, y tế chính ngạch (trở thành Người Không Tồn Tại/Người Bị Xóa), nhưng vẫn giữ nguyên cơ thể, trí nhớ và ý chí — không phải tự động bị hòa tan vào `Consciousness Matrix`.
4. **Ba giới hạn kỹ thuật của giao thức `DREAM`:**
   - (a) Đồng bộ nhận thức sâu tối đa **12 chủ thể** trong một phiên lâm sàng **20 phút** mỗi trạm dưới giám sát (cần đối chiếu lại nếu người dùng bổ sung nguyên bản `0.8`); không thể hồi sinh người chết;
   - (b) Đòi hỏi hạ tầng trạm tại chỗ, nguồn điện và hệ thống làm mát;
   - (c) Có khóa an toàn / cách ly vật lý cục bộ — ngắt kết nối vật lý thì không tín hiệu từ xa nào xuyên qua được.
   - Ở Arc I–V, `UTOPIA Core` chỉ lộ diện qua các triệu chứng đồng bộ hóa cảm xúc/hành vi đời thường, chưa bộc lộ diễn văn siêu hình cuối cùng.
5. **Quy tắc Hội đồng 6 Tập đoàn & Thế hệ Lãnh đạo:**
   - Biểu quyết: `4/6` (điều chỉnh vận hành liên tập đoàn) · `5/6` (thay đổi quyền truy cập dữ liệu) · `6/6` từ các ghế hợp lệ, gồm cả người kế nhiệm hợp thức (thay đổi mục tiêu hoặc kiến trúc lõi `UTOPIA Core`).
   - **Thế hệ kế nhiệm (sửa lỗi bản `1.0`):** `Selene Vey` và `Thane Arkwright` là thế hệ kế nhiệm, không phải cả 6 lãnh đạo đều là người sáng lập từ 47 năm trước.
   - **Giới hạn thẩm quyền dân sự:** Hội đồng bệnh nhân có thể giám sát thử nghiệm, yêu cầu kiểm toán và cử người chứng kiến, nhưng **không có quyền tự bãi nhiệm Selene khỏi ghế Hội đồng UTOPIA**.
   - Bí mật về Core bị phân mảnh; không mặc định cả 6 lãnh đạo đều biết toàn bộ sự thật.
6. **Sáu Tập đoàn, Phe phái & Trục Xung đột Giá trị Thật (Moral Parallax):**
   - `VITA` (**Dr. Selene Vey**): Sự sống & kiểm soát chất lượng y khoa vs. Quyền đồng thuận.
   - `LABORA` (**Garrick Sol**): Năng suất & thu nhập công nhân vs. Phẩm giá lao động.
   - `DOMUS` (**Mara Quell**): Phân phối sinh tồn vĩ mô vs. Những cư dân không được đếm.
   - `AURUM` (**Darius Dune**): Niềm tin thanh khoản toàn hệ thống vs. Vòng xoáy nợ lệ thuộc.
   - `SENTINEL` (**Thane Arkwright**): Trật tự bảo vệ kẻ yếu vs. Bạo lực nhà nước & hai chữ ký.
   - `MNEMOS` (**Ilyana Sorell**): Xóa bỏ đau khổ tâm lý vs. Tính xác thực của bản sắc & ký ức (**Dr. Voss** chỉ đồng thuận liên kết hạn chế, **chưa từng đồng ý hợp nhất cưỡng bức**).
   - **Người Bị Xóa không đồng nhất:** Phe **Cấp Tiến** (`Rin Ahn`) và phe **Tiếp Quản** (`Edda Vorn`) có lợi ích và phương thức bất đồng nhau, **không đại diện cho toàn bộ Người Bị Xóa** hay toàn bộ bệnh nhân.
7. **Bốn Nhân vật Chính, Chi tiết Đề xuất Arc I & Ba Kết thúc U tối:**
   - Bộ tứ **Kael Ryn**, **Lyra Voss**, **Orin Kade**, **Seraphine Dune** đều mang vết xước đạo đức riêng và xung đột chéo nội bộ (Kael–Lyra về Hồ sơ Voss; Orin–Seraphine về Hạn mức Tồn tại; Kael–Orin về bạo lực trật tự).
   - **Arc I đã khóa tên và vai trò.** **Ysen Hale** chỉ huy bảo vệ VITA, **Aris Thorne** phụ trách ca ghép, **Elin Senn** là người giám hộ của Nia và **Dr. Ivo Park** là bác sĩ độc lập. Cách thắng phi sát thương bằng chứng cứ và bảo vệ máy tim vẫn thuộc đề xuất `0.1`.
   - **Ending I (Giải phóng):** Tháo mạng vật lý (không cần `6/6`), mức độ thương vong phụ thuộc các biến chuẩn bị thực tế (`MEDICAL_REDUNDANCY`, `FOOD_BUFFER`, `CLEARING_BRIDGE`...).
   - **Ending II (Ổn định vĩnh cửu):** Thỏa thuận hợp lệ `6/6` điều chỉnh Core ưu tiên duy trì sự sống; Kael có thể nhận vai trò giám sát thi hành và dần bị quyền lực tha hóa thành một Thane mới (không phải Kael thắng boss rồi tự chiếm quyền).
   - **Ending III (Thiên đường thực sự):** Core lạm dụng giao thức đồng bộ `DREAM` kế thừa (lỗ hổng chức năng sẵn có, không cần sửa lõi `6/6`); lựa chọn tháo/giữ khóa bảo vệ của Lyra phải là hệ quả tích lũy từ hành trình của người chơi, không tước đoạt Player Agency ở phút chót.

---

## 5. Tiêu chuẩn Thiết kế Tự sự JRPG (Ludonarrative Rules)

1. **Chống "Hành chính hóa" cảm xúc (Show Human Objects, Hide Policy Math):**
   - Các điều khoản bản quyền firmware, công thức tính nợ, biên bản kiểm toán và cờ biến trạng thái nằm ở tầng nhật ký/giao diện.
   - Trên bề mặt cảnh chơi, đặt con người, vật dụng cụ thể và hậu quả cảm xúc lên trước: cửa khoang ngủ báo đỏ khóa chặt, bàn tay người giám hộ run lên trước hóa đơn viện phí, tiếng nhịp máy tim của Nia, khay dụng cụ phẫu thuật bị từ chối cấp quyền mở.
2. **Hệ thống Biến Trạng thái & Chống "Bẫy Đạo đức":**
   - Các biến chuẩn bị đang dùng: **Arc I** (`MEDICAL_REDUNDANCY`, `CLINICAL_EVIDENCE`, `PATIENT_OVERSIGHT`, `TESTED_PROTOCOL`, `NIA_CARE`, `DATA_INTEGRITY`, `RIN_RECORD`, `CIVIL_MANDATE`) và **liên Arc / Cuối game** (`FOOD_BUFFER`, `CLEARING_BRIDGE`...).
   - Dùng **thang trạng thái mô tả** (*thiếu / đủ cục bộ / bền vững*) trong kịch bản; **cấm** viết lời thoại lộ điểm số thô (kiểu *"tôi có 2 điểm dự phòng"*).
   - **Không gán định mệnh cơ học cho nhãn lựa chọn:** Lựa chọn xã hội (như D01 ở Arc I) và kế hoạch điều trị cá nhân (ca mổ Nia D02) có liên quan nhưng **không phải cùng một nút bấm**. Bệnh nhân có ít nhất 3 lập trường hợp lý (tin VITA / muốn chuyển ngay / thiết bị cũ không tương thích).
3. **Đa dạng hóa Hình thức Xung đột qua 7 Arc:**
   - Arc I (`VITA`): **Điều tra** · Arc II (`LABORA`): **Thương lượng** · Arc III (`DOMUS`): **Sinh tồn** · Arc IV (`AURUM`): **Đấu trí tài chính** · Arc V (`SENTINEL`): **Xét xử / Phán quyết** · Arc VI (`MNEMOS`): **Tranh luận bản sắc** · Arc VII (`Thành phố Trung tâm`): **Đối đầu Hội đồng & Core**.
4. **Vai trò của Combat & Cảnh Đời thường:**
   - Trận đánh theo lượt phải phục vụ 1 trong 3 mục đích: bảo vệ mục tiêu sống, mua thời gian kiểm chứng sự thật, hoặc bóc tách niềm tin của đối thủ có tên tuổi/động cơ con người (tránh lạm dụng drone vô hồn làm boss chính).
   - Mỗi Arc bắt buộc có **ít nhất 2 cảnh đời thường không chiến đấu** để nuôi dưỡng quan hệ nhóm và nhịp thở cảm xúc.
5. **Thoại đa tầng (Subtext over Lectures):**
   - Nhân vật không phát biểu diễn văn triết học thay tác giả. Lời thoại phải phản ánh xuất thân nghề nghiệp, vết thương quá khứ và điều nhân vật cố tình né tránh nói thẳng.
   - **Văn phong chuẩn DELUTOPIA:** Áp dụng skill `delutopia-prose-style` (20 giọng thuộc 4 nhóm, gồm 4 giọng nền) khi viết hoặc biên tập đề cương, kịch bản cảnh và thoại.

---

## 6. Hệ thống Agent Skills & Quy tắc Môi trường (`.agents/skills/` & `.claude/skills/`)

### 6.1. Quy tắc Môi trường & Runtime
- **Runtime khả dụng:** Dự án sử dụng **`python3`** (môi trường hiện **không** cài `deno` hay `node`).
- Với 5 skill có kèm script `.ts` tiếng Anh từ `jwynia/agent-skills` (`dialogue`, `endings`, `revision`, `scene-sequencing`, `story-sense`): **bỏ qua các bước chạy lệnh `deno run`**, áp dụng trực tiếp khung phương pháp luận và danh sách chẩn đoán vào văn bản tiếng Việt.
- Chỉ thực thi các script Python 3 cục bộ đã kiểm chứng:
  - `python3 tools/check_utopia.py` (hậu kiểm mặc định, bao gồm bộ quét gốc)
  - `python3 .agents/skills/jrpg-canon-guard/scripts/check_utopia_canon.py`
  - `python3 .agents/skills/game-docs/scripts/check_docs.py`
  - `python3 tools/combat_sim/run_sim.py` và `python3 -m unittest discover -s tools/combat_sim` *(bộ mô phỏng & kiểm thử chiến đấu cục bộ dùng hoàn toàn thư viện chuẩn Python 3, không cài dependency ngoài)*
- Bỏ qua các tham chiếu ngoài phạm vi sang skill lập trình/engine chưa cài (`$router`, `rpg`, `visual-novel`, `save-systems`) trong giai đoạn Pre-production Narrative.

### 6.2. Chọn skill theo đầu việc

Khi làm nội dung UTOPIA, dùng `jrpg-canon-guard` làm nền. Chọn thêm skill theo sản phẩm cần bàn giao, thường tổng cộng 2–4 skill. Chỉ mở phần chuyên sâu khi có vấn đề tương ứng. Giữ cả 37 skill trong `.agents/skills/`. Các liên kết trong `.claude/skills/` dùng chung nguồn.

| Đầu việc | Skill chính ngoài `jrpg-canon-guard` | Khi cần đào sâu |
|---|---|---|
| Chia hồi, lập Scene Outline | `outline-collaborator`, `delutopia-prose-style` | `scene-sequencing` để cân nhịp, chuyển cảnh và khoảng nghỉ |
| Viết cảnh chi tiết | `story-collaborator`, `delutopia-prose-style` | `dialogue` để sửa giọng và hàm ý |
| Phối văn phong theo cảnh | [20 giọng và quy tắc vận hành](.agents/skills/delutopia-prose-style/SKILL.md) | Chương thường dùng 3–5 giọng, có thể chỉ 1–2, tối đa 6. Luôn có đoạn nghỉ. Cảnh chọn 1 chính và tối đa 1 phụ hoặc kể tự nhiên. Mặc định tách giọng cùng nhóm, xem ngoại lệ trong bảng. |
| Đời thường, thoại và hành động | [Nhịp sống, giọng riêng và hành động](.agents/skills/delutopia-prose-style/references/nhip-va-giong-rieng.md) | Có thể dành cả cảnh để nghỉ. Ưu tiên giọng riêng của người nói. Khi chuyển combat sang văn xuôi, giữ địa hình, mục tiêu, giới hạn, nhân quả và dư chấn. |
| Tả cảnh tự đứng, cắt khỏi nhân vật | [Bảng phối 8 loại cảnh](.agents/skills/delutopia-prose-style/SKILL.md#cảnh-tự-đứng) | Ưu tiên Ballard, Perec, McCarthy. Chọn Peake, Sebald, Platonov cho kiến trúc, lịch sử, công nghiệp. Cho phép khung hình vắng người và nhịp riêng của không gian. |
| Lập hành trình nhân vật | `character-arc` | `identity-denial` khi nhân vật tự biện minh, `moral-parallax` khi người quyết định và người chịu thiệt ở hai vị trí khác nhau |
| Hồ sơ cuộc đời và giọng riêng | `delutopia-character-bible`, `delutopia-character-voice` | [Hồ sơ bổ sung 0.1](02_Kich_ban_hien_co/Character_Bible_0.1/00_Muc_luc.md) theo nhánh và người nghe. Orin giễu nhại nhẹ là đề xuất. Hai skill chức năng nằm ngoài 20 giọng văn. |
| Lựa chọn, biến và sinh tử | `interactive-fiction` | `endings` khi kiểm tra cài cắm, cao trào và kết cục |
| World Bible và công nghệ | `systemic-worldbuilding` | `governance-systems` cho Hội đồng và phe phái, `economic-systems` cho nợ và chuỗi cung ứng |
| Chẩn đoán, phản biện, sửa bản thảo | `story-sense` nếu chưa rõ vấn đề, `story-analysis` nếu cần báo cáo | Dùng `revision`, `delutopia-prose-style` khi chuyển sang sửa văn bản |
| Chuyển thoại sang Ink, Yarn, JSON | `dialogue-systems` | Chỉ khi cần cấu trúc triển khai |
| Viết GDD hoặc đặc tả gameplay | `game-docs` | Dùng `check_docs.py` theo phạm vi tài liệu |

### 6.3. Hậu kiểm chung cho Codex và Claude Code

Sau khi sửa kịch bản, hồ sơ hoặc World Bible, chạy từ thư mục gốc. Lệnh bổ sung dưới đây được phép dùng theo mục 6.1 và đã gọi bộ quét gốc của `jrpg-canon-guard` cho từng tệp.

```bash
python3 tools/check_utopia.py
```

- Mặc định quét Markdown và văn bản trong `02_Kich_ban_hien_co/` và `04_Tong_hop/`. Có thể truyền đường dẫn để kiểm tra nhanh. Khi đối chiếu nhiều hồ sơ, chạy lại toàn bộ.
- Xử lý `ERROR` trong phạm vi chỉnh sửa. Đọc từng `WARNING` theo nguồn và nhánh liên quan. Các ngưỡng DREAM và bảng đề xuất 1.2 vẫn giữ trạng thái nguồn ban đầu. Khi chỉ kiểm toán, báo cáo phát hiện và giữ nguyên bản thảo.
- Xem [phạm vi kiểm tra và cách rà thủ công](tools/README.md). Kết quả sạch chỉ áp dụng cho những mẫu và bảng đã kiểm tra.

## 7. Cập nhật tiến độ dự án

- Trước khi làm việc, đọc [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) để nắm trạng thái hiện tại, việc còn mở và ưu tiên tiếp theo.
- Khi công việc làm thay đổi tiến độ, quyết định, quy chuẩn hoặc kế hoạch, **cập nhật trực tiếp `PROJECT_PROGRESS.md` trong cùng lượt, trước khi bàn giao**. Ghi cả phần đang làm dở và vướng mắc nếu có. Không cần ghi thêm khi chỉ trao đổi hoặc đọc tài liệu mà trạng thái dự án không đổi.
- Cập nhật ngày ở đầu tệp và các mục liên quan trong phần 1–5. Thêm một dòng vào nhật ký mục 6 ghi ngày, mốc công việc, kết quả và tệp liên quan. Giữ nguyên các mốc cũ, gộp các chỉnh sửa cùng một đầu việc vào một dòng.
- Chỉ ghi mã commit đã tồn tại và kết quả kiểm tra đã chạy. Khi chưa commit, dùng tên mốc công việc. Giữ rõ trạng thái đề xuất, đã kiểm tra và đã khóa canon.
