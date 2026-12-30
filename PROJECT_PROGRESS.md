# DELUTOPIA — Tiến Độ Dự Án (Pre-production Narrative)

> **Tên tựa game:** **DELUTOPIA** *(Delusion + Utopia)* · **Thế giới nội tại:** **`UTOPIA` / `UTOPIA Core`**  
> **Thể loại:** Dark Science Fiction · Turn-Based JRPG (HD-2D / 2.5D)  
> **Giai đoạn hiện tại** · Tiền sản xuất tự sự · Đã chấp nhận kết quả Đợt 1 (3 Arc đầu I–III), vá xong 6 mục cho Arc II–III `0.2` (và đồng bộ Tập 3 World Bible) và hoàn tất **Đợt 2a — Arc IV (`AURUM`) bản viết lại độc lập `0.2`**; đang dừng chờ tác giả duyệt Arc IV trước khi chuyển sang Arc V–VII và Combat `0.2`.
> **Cập nhật lần cuối:** `30-12-2026` · **Mốc Git gần nhất:** `9149bf5` (`main`)
> **Hậu kiểm canon (`python3 tools/check_utopia.py`):** `41 tệp, 0 ERROR, 0 WARNING` · **Kiểm tra liên kết:** `0 liên kết hỏng`

---

## 1. Tổng Quan Tiến Độ Theo Giai Đoạn

| Giai đoạn | Tiến độ | Trạng thái | Ghi chú chính |
|---|---:|---|---|
| **0. Quy chuẩn, lưu trữ & công cụ kiểm định** | `100%` | Hoàn tất | `AGENTS.md`, `CLAUDE.md`, 19 Agent Skills (gồm `delutopia-prose-style`), `tools/check_utopia.py`, kho lưu trữ lịch sử `01_Nguon_goc/` (chỉ đọc). |
| **1. Canon nền, Kiểm toán & Hồ sơ nhân vật 1.2** | `100%` | **Đã khóa ngày 29-12-2026** | Tác giả duyệt các bản vá nhân vật, hồ sơ 6 lãnh đạo và tên cùng vai trò của 16 nhân vật mở rộng. Đối chiếu 4 bản gốc khi có theo mục 4. |
| **2. UTOPIA World Bible (`0.4.1` — 8 tập)** | `100%` | **Đã chấp nhận làm nền thế giới** | Nền thế giới đã chốt hướng, không mở rộng thêm tập mới. |
| **3. Hệ thống Chiến đấu & Scene Outline 7 Arc** | `90%` *(Xong độc lập 4/7 Arc: I–IV)* | Chờ duyệt Arc IV | Đã chấp nhận kết quả Đợt 1 (`Arc I–III 0.2`) và vá đủ 6 mục cuối cho Arc II–III; vừa hoàn tất **Đợt 2a — Arc IV (`AURUM`) `0.2`** (24 cảnh độc lập, Cyberpunk Noir, Chợ Cải Tạo Đêm, 6 giờ ngừng xác nhận của Darius, `The Echo`, trận 4 thành viên Corvus Bell, 7 trường hợp Seraphine & 8 đường thử). Đợi duyệt Arc IV trước khi sang Arc V–VII và Combat `0.2`. |
| **4. Kịch bản cảnh chi tiết (Scene Script)** | `~10%` | Chưa chuyển tiếp | Xong mẫu `Đêm 47` (`0.2`) và `Gõ cửa`; tạm hoãn viết tiếp cho tới khi duyệt xong các đợt Scene Outline & Combat `0.2`. |
| **5. GDD, Đặc tả hệ thống & Hội thoại (Ink/Yarn/JSON)** | `0%` | Chưa bắt đầu | Thực hiện sau khi hoàn tất kiểm toán và chốt từng đợt ở giai đoạn 2–3. |

---

## 2. Chi Tiết Hạng Mục Đã Hoàn Thành & Đang Triển Khai

### 2.1. Nền tảng, Quy chuẩn & Hậu kiểm

- [x] Codex và Claude Code cùng đọc tệp này trước khi làm việc và ghi nhận thay đổi tiến độ trước khi bàn giao theo [mục 7 của AGENTS.md](AGENTS.md).

| Hạng mục | Tệp / Thư mục | Trạng thái |
|---|---|---|
| Quy chuẩn tự sự, bất biến canon & chọn skill | [AGENTS.md](./AGENTS.md) · [CLAUDE.md](./CLAUDE.md) | Đang áp dụng |
| Bản ghi nhớ tra cứu canon | [UTOPIA_Canon_Tom_tat.md](./04_Tong_hop/UTOPIA_Canon_Tom_tat.md) | Đang áp dụng |
| Cốt truyện tổng thể hợp nhất (đồng bộ `0.6`, `0.7`, `1.2` & Arc I–III) | [DELUTOPIA_Cot_truyen_Tong_the.md](./04_Tong_hop/DELUTOPIA_Cot_truyen_Tong_the.md) | Hoàn tất bản tổng hợp duy nhất. Đã viết lại lời kể ngày 29-12-2026, dữ liệu kỹ thuật dồn về cuối mỗi Arc |
| Hồ sơ 6 Lãnh đạo Hội đồng UTOPIA (mục lục + 6 tệp rời, đã duyệt `[ĐỀ XUẤT MỞ RỘNG]`) | [00_INDEX_Ho_so_Lanh_dao.md](./04_Tong_hop/Ho_so_Lanh_dao/00_INDEX_Ho_so_Lanh_dao.md) | Đã khóa 6 hồ sơ. Chờ đối chiếu bản gốc `Ho_so_lanh_dao_0.6` khi có. |
| Lưu trữ bản thảo lịch sử (`0.3`–`1.0`, gồm `0.6` & `0.7`) | `01_Nguon_goc/` | Lưu trữ *(read-only)* |
| Công cụ kiểm định canon tự động (Python 3) | [tools/check_utopia.py](./tools/check_utopia.py) · [tools/README.md](./tools/README.md) | Hoạt động (`0 ERROR / 0 WARNING`) |
| Bộ 19 Agent Skills chuyên biệt (gồm `delutopia-prose-style`) | `.agents/skills/` · `.claude/skills/` | Sẵn sàng |

### 2.2. Kiểm toán và hồ sơ nhân vật 1.2 đã khóa

Ngày 29-12-2026, tác giả duyệt các bản vá nhân vật 1.2, sáu hồ sơ lãnh đạo và [16 tên cùng vai trò ở mục 3.2](./02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/00_TONG_HOP_Character_Arc_1.2_De_xuat.md). Arc I đã có **Elin Senn**, người giám hộ của Nia, và **Dr. Ivo Park**, bác sĩ độc lập. Giữ nguyên tên thư mục và nhãn biên soạn cũ để các liên kết và lịch sử đề xuất vẫn tra được.

| Hạng mục | Tệp | Trạng thái |
|---|---|---|
| Tổng kiểm toán cốt truyện `1.2` & lưu trữ báo cáo cũ | [UTOPIA_Kiem_toan_Cot_truyen_1.2.md](./03_Phan_tich_danh_gia/UTOPIA_Kiem_toan_Cot_truyen_1.2.md) · `03_Phan_tich_danh_gia/Luu_tru_truoc_1.2.zip` | Hoàn tất kiểm toán |
| Sáu quyết định cốt truyện, tám câu hỏi nhỏ và hai quyết định World Bible | [UTOPIA_Quyet_dinh_can_chot_29-12-2026.md](./03_Phan_tich_danh_gia/UTOPIA_Quyet_dinh_can_chot_29-12-2026.md) | Đã duyệt và áp dụng tất cả |
| Quyết định giai đoạn 1 và danh sách nhân vật | [00_TONG_HOP_Character_Arc_1.2_De_xuat.md](./02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/00_TONG_HOP_Character_Arc_1.2_De_xuat.md) | Đã khóa trong phạm vi trên |
| Hồ sơ Kael Ryn & Lyra Voss | [01_Ho_so_Kael_Lyra.md](./02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/01_Ho_so_Kael_Lyra.md) | Đã vá & đồng bộ Khu 9 |
| Hồ sơ Orin Kade & Seraphine Dune | [02_Ho_so_Orin_Seraphine.md](./02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/02_Ho_so_Orin_Seraphine.md) | Đã tách điều kiện bảo vệ ở Đường 2 và kiểm tra việc chuyển sổ sang Arc V |
| Ma trận xung đột 6 cặp & 6 Camp Beats | [03_Ma_tran_Xung_dot_Nhom.md](./02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/03_Ma_tran_Xung_dot_Nhom.md) | Đã vá & đồng bộ Khu 9 |
| Đào sâu Mara Quell, Ilyana Sorell & Hội đồng | [04_Dao_sau_Mara_Ilyana_va_Hoi_dong.md](./02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/04_Dao_sau_Mara_Ilyana_va_Hoi_dong.md) | Đã vá đồng bộ |
| Ma trận Boss cảm xúc 7 Arc & Biến 2 tầng HD-2D | [05_Boss_Cam_xuc_va_Bieu_hien_Bien.md](./02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/05_Boss_Cam_xuc_va_Bieu_hien_Bien.md) | Đã rà 18 tổ hợp của Rin, 3 trạng thái của Thane và quyền ký ghế số 5 |

### 2.3. UTOPIA World Bible (`0.4` — 8 tập)

| Tập | Nội dung | Tệp | Trạng thái |
|---|---|---|---|
| Mục lục | Hướng dẫn tra cứu 8 tập theo vai trò sản xuất & bảng nguồn tới `30-12-2026` | [00_INDEX_UTOPIA_World_Bible.md](./04_Tong_hop/World_Bible/00_INDEX_UTOPIA_World_Bible.md) | Hoàn tất `0.4` |
| Tập 1 | Lịch sử, di sản chiến tranh, mốc dữ liệu Năm 0 của Core, niên biểu Năm -12 → 47 & Downtime Calendar | [01_Lich_su_va_Dong_thoi_gian.md](./04_Tong_hop/World_Bible/01_Lich_su_va_Dong_thoi_gian.md) | Hoàn tất `0.4` |
| Tập 2 | `Seed`, Mạng 3 tầng, `Core`, `DREAM`, `ELYSIUM` (tên duyệt, 4 nút thắt công suất, nghịch lý 13,7 triệu, 2 công tắc Ending III, tranh luận cộng đồng `Matrix`) | [02_Cong_nghe_Mang_va_DREAM.md](./04_Tong_hop/World_Bible/02_Cong_nghe_Mang_va_DREAM.md) | Hoàn tất `0.4` |
| Tập 3 | Thành phố 4 tầng & hạ tầng khổng lồ, 8 địa điểm HD-2D, tuyến hai mẹ con Khu 7 & phe phái | [03_Dia_ly_Xa_hoi_va_Phe_phai.md](./04_Tong_hop/World_Bible/03_Dia_ly_Xa_hoi_va_Phe_phai.md) | Hoàn tất `0.3` |
| Tập 4 | Thể chế Hội đồng (`4/6–5/6–6/6`), kinh tế 6 tập đoàn, 3 dòng trang bị & hóa đơn 13,7 triệu `ELYSIUM` | [04_Hoi_dong_va_Kinh_te_6_Tap_doan.md](./04_Tong_hop/World_Bible/04_Hoi_dong_va_Kinh_te_6_Tap_doan.md) | Hoàn tất `0.4` |
| Tập 5 | Từ điển, đời sống hai phía (mặt đất & `ELYSIUM`), triệu chứng Core, sửa hậu kỳ Nolan & 3 hậu kỳ HD-2D | [05_Tu_dien_HD2D_va_Doi_song.md](./04_Tong_hop/World_Bible/05_Tu_dien_HD2D_va_Doi_song.md) | Hoàn tất `0.4` |
| Tập 6 | Chiến đấu hậu sinh học, nền tảng chiến trường `ARGUS`, 4 nhóm di sản tiền chiến, 3 dòng trang bị & tách `Break Sync` / `Physical Isolation` / `Emergency Exit` | [06_Chien_dau_Hiem_nguy_va_Di_san_Chien_tranh.md](./04_Tong_hop/World_Bible/06_Chien_dau_Hiem_nguy_va_Di_san_Chien_tranh.md) | Nâng cấp sâu `0.4` `[ĐỀ XUẤT]` |
| Tập 7 | Hệ sinh thái 30–40h JRPG: Biopunk `VITA`, hậu nhân loại & đồng vận `LABORA`, vực lọc `DOMUS`, chiến trường `ARGUS` & 5 thực thể nhận thức có phân loại bản thể | [07_Ke_dich_va_Dai_canh_7_Arc.md](./04_Tong_hop/World_Bible/07_Ke_dich_va_Dai_canh_7_Arc.md) | Nâng cấp sâu `0.4` `[ĐỀ XUẤT]` |
| Tập 8 | Con người hậu sinh học (10 chương) & 12 vấn đề xã hội–pháp lý `ELYSIUM`, nghịch lý trải nghiệm vô hạn & người công nhân cuối cùng | [08_Con_nguoi_Hau_sinh_hoc_va_Xa_hoi_ELYSIUM.md](./04_Tong_hop/World_Bible/08_Con_nguoi_Hau_sinh_hoc_va_Xa_hoi_ELYSIUM.md) | Mới `0.4` `[ĐỀ XUẤT]` |

### 2.4. Bộ Hồ Sơ 6 Lãnh Đạo Hội Đồng UTOPIA (`04_Tong_hop/Ho_so_Lanh_dao/`)

| Tệp | Nội dung | Tập | Trạng thái |
|---|---|---|---|
| Mục lục & Động lực Hội đồng | Bảng 3 thế hệ, 5 nguyên tắc thể chế, sơ đồ Mermaid, ma trận 6 cặp & lập trường Arc VII | [00_INDEX_Ho_so_Lanh_dao.md](./04_Tong_hop/Ho_so_Lanh_dao/00_INDEX_Ho_so_Lanh_dao.md) | Hoàn tất `1.2-synth` |
| **01** | **Dr. Selene Vey** (`VITA` · Arc I — Điều tra; đã duyệt `[ĐỀ XUẤT MỞ RỘNG]`) | [01_Selene_Vey_VITA.md](./04_Tong_hop/Ho_so_Lanh_dao/01_Selene_Vey_VITA.md) | Hoàn tất `1.2-synth` |
| **02** | **Garrick Sol** (`LABORA` · Arc II — Thương lượng; đã duyệt `[ĐỀ XUẤT MỞ RỘNG]`) | [02_Garrick_Sol_LABORA.md](./04_Tong_hop/Ho_so_Lanh_dao/02_Garrick_Sol_LABORA.md) | Hoàn tất `1.2-synth` |
| **03** | **Mara Quell** (`DOMUS` · Arc III — Sinh tồn; đồng bộ `04` & `Arc III 0.1`) | [03_Mara_Quell_DOMUS.md](./04_Tong_hop/Ho_so_Lanh_dao/03_Mara_Quell_DOMUS.md) | Hoàn tất `1.2-synth` |
| **04** | **Darius Dune** (`AURUM` · Arc IV — Đấu trí tài chính; đã duyệt `[ĐỀ XUẤT MỞ RỘNG]`) | [04_Darius_Dune_AURUM.md](./04_Tong_hop/Ho_so_Lanh_dao/04_Darius_Dune_AURUM.md) | Hoàn tất `1.2-synth` |
| **05** | **Thane Arkwright** (`SENTINEL` · Arc V — Xét xử / Phán quyết; đã duyệt `[ĐỀ XUẤT MỞ RỘNG]`) | [05_Thane_Arkwright_SENTINEL.md](./04_Tong_hop/Ho_so_Lanh_dao/05_Thane_Arkwright_SENTINEL.md) | Hoàn tất `1.2-synth` |
| **06** | **Ilyana Sorell** (`MNEMOS` · Arc VI — Tranh luận bản sắc; đồng bộ `04` & `World Bible`) | [06_Ilyana_Sorell_MNEMOS.md](./04_Tong_hop/Ho_so_Lanh_dao/06_Ilyana_Sorell_MNEMOS.md) | Hoàn tất `1.2-synth` |

---

## 3. Bảng Theo Dõi Kịch Bản Qua 7 Arc, Chiến Đấu & Hồi Tưởng

| Chặng | Tập đoàn / Bối cảnh | Hình thức xung đột | Đối thủ chính và cơ chế thử | Tệp hiện có | Quy mô & Trạng thái |
|---|---|---|---|---|---|
| **Hệ thống** | Chiến đấu, Trang bị & Phép thử | 6 chỉ số · 3 dòng trang bị · Phối hợp phiên sâu | Phép thử trên giấy trận Kors & sân kho + 3 đường rìa | [DELUTOPIA_He_thong_Chien_dau_0.1.md](./02_Kich_ban_hien_co/DELUTOPIA_He_thong_Chien_dau_0.1.md) | **Xong bản thử `0.1` `[ĐỀ XUẤT]`** (kiểm chứng Build A Phản công vs. Build B Giữ tải). |
| **Hồi tưởng** | `SENTINEL` · Đêm 47 | Bi kịch quá khứ | *(Không chiến đấu)* | [UTOPIA_Dem_47_Kich_ban_0.2.md](./02_Kich_ban_hien_co/UTOPIA_Dem_47_Kich_ban_0.2.md) · [Bản lưu gốc](./02_Kich_ban_hien_co/UTOPIA_Dem_47_Ban_luu_canh.md) | **Xong Kịch bản chi tiết `0.2`** (8 cảnh HD-2D áp dụng `delutopia-prose-style`, đã duyệt ngày `30-12-2026`). |
| **Arc I** | `VITA` · Bệnh viện Trung tâm | **Điều tra** | **Ysen Hale** · Giếng Nuôi Tạng Sâu & Khu Mô Bỏ Ngỏ | [DELUTOPIA_Arc_I_VITA_Scene_Outline_0.2.md](./02_Kich_ban_hien_co/DELUTOPIA_Arc_I_VITA_Scene_Outline_0.2.md) · [Bản 0.1](./02_Kich_ban_hien_co/UTOPIA_Arc_I_VITA_Scene_Outline_0.1.md) | **Đã chấp nhận hướng & vá đủ 5 mục `0.2`** · `B02` độc lập `B05`, rõ đánh đổi `C03–C04`, tách nhịp Giếng Nuôi Tạng, đồng bộ bệnh sử mẹ con Khu 7. |
| **Arc II** | `LABORA` · Phân xưởng Ép 4 | **Thương lượng** | **Kors Venn** · Hầm Ép Đồng Vận & `ATLAS` | [DELUTOPIA_Arc_II_LABORA_Scene_Outline_0.2.md](./02_Kich_ban_hien_co/DELUTOPIA_Arc_II_LABORA_Scene_Outline_0.2.md) · [Bản 0.1](./02_Kich_ban_hien_co/UTOPIA_Arc_II_LABORA_Scene_Outline_0.1.md) | **Đã chấp nhận & vá hoàn chỉnh `0.2`** · Bảng 3.1a/3.1b tách rõ 1 hành động chính/người/vòng + hiệu ứng nâng cấp + phản ứng ngoài lượt (sửa xong Build B `C04` V1), nhật ký Edda & mở rộng `L-S03`. |
| **Arc III** | `DOMUS` · Kho Lạnh Khu 7–9 | **Sinh tồn** | **Bram Tallow** *(6/7/8 lượt, không thanh HP)* · Vực lọc `LEVIATHAN` | [DELUTOPIA_Arc_III_DOMUS_Scene_Outline_0.2.md](./02_Kich_ban_hien_co/DELUTOPIA_Arc_III_DOMUS_Scene_Outline_0.2.md) · [Bản 0.1](./02_Kich_ban_hien_co/UTOPIA_Arc_III_DOMUS_Scene_Outline_0.1.md) | **Đã chấp nhận & vá đủ 5 mục `0.2`** · Đồng bộ giờ tuyến Khu 7 (`B03` ngày 3 → `B04` về nhà → đêm `B04–B05` máy ngừng → `D01` không spoil bịt tai), chuẩn hóa `KAI_RELIEF_READY`, khôi phục đầy đủ luật §4.2, làm rõ quyền từ chối của Kai & lợi ích vật chất khóa kho. |
| **Arc IV** | `AURUM` · Sàn & Tiệm Marcus | **Đấu trí tài chính** | **Corvus Bell** *(3 Trụ Thanh toán)* · Chợ Cải Tạo Đêm & `The Echo` | [DELUTOPIA_Arc_IV_AURUM_Scene_Outline_0.2.md](./02_Kich_ban_hien_co/DELUTOPIA_Arc_IV_AURUM_Scene_Outline_0.2.md) · [Bản 0.1](./02_Kich_ban_hien_co/DELUTOPIA_Arc_IV_AURUM_Scene_Outline_0.1.md) | **Xong viết lại độc lập `0.2` (chờ duyệt)** · 24 cảnh, 3 việc phụ, 8 đường thử; Seraphine vào đội combat 4 người, 6 giờ ngừng xác nhận của Darius, `Sora Lin`, `Milo Krenn`, kế thừa Edda Arc II & Rin Arc III, 7 nhánh Seraphine, cảnh báo Đường 2 & sổ bìa xám. |
| **Arc V** | `SENTINEL` · Sảnh Điều phối | **Xét xử / Phán quyết** | **Thane Arkwright** *(+ Vela Korr / Draxen Mael)* · Hành lang đạn thật | [DELUTOPIA_Arc_V_SENTINEL_Scene_Outline_0.1.md](./02_Kich_ban_hien_co/DELUTOPIA_Arc_V_SENTINEL_Scene_Outline_0.1.md) | **Xong Outline `0.1` `[ĐỀ XUẤT]`** · Phiếu `5/6` thất bại, đạn thật + thu hồi quyền `UTOPIA`, 18 tổ hợp Rin / 3 trạng thái Thane, nhật ký 14 phút & két *3/4*. |
| **Arc VI** | `MNEMOS` · Trạm Lâm sàng `DREAM` | **Tranh luận bản sắc** | **Solen Vane** *(2 giai đoạn)* · Phiên 11–12 người/20p | [DELUTOPIA_Arc_VI_MNEMOS_Scene_Outline_0.1.md](./02_Kich_ban_hien_co/DELUTOPIA_Arc_VI_MNEMOS_Scene_Outline_0.1.md) | **Xong Outline `0.1` `[ĐỀ XUẤT]`** · Chậu nước giữ đúng hẹn, trang 4, Dr. Voss buồng bảo tồn, bảo vệ nguồn `Matrix`, chốt `DREAM_SAFEGUARD` & trục Lyra. |
| **Arc VII** | Thành phố Trung tâm · Hội đồng & Core | **Đối đầu Hội đồng & Core** | Phân hóa theo 3 Kết thúc *(+ Biến thể thử trong III)* | [DELUTOPIA_Arc_VII_Trung_tam_Scene_Outline_0.1.md](./02_Kich_ban_hien_co/DELUTOPIA_Arc_VII_Trung_tam_Scene_Outline_0.1.md) | **Xong Outline `0.1` `[ĐỀ XUẤT]`** · Đáy tháp lạnh, khu phố mẫu `ELYSIUM`, Core tự nói, 3 kết thúc u tối, 8 biến trường tồn & buổi giao ca bỏ trống. |

---

## 4. Hạng Mục Mở & Rủi Ro Cần Chốt

1. **Đối chiếu 4 bản gốc còn khuyết:**
   - Hai bản gốc `UTOPIA_Cot_truyen_0.6.md` và `UTOPIA_Cot_truyen_0.7_Dong_bo_Character_1.1.md` đã được lưu trữ nguyên văn tại `01_Nguon_goc/` và tổng hợp thành 1 bản duy nhất tại [DELUTOPIA_Cot_truyen_Tong_the.md](./04_Tong_hop/DELUTOPIA_Cot_truyen_Tong_the.md).
   - Chưa có bản nguyên văn của `Ho_so_lanh_dao_0.6`, `Character_Arc_Design_1.1`, `Cot_truyen_0.8_Nhip_truyen_DREAM` và `Character_Arc_Design_1.2`. *(Bộ 7 tệp mới [00_INDEX_Ho_so_Lanh_dao.md](./04_Tong_hop/Ho_so_Lanh_dao/00_INDEX_Ho_so_Lanh_dao.md) đã đồng bộ đủ 6 lãnh đạo theo canon `1.1`/`1.2` và áp dụng `[ĐỀ XUẤT MỞ RỘNG — ĐÃ DUYỆT]`, nhưng không thay thế tệp gốc `Ho_so_lanh_dao_0.6`.)*
   - Khi bổ sung bản gốc, ưu tiên xác nhận lại thông số tạm dùng **`12 chủ thể / 20 phút / trạm`** của giao thức `DREAM` trong `Story 0.8` và đối chiếu tên và tuổi với danh sách đã duyệt.
2. **Phần triển khai còn mở sau khi khóa giai đoạn 1**
   - Cảnh, thoại mẫu, số lượt, cơ chế chiến đấu và cân bằng `0.1` vẫn là đề xuất. Đối chiếu [bản ghi nhớ canon](./04_Tong_hop/UTOPIA_Canon_Tom_tat.md) trước khi sửa.
   - Khi thử Arc IV, kiểm tra riêng bản sao đã gửi và sổ thu hồi sau biến cố. Khi thử Arc VII, kiểm tra Rin có thể đến sảnh hay không và người nào có quyền ký ghế SENTINEL.
3. **Để mở tới khi viết cảnh**
   - Arc V: ai mở két của Thane khi ông chết hoặc không chịu hợp tác.
   - Arc VII: xử lý những ý thức trong `Matrix` không kịp trả lời ở phiên cuối.
   - World Bible `0.2`: tác giả đọc phần viết thêm về Bên Ngoài ở Tập 3, mục 1.2 đến 1.5. Năm phần mở rộng trước đó đã duyệt.
4. **Thử nghiệm trên giấy (Paper Playtest) trước khi viết thoại chi tiết:**
   - Arc II (`LABORA`): chạy thẻ giấy `P04 → B03 → C03 → D01`.
   - Arc III (`DOMUS`): chạy sơ đồ 2 tầng lưới sắt, ngân sách 5 thẻ ca và 6–8 lượt trận sân kho (`B01 → C01–C04`).
5. **Định hướng tác giả xác nhận ngày 30-12-2026.** Dùng quy mô công nghệ, kinh dị cơ sinh học và kinh dị nhận thức để tạo cảm giác ngột ngạt, tuyệt vọng. Đặt người chơi trước lựa chọn đạo đức khi Core theo đuổi mục tiêu chấm dứt khổ đau mà không có trực giác đạo đức của con người.
   - **Đã duyệt hướng mở rộng Ending III.** Định cư vĩnh viễn trong xã hội ảo ELYSIUM (tên tạm) đòi hỏi từ bỏ thân xác. Phân biệt đồng ý vào phiên, chia sẻ trải nghiệm và hợp nhất với AI. Còn mở cơ chế chuyển, quyền rút lại và biến thể hai xã hội. Giữ giới hạn `DREAM` và trường hợp Dr. Voss.

---

## 5. Kế Hoạch Ưu Tiên Tiếp Theo

Tài liệu bàn giao để viết lại · [DELUTOPIA — Tổng hợp quyết định cho Antigravity](./04_Tong_hop/DELUTOPIA_Ban_giao_Antigravity.md).

- [x] **Bước 0 — Chốt sáu phương án và tám chi tiết nhỏ** ngày 29-12-2026 và áp dụng vào bản thảo.
- [x] **Bước 1 — Rà soát sâu Arc II (`LABORA`)** ngày 29-12-2026. Kết quả và quyết định ở [bản rà soát](./03_Phan_tich_danh_gia/UTOPIA_Ra_soat_Arc_II_LABORA_29-12-2026.md).
- [x] **Đề cương viết lại** · [Bảy Arc và ba hậu kỳ](./02_Kich_ban_hien_co/DELUTOPIA_De_cuong_viet_lai_0.1.md) cùng đoạn thử [Gõ cửa](./02_Kich_ban_hien_co/DELUTOPIA_ELYSIUM_Go_cua_0.1.md). Chưa thay đề cương chi tiết I–III.
- [x] **World Bible `0.4.1` (8 tập)** · Đã vá đủ 4 hạng mục trước khi khóa (tốc độ nghiệm thu 50–85 vị trí/ngày, đồng bộ 2 công tắc & 4 tổ hợp Ending III ở Tập 2 & 5, `The Witness` thích ứng 3/4 người ở Tập 7, quyền thu hồi 14 ngày & khủng hoảng 06:00 sáng giữ giá trị chuẩn bị xuyên Arc ở Tập 8).
- [x] **Đợt 1a — Viết lại độc lập Arc I (`VITA`) `0.2` + Bản vá 5 mục** · Đã chấp nhận hướng và vá xong `B02` (độc lập `B05`), `C03–C04`, tách nhịp Giếng Nuôi Tạng, đồng bộ bệnh sử mẹ con Khu 7 và hậu kỳ IIIa ở Tập 5.
- [x] **Đợt 1b — Viết lại độc lập Arc II (`LABORA`) `0.2` + Bản vá 6 mục** · Đã chấp nhận hướng và vá đủ bảng 3.1a/3.1b 2 build 18 hành động, bảng 3.2, nhật ký sự kiện Edda sang Arc IV, tách hậu quả lò tắt/lò chạy, cảnh báo chi phí `D01` và máy kiểm định tải tiền chiến ở `L-S03`.
- [x] **Đợt 1c — Viết lại độc lập Arc III (`DOMUS`) `0.2` + Bản vá 6 mục (Arc II–III)** · Đã chấp nhận kết quả Đợt 1; vá dứt điểm Build A/B trận Kors (1 hành động chính/người/vòng), đồng bộ mốc giờ tuyến Khu 7 (`B03` ngày 3 → `B04` về nhà → đêm `B04–B05` máy ngừng → `D01` giữ kín chi tiết bịt tai + giải thích gõ gót chân), chuẩn hóa `KAI_RELIEF_READY`, khôi phục đầy đủ §4.2, làm rõ quyền từ chối của Kai và lợi ích vật chất khóa kho.
- [x] **Đợt 2a — Viết lại độc lập Arc IV (`AURUM`) `0.2`** · Hoàn tất 24 cảnh độc lập (không dùng tham chiếu tắt), tích hợp Cyberpunk Noir, Chợ Cải Tạo Đêm, thương mại trải nghiệm có dây, `The Echo`, 6 giờ ngừng xác nhận của Darius, kế thừa Edda Arc II & Rin Arc III, combat 4 thành viên trận Corvus Bell, 7 trường hợp Seraphine, cảnh báo Đường 2, sổ bìa xám, 3 việc phụ và 8 đường thử. **Đang dừng chờ tác giả duyệt Arc IV.**
- [ ] **Đợt 2b–2d — Mở sâu độc lập Arc V–VII (từng Arc một, sau khi duyệt Arc IV):** Arc V (`SENTINEL`), Arc VI (`MNEMOS`), Arc VII (`Thành phố Trung tâm`).
- [ ] **Đợt 3 — Nâng cấp Combat `0.2` (cân bằng thực sự)** rồi mới chuyển sang Scene Script & GDD.

---

## 6. Nhật Ký Mốc Cập Nhật

| Ngày | Mốc / Commit | Nội dung chính |
|---|---|---|
| `28-12-2026` | Gói tổng hợp gốc | Đóng gói `01_Nguon_goc/`, `UTOPIA_Dem_47_Ban_luu_canh.md`, `UTOPIA_Canon_Tom_tat.md`, `UTOPIA_Kiem_toan_Cot_truyen_1.2.md`. |
| `29-12-2026` | `3628321` | Hoàn tất bộ 18 Agent Skills, gói `Character_Arc_1.2_De_xuat` (đã vá Stage 1), 5 tập `World_Bible 0.1`, Scene Outline `0.1` cho Arc I–III và công cụ `tools/check_utopia.py`. |
| `29-12-2026` | `69d4034` | Kiểm tra & hoàn thiện `Arc III — DOMUS 0.1` (cân bằng cáng/xe thứ hai, nhịp lượt trận sân kho & xả áp khớp Orin, cài Marcus từ `B02`, phiếu Mara ở `B05`, Orin ở `D05`, ma sát Seraphine ở `D04`, Edda ở `D06`); dọn dòng thừa cuối Arc I và đồng bộ địa điểm 12 cư dân Khu 9 trên tệp `01`, `03`. |
| `29-12-2026` | Khởi tạo | Khởi tạo tệp theo dõi tiến độ dự án `PROJECT_PROGRESS.md`. |
| `29-12-2026` | Quy tắc cập nhật tiến độ | Thêm quy tắc đọc và cập nhật `PROJECT_PROGRESS.md` vào `AGENTS.md` và `CLAUDE.md`. |
| `29-12-2026` | Tổng hợp cốt truyện | Kiểm tra `UTOPIA_Cot_truyen_0.6.md` & `UTOPIA_Cot_truyen_0.7_Dong_bo_Character_1.1.md`, lưu trữ nguyên văn vào `01_Nguon_goc/` và hợp nhất đồng bộ thành bản duy nhất `04_Tong_hop/DELUTOPIA_Cot_truyen_Tong_the.md`. |
| `29-12-2026` | `e53722c` | Áp dụng toàn bộ `[ĐỀ XUẤT MỞ RỘNG — ĐÃ DUYỆT]` cho 4 CEO (`Selene`/`Garrick`/`Darius`/`Thane`) và tách thành bộ 7 tệp rời `04_Tong_hop/Ho_so_Lanh_dao/` (`00_INDEX` + `01`–`06`, thay bản gộp tạm; không thay thế bản gốc khuyết `Ho_so_lanh_dao_0.6`); hậu kiểm `python3 tools/check_utopia.py` đạt `25 tệp, 0 ERROR, 0 WARNING`. |
| `29-12-2026` | Dọn `README_BAT_DAU.md` | Xóa tệp `README_BAT_DAU.md` theo yêu cầu người dùng và dọn toàn bộ liên kết/tham chiếu trỏ sang `PROJECT_PROGRESS.md` trên `AGENTS.md`, `PROJECT_PROGRESS.md`, `04_Tong_hop/` và `02_Kich_ban_hien_co/`. |
| `29-12-2026` | Hoàn tất giai đoạn 1 | Khóa bản vá nhân vật `1.2`, 6 hồ sơ lãnh đạo và 16 tên cùng vai trò theo xác nhận của tác giả. Đồng bộ `AGENTS.md`, `Character_Arc_1.2_De_xuat/`, Arc I và `04_Tong_hop/`. Rà các nhánh Seraphine, Rin và Thane. `python3 tools/check_utopia.py` đạt 25 tệp, 0 lỗi, 0 cảnh báo. Bốn bản gốc chờ đối chiếu khi có. |
| `29-12-2026` | Sửa mâu thuẫn và văn phong | Sửa các chỗ lệch nguồn về trận Kors, phiếu mở kho Arc III, giờ cạn nhiệt Khu 9, vai trò Solen Vane, thoại Seraphine và tổng lịch chiến dịch (nay ~3,5–5 tháng). Viết lại lời kể của `DELUTOPIA_Cot_truyen_Tong_the.md` và đề cương Arc I–III, giữ nguyên bảng, luật chơi và điều kiện nhánh. Soạn `UTOPIA_Quyet_dinh_can_chot_29-12-2026.md`. `python3 tools/check_utopia.py` đạt 25 tệp, 0 lỗi, 0 cảnh báo. Chưa commit. |
| `29-12-2026` | Chốt sáu quyết định cốt truyện | Tác giả duyệt 1A, 2B, 3A, 4A, 5A, 6A. Đồng bộ canon tóm tắt, cốt truyện tổng thể, đề cương Arc II–III, gói nhân vật `1.2`, hồ sơ lãnh đạo và World Bible. `python3 tools/check_utopia.py` đạt 25 tệp, 0 lỗi, 0 cảnh báo. Chưa commit. |
| `29-12-2026` | Chốt tám chi tiết nhỏ | Tác giả duyệt cả tám đề xuất ở mục 7 của tệp quyết định. Đồng bộ canon tóm tắt, cốt truyện tổng thể, Arc I, gói nhân vật `1.2`, hồ sơ Garrick, Darius, Thane và World Bible. `python3 tools/check_utopia.py` đạt 25 tệp, 0 lỗi, 0 cảnh báo. Chưa commit. |
| `29-12-2026` | World Bible `0.2` | Tác giả duyệt gói sửa World Bible. Viết lại 5 tập và mục lục, đổi cách ghi nguồn, sửa quyền phủ quyết, ghế của Draxen, nguồn điện của Core và lúc Seraphine biết Lệnh 7. Bổ sung dân số, Bên Ngoài và đời sống dưới nhãn đề xuất. Đồng bộ hồ sơ lãnh đạo, gói nhân vật `1.2`, canon tóm tắt, cốt truyện tổng thể và tệp quyết định. `python3 tools/check_utopia.py` đạt 25 tệp, 0 lỗi, 0 cảnh báo. Chưa commit. |
| `29-12-2026` | Duyệt năm phần mở rộng và viết thêm Bên Ngoài | Tác giả giữ dân số, Bên Ngoài, tuổi cấy `Seed` 14, người bị đình chỉ hết được làm dịu và mục đời sống. Rà bảng dân số, viết thêm khó khăn ở Bên Ngoài, lý do muốn vào, đường vào và lý do bị từ chối tại Tập 3, mục 1.1 đến 1.5. Đồng bộ Tập 1, 2, 5, mục lục và canon tóm tắt. `python3 tools/check_utopia.py` đạt 25 tệp, 0 lỗi, 0 cảnh báo. Chưa commit. |
| `29-12-2026` | Rà soát sâu Arc II | Viết lại luật trận Kors và duyệt thử mọi cách sắp lượt bằng chương trình. Thêm bài tập Orin ở A01, tờ đề nghị của Garrick ở B03, sáu thợ hợp đồng từ Bên Ngoài và ba câu thoại đã duyệt. Sửa khoảng cách một tháng với Arc I, giờ thử ở D01 và việc SENTINEL vào xưởng. Đồng bộ Arc I, hồ sơ 05, hồ sơ Garrick, cốt truyện tổng thể và World Bible tập 3. Thêm bản rà soát trong `03_Phan_tich_danh_gia/`. Tác giả chốt: ở B01, Thane không thấy Kael, lần đối mặt đầu tiên để dành cho Arc V. `python3 tools/check_utopia.py` đạt 25 tệp, 0 lỗi, 0 cảnh báo. Chưa commit. |
| `29-12-2026` | Chuẩn bị Arc IV | Đọc nguồn và soạn ba hướng cho đề cương `AURUM`, chờ tác giả chọn. Sửa tệp 03: cánh tay của Orin bị thu theo khung Hạn mức Tồn tại cũ, trước bản vá của Seraphine. `python3 tools/check_utopia.py` đạt 25 tệp, 0 lỗi, 0 cảnh báo. Chưa commit. |
| `30-12-2026` | Đóng gói skill văn phong (`/learn`) | Tạo skill dự án `.agents/skills/delutopia-prose-style/` (văn phong 4 trụ cột Kafka · Poe · Philip K. Dick · Blade Runner, kèm `references/four-pillars-craft.md` và symlink `.claude/skills/delutopia-prose-style`); cập nhật `AGENTS.md` (19 skill, giữ dưới 24 KB) và bổ sung 1 dòng lưu ý diễn đạt phủ định trong `jrpg-canon-guard/SKILL.md`. `python3 tools/check_utopia.py` đạt `25 tệp, 0 ERROR, 0 WARNING`. Chưa commit. |
| `30-12-2026` | Kịch bản Đêm 47 `0.2` | Viết và lưu kịch bản cảnh chi tiết HD-2D 8 cảnh `02_Kich_ban_hien_co/UTOPIA_Dem_47_Kich_ban_0.2.md` áp dụng `delutopia-prose-style` (giữ nguyên `UTOPIA_Dem_47_Ban_luu_canh.md`); hậu kiểm `python3 tools/check_utopia.py` đạt `26 tệp, 0 ERROR, 0 WARNING`. Chưa commit. |
| `30-12-2026` | Sức nặng của UTOPIA và lựa chọn đồng hóa | Cập nhật phạm vi duyệt trong `UTOPIA_Canon_Tom_tat.md`. Soạn `DELUTOPIA_De_cuong_viet_lai_0.1.md` và đoạn thử `DELUTOPIA_ELYSIUM_Go_cua_0.1.md`. Hậu kiểm `python3 tools/check_utopia.py` đạt 28 tệp, 0 lỗi, 0 cảnh báo. Chưa commit. |
| `30-12-2026` | Bàn giao Antigravity | Tổng hợp hướng đã duyệt, giới hạn canon, đề xuất và phần còn mở vào `04_Tong_hop/DELUTOPIA_Ban_giao_Antigravity.md`. Đã kiểm tra liên kết và chạy `python3 tools/check_utopia.py` đạt 29 tệp, 0 lỗi, 0 cảnh báo. Chưa viết lại bản thảo. |
| `30-12-2026` | Viết lại DELUTOPIA (World Bible `0.3` + Combat `0.1` + 7 Arc) | Nâng cấp `World Bible 0.3` (cập nhật Tập 1–5 & mục lục theo `ELYSIUM`, 3 ngưỡng đồng thuận, bản chất Core, tuyến hai mẹ con Khu 7; thêm Tập 6–7 `[ĐỀ XUẤT 0.1]`). Soạn `DELUTOPIA_He_thong_Chien_dau_0.1.md` kèm phép thử trên giấy trận Kors & sân kho. Viết bản `0.2` cho Arc I–III (giữ nguyên `0.1` đối chiếu) và hoàn tất Scene Outline `0.1` cho Arc IV–VII. Hậu kiểm `python3 tools/check_utopia.py` đạt `39 tệp, 0 ERROR, 0 WARNING`, 0 liên kết hỏng. Chưa commit. |
| `30-12-2026` | World Bible `0.4` (8 tập) | Tiếp thu phản biện biên tập: vá mốc dữ liệu Năm 0 của Core (Tập 1–2), giải trình 4 nút thắt công suất tiếp nhận `ELYSIUM` và nghịch lý 13,7 triệu người (Tập 2, 4), chốt kiến trúc 2 công tắc Ending III (*Thiên đường chưa hoàn tất* hậu kỳ 06:00 sáng) và tranh luận cộng đồng `Matrix` (Tập 2), sửa hậu kỳ Nolan (Tập 5), mở rộng sâu Tập 6 (`ARGUS` nền tảng chiến trường, 4 nhóm di sản tiền chiến, tách `Break Sync` / `Physical Isolation` / `Emergency Exit`), mở rộng sâu Tập 7 (Biopunk `VITA`, hậu nhân loại & đồng vận `LABORA`, 5 thực thể nhận thức có phân loại bản thể) và thêm mới **Tập 8** (10 chương con người hậu sinh học & 12 vấn đề xã hội `ELYSIUM`). Đồng bộ `UTOPIA_Canon_Tom_tat.md` và mục lục. Hậu kiểm `python3 tools/check_utopia.py` đạt `40 tệp, 0 ERROR, 0 WARNING`, 0 liên kết hỏng. Chưa commit. |
| `30-12-2026` | World Bible `0.4.1` & Đợt 1a: Arc I (`VITA`) độc lập `0.2` | Vá `World Bible 0.4.1` (tốc độ nghiệm thu 50–85 vị trí/ngày chứng minh 4–7 tháng, đồng bộ 2 công tắc & 4 tổ hợp Ending III ở Tập 2 & 5, `The Witness` thích ứng đội 3 người ở Tập 7, quyền thu hồi 14 ngày & khủng hoảng 06:00 sáng giữ giá trị chuẩn bị xuyên Arc ở Tập 8). Viết lại hoàn chỉnh độc lập `DELUTOPIA_Arc_I_VITA_Scene_Outline_0.2.md` (25 cảnh đầy đủ, bảo toàn 100% lựa chọn/biến/nhiệm vụ phụ/6 đường thử `0.1`, tích hợp Biopunk `0.4.1` & tuyến hai mẹ con Khu 7, có bảng nghiệm thu, giữ bản `0.1` đối chiếu). Hậu kiểm `python3 tools/check_utopia.py` đạt `40 tệp, 0 ERROR, 0 WARNING`, 0 liên kết hỏng. Dừng chờ duyệt Arc I. Chưa commit. |
| `30-12-2026` | Vá 5 mục Tập 5 & Arc I + Đợt 1b: Arc II (`LABORA`) độc lập `0.2` | Vá đồng bộ hậu kỳ IIIa theo trạng thái cổng `ELYSIUM` (Tập 5), đồng bộ bệnh sử hai mẹ con Khu 7 (Tập 3 & Arc I `A01b`/`D03`), tách `RIN_RECORD` *Bền vững* tại `B02` độc lập khỏi `B05`, làm rõ lợi thế/chi phí chiến thuật `C03–C04` và phân tách nhịp Giếng Nuôi Tạng Sâu (`B03–B04` vs. `C01–C04`). Viết lại hoàn chỉnh độc lập `DELUTOPIA_Arc_II_LABORA_Scene_Outline_0.2.md` (22 cảnh đầy đủ, 13.268 từ, bảo toàn 100% luật 4 giờ nhiệt dư / 6 vòng / 2 lượt nặng / 8 đường thử `0.1`, tích hợp Industrial Horror, `ATLAS`, Đồng vận dây cứng và Cựu Đấu Sĩ Khung Toàn Phần, có bảng nghiệm thu, giữ bản `0.1` đối chiếu). Hậu kiểm `python3 tools/check_utopia.py` đạt `40 tệp, 0 ERROR, 0 WARNING`, 0 liên kết hỏng. Dừng chờ duyệt Arc II. Chưa commit. |
| `30-12-2026` | Vá 6 mục Arc II + Đợt 1c: Arc III (`DOMUS`) độc lập `0.2` | Vá 6 mục Arc II `0.2` (bảng 3.1a/3.1b 2 build 18 hành động, làm rõ bảng 3.2 bỏ lỡ riêng lẻ, lưu nhật ký sự kiện Edda sang Arc IV, tách hậu quả lò chạy vs. lò tắt, cảnh báo chi phí `D01` và máy kiểm định tải tiền chiến ở `L-S03`). Viết lại hoàn chỉnh độc lập `DELUTOPIA_Arc_III_DOMUS_Scene_Outline_0.2.md` (24 cảnh đầy đủ, 13.043 từ, khôi phục 5 thẻ ca, luật `6/7/8` lượt, 2 lượt nặng Orin, tách mở/khóa kho khỏi cứu hộ, 3 mức `NIA_STATUS`, Mảnh 1 Voss, thời điểm Seraphine phát hiện mượn mã, 7 đường thử, tích hợp `LEVIATHAN`, *Cỗ Trườn Hàn Lạnh* & tuyến Khu 7 đồng bộ *Gõ cửa*, có bảng nghiệm thu, giữ bản `0.1` đối chiếu). Hậu kiểm `python3 tools/check_utopia.py` đạt `40 tệp, 0 ERROR, 0 WARNING`, 0 liên kết hỏng. Dừng chờ duyệt Arc III. Chưa commit. |
| `30-12-2026` | Vá 6 mục Arc II–III + Đợt 2a: Arc IV (`AURUM`) độc lập `0.2` | Vá 1 mục Arc II `0.2` (tách rạch ròi 1 hành động chính/người/vòng, hiệu ứng nâng cấp & phản ứng ngoài lượt trên bảng 3.1a/3.1b, sửa Build B `C04` V1) và 5 mục Arc III `0.2` + đồng bộ Tập 3 World Bible (sửa mốc giờ `B03` ngày 3 → `B04` đổi ca về nhà → đêm `B04–B05` máy ngừng → `D01` không spoil bịt tai + giải thích gõ gót chân; chuẩn hóa `KAI_RELIEF_READY`; khôi phục đầy đủ luật §4.2; làm rõ quyền từ chối của Kai & lợi ích vật chất khóa kho). Viết lại hoàn chỉnh độc lập `DELUTOPIA_Arc_IV_AURUM_Scene_Outline_0.2.md` (24 cảnh đầy đủ, 3 việc phụ `A-S01`–`A-S03`, 8 đường thử trên giấy, bảng nghiệm thu `0.1 → 0.2`, bảo toàn bản `0.1` đối chiếu). Hậu kiểm `python3 tools/check_utopia.py` đạt `41 tệp, 0 ERROR, 0 WARNING`, 0 liên kết hỏng. Dừng chờ duyệt Arc IV. Chưa commit. |
