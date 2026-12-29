# DELUTOPIA — Tiến Độ Dự Án (Pre-production Narrative)

> **Tên tựa game:** **DELUTOPIA** *(Delusion + Utopia)* · **Thế giới nội tại:** **`UTOPIA` / `UTOPIA Core`**  
> **Thể loại:** Dark Science Fiction · Turn-Based JRPG (HD-2D / 2.5D)  
> **Giai đoạn hiện tại** · Tiền sản xuất tự sự, giai đoạn 3 · Đã có đề cương 3/7 Arc.
> **Cập nhật lần cuối:** `29-12-2026` · **Mốc Git gần nhất:** `67aadd8` (`main`)
> **Hậu kiểm canon (`python3 tools/check_utopia.py`):** `25 tệp, 0 ERROR, 0 WARNING`

---

## 1. Tổng Quan Tiến Độ Theo Giai Đoạn

| Giai đoạn | Tiến độ | Trạng thái | Ghi chú chính |
|---|---:|---|---|
| **0. Quy chuẩn, lưu trữ & công cụ kiểm định** | `100%` | Hoàn tất | `AGENTS.md`, `CLAUDE.md`, 18 Agent Skills, `tools/check_utopia.py`, kho lưu trữ lịch sử `01_Nguon_goc/` (chỉ đọc). |
| **1. Canon nền, Kiểm toán & Hồ sơ nhân vật 1.2** | `100%` | **Đã khóa ngày 29-12-2026** | Tác giả duyệt các bản vá nhân vật, hồ sơ 6 lãnh đạo và tên cùng vai trò của 16 nhân vật mở rộng. Đối chiếu 4 bản gốc khi có theo mục 4. |
| **2. UTOPIA World Bible (`0.2`)** | `100%` | Hoàn tất bản tiền sản xuất | Đã viết lại 5 tập và mục lục ngày 29-12-2026. Tác giả đã duyệt năm phần mở rộng. Phần viết thêm về Bên Ngoài là đề xuất `0.1`. |
| **3. Scene Outline 7 Arc (`0.1` [ĐỀ XUẤT])** | `43%` *(3/7 Arc)* | Đang triển khai | Xong Arc I (`VITA`), Arc II (`LABORA`), Arc III (`DOMUS`); còn Arc IV–VII. |
| **4. Kịch bản cảnh chi tiết (Scene Script)** | `~5%` | Chưa triển khai đại trà | Hiện có bản lưu 8 cảnh hồi tưởng `Đêm 47`; chưa viết thoại chi tiết cho Arc I–VII. |
| **5. GDD, Đặc tả hệ thống & Hội thoại (Ink/Yarn/JSON)** | `0%` | Chưa bắt đầu | Thực hiện sau khi chốt khung Scene Outline và vòng thử trên giấy (paper playtest). |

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
| Bộ 18 Agent Skills chuyên biệt | `.agents/skills/` · `.claude/skills/` | Sẵn sàng |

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

### 2.3. UTOPIA World Bible (`0.2`)

| Tập | Nội dung | Tệp | Trạng thái |
|---|---|---|---|
| Mục lục | Hướng dẫn tra cứu theo vai trò sản xuất | [00_INDEX_UTOPIA_World_Bible.md](./04_Tong_hop/World_Bible/00_INDEX_UTOPIA_World_Bible.md) | Hoàn tất `0.2` |
| Tập 1 | Lịch sử, niên biểu Năm -12 → 47 & Downtime Calendar | [01_Lich_su_va_Dong_thoi_gian.md](./04_Tong_hop/World_Bible/01_Lich_su_va_Dong_thoi_gian.md) | Hoàn tất `0.2` |
| Tập 2 | Công nghệ, Hạt giống, Mạng 3 tầng & `DREAM` | [02_Cong_nghe_Mang_va_DREAM.md](./04_Tong_hop/World_Bible/02_Cong_nghe_Mang_va_DREAM.md) | Hoàn tất `0.2` |
| Tập 3 | Địa lý 4 tầng, 7 địa điểm HD-2D & Bản đồ phe phái | [03_Dia_ly_Xa_hoi_va_Phe_phai.md](./04_Tong_hop/World_Bible/03_Dia_ly_Xa_hoi_va_Phe_phai.md) | Hoàn tất `0.2` |
| Tập 4 | Thể chế Hội đồng (`4/6–5/6–6/6`) & Kinh tế 6 tập đoàn | [04_Hoi_dong_va_Kinh_te_6_Tap_doan.md](./04_Tong_hop/World_Bible/04_Hoi_dong_va_Kinh_te_6_Tap_doan.md) | Hoàn tất `0.2` |
| Tập 5 | Từ điển thuật ngữ, đạo cụ, triệu chứng Core & HD-2D | [05_Tu_dien_HD2D_va_Doi_song.md](./04_Tong_hop/World_Bible/05_Tu_dien_HD2D_va_Doi_song.md) | Hoàn tất `0.2` |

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

## 3. Bảng Theo Dõi Kịch Bản Qua 7 Arc & Hồi Tưởng

| Chặng | Tập đoàn / Bối cảnh | Hình thức xung đột | Đối thủ chính và cơ chế thử | Tệp hiện có | Quy mô & Trạng thái |
|---|---|---|---|---|---|
| **Hồi tưởng** | `SENTINEL` · Đêm 47 | Bi kịch quá khứ | *(Không chiến đấu)* | [UTOPIA_Dem_47_Ban_luu_canh.md](./02_Kich_ban_hien_co/UTOPIA_Dem_47_Ban_luu_canh.md) | **Hoàn tất bản lưu** (8 cảnh, chờ đối chiếu bản gốc nếu có). |
| **Arc I** | `VITA` · Bệnh viện Trung tâm | **Điều tra** | **Ysen Hale** | [UTOPIA_Arc_I_VITA_Scene_Outline_0.1.md](./02_Kich_ban_hien_co/UTOPIA_Arc_I_VITA_Scene_Outline_0.1.md) | **Xong Outline `0.1`** · 24 cảnh / 5 hồi · 4 việc phụ (~4–6h). Đã đồng bộ Elin Senn và Dr. Ivo Park. |
| **Arc II** | `LABORA` · Phân xưởng Ép 4 | **Thương lượng** | **Kors Venn** | [UTOPIA_Arc_II_LABORA_Scene_Outline_0.1.md](./02_Kich_ban_hien_co/UTOPIA_Arc_II_LABORA_Scene_Outline_0.1.md) | **Xong Outline `0.1`** · 22 cảnh / 5 hồi · 3 việc phụ (~4–5h). Đã sửa sau rà soát ngày 29-12-2026. Chờ thử thẻ bảng ca. |
| **Arc III** | `DOMUS` · Kho Lạnh Khu 7–9 | **Sinh tồn** | **Bram Tallow** *(không thanh HP)* | [UTOPIA_Arc_III_DOMUS_Scene_Outline_0.1.md](./02_Kich_ban_hien_co/UTOPIA_Arc_III_DOMUS_Scene_Outline_0.1.md) | **Xong Outline `0.1` + Đã sửa sau rà soát** · 24 cảnh / 5 hồi · 3 việc phụ (~4–5h). |
| **Arc IV** | `AURUM` · Sàn & Tiệm Marcus | **Đấu trí tài chính** | **Corvus Bell** *(3 Trụ Thanh toán)* | *(Chưa tạo)* | **Chưa viết** · Seraphine vào đội combat; `Sora Lin`; buồng kín `DREAM` lậu; Mảnh 2 Hồ sơ Voss; `CLEARING_BRIDGE`. |
| **Arc V** | `SENTINEL` · Sảnh Điều phối | **Xét xử / Phán quyết** | **Thane Arkwright** *(+ Vela Korr / Draxen Mael)* | *(Chưa tạo)* | **Chưa viết** · Hai chữ ký Đêm 47 & Lệnh 7; 18 tổ hợp Rin Ahn; bản cứng Hồ sơ Voss (14 phút); đối chất Arc V → VI. |
| **Arc VI** | `MNEMOS` · Trạm Lâm sàng `DREAM` | **Tranh luận bản sắc** | **Solen Vane** *(2 giai đoạn)* | *(Chưa tạo)* | **Chưa viết** · Phiên 11–12 chủ thể/20p với Dr. Voss (hôn mê bảo tồn); phụ lục trang 4; `DREAM_SAFEGUARD`; chốt `LYRA_BOUNDARY_STANCE`. |
| **Arc VII** | Thành phố Trung tâm · Hội đồng & Core | **Đối đầu Hội đồng & Core** | Phân hóa theo 3 Kết thúc | *(Chưa tạo)* | **Chưa viết** · Biểu quyết `6/6` (gồm Phó Chủ tịch dự khuyết); số phận `Matrix`; 3 Kết thúc U tối & hậu kỳ theo 8 Biến Trường tồn. |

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

---

## 5. Kế Hoạch Ưu Tiên Tiếp Theo

- [x] **Bước 0 — Chốt sáu phương án và tám chi tiết nhỏ** ngày 29-12-2026 và áp dụng vào bản thảo.
- [x] **Bước 1 — Rà soát sâu Arc II (`LABORA`)** ngày 29-12-2026. Kết quả và quyết định ở [bản rà soát](./03_Phan_tich_danh_gia/UTOPIA_Ra_soat_Arc_II_LABORA_29-12-2026.md).
- [ ] **Bước 2 — Lập Scene Outline `0.1` cho Arc IV (`AURUM`):** Trọng tâm Seraphine vào đội combat, tiệm Marcus, `Sora Lin`, trận 3 Trụ Thanh toán với `Corvus Bell`, biến `CLEARING_BRIDGE`, Mảnh 2 Hồ sơ Voss và ma trận 7 trường hợp số phận Seraphine.
- [ ] **Bước 3 — Lập Scene Outline `0.1` cho Arc V (`SENTINEL`) & Arc VI (`MNEMOS`):** Khớp 18 tổ hợp Rin / 3 trạng thái Thane, bản cứng Hồ sơ Voss (độ trễ 14 phút), đối chất Kael–Lyra và trận 2 giai đoạn với `Solen Vane` + Dr. Voss.
- [ ] **Bước 4 — Lập Scene Outline `0.1` cho Arc VII (`Thành phố Trung tâm`):** Triển khai 3 Kết thúc U tối và hậu kỳ theo đủ 8 Biến Trường tồn + `LYRA_BOUNDARY_STANCE`.
- [ ] **Bước 5 — Kiểm toán chéo trọn chiến dịch 7 Arc & chốt các đề xuất triển khai còn mở:** Rà thủ công toàn bộ đường đi xuyên 7 Arc, mở rộng bộ kiểm định `tools/check_utopia.py` nếu cần.
- [ ] **Bước 6 — Chuyển sang Scene Script chi tiết & GDD:** Viết thoại chi tiết từng cảnh (bắt đầu từ Arc I), soạn GDD (`game-docs`) và cấu trúc cây thoại (`Ink / Yarn / JSON`).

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
