# DELUTOPIA · Báo Cáo Kiểm Chứng Mô Phỏng & Kết Nối Build Thực Tế (Đợt 3d.2a)

**Phiên bản:** Báo cáo 3d.2a · **Ngày chạy:** `30-12-2026` · **Trạng thái:** `[ĐÃ CHẠY THỰC TẾ — CHƯA CÂN BẰNG ĐẠI TRÀ 3d.2b–3d.3]`  
**Công cụ:** [tools/combat_sim/README.md](../tools/combat_sim/README.md) (`17/17` `unittest` ĐẠT trong `0.017s`)

> **Đính chính 01-01-2027:** Kết luận về nhánh vô hiệu hóa `ARGUS` không phá hủy ở bảng dưới đã được [báo cáo 3d.2b-1](./DELUTOPIA_Bao_cao_Mo_phong_3d2b1.md) thay thế: với `STB 90`, chưa có đường này. “Bỏ giữ nhiệt → `DEFEAT`” ở trận Kors là giới hạn của mô phỏng; trong truyện, lò nguội là một kết cục và câu chuyện chạy tiếp.
**Tài liệu đã đồng bộ Phần A:** [Combat Foundation 0.2.1](../02_Kich_ban_hien_co/DELUTOPIA_He_thong_Chien_dau_0.2.md) · [Character Progression 0.1.1](../02_Kich_ban_hien_co/DELUTOPIA_Tien_trien_Nhan_vat_va_Ky_nang_0.1.md) · [Equipment 0.1.1](../02_Kich_ban_hien_co/DELUTOPIA_Trang_bi_Che_tao_va_Kinh_te_0.1.md)

---

## 1. KẾT QUẢ CHẠY THỰC TẾ 7 KỊCH BẢN SAU KHI CHỐT SAI LỆCH PHẦN A

Toàn bộ `21/21` lượt chạy (7 kịch bản × 3 chế độ `standard 1.00`, `adverse 0.95/1.05`, `seeded_rng seed=47`) đều đạt **`VICTORY`** với **`0` lỗi bất biến (`Audit issues: 0`)** và đã đồng bộ số liệu chính xác ngược về [Combat Foundation 0.2.1 §8](../02_Kich_ban_hien_co/DELUTOPIA_He_thong_Chien_dau_0.2.md):

| Kịch bản | Mục tiêu bắt buộc (`ObjectiveState`) | `standard (1.00)` | `adverse (0.95/1.05)` | Ghi nhận kỹ thuật chính |
|---|---|---|---|---|
| **`vita_lv3`** | `all_enemies_down` | **VICTORY V3** (`K:157, L:224`) | **VICTORY V3** (`K:152, L:224`) | Giữ nguyên `PWR 14, Wpn 18` cho Bảo vệ (`PATK 46`); bỏ hoàn toàn sai lệch cũ. |
| **`elite_ls03_lv8`** | `all_enemies_down` | **VICTORY V4** (`K:308, L:226, O:188, H:34%`) | **VICTORY V4** (`K:305, L:222, O:177, H:34%`) | Chốt *Cô Lập Mạch* `1.40×` & `PATK 82`: `Lộ Mạch` hết cuối V3 → Lõi còn `3 HP` sau lượt Kael V4, Orin chịu thêm 1 Slam rồi kết liễu sạch. |
| **`kors_lv9_build_a`** | `kors_foundry` *(2× giữ nhiệt, 2/2 tủ Edda, phiếu, đỡ móc, cắt khung, rút chốt, Tách sạch `170/170`)* | **VICTORY V6** (`K:256, L TP:90, O:396`) | **VICTORY V6** (`K:249, O:394`) | Chuẩn hóa mob `0.80×`; tách rõ thắng chiến thuật vs. hậu quả cốt truyện (bỏ tủ Edda → `edda_copied_contracts_to_arc_iv`, bỏ giữ nhiệt → `DEFEAT`). |
| **`kors_lv9_build_b`** | `kors_foundry` *(+ `Điểm Ngắt Khóa Dấu 3 vòng`, Tách sạch `150/150`)* | **VICTORY V6** (`K:263, L TP:30, O:351`) | **VICTORY V6** (`K:256, O:347`) | Đồng bộ `Lyra TP 30` cuối V6; `Điểm Ngắt Khóa Dấu 3 vòng` hoạt động chính xác tới `C04 V1`. |
| **`argus_lv22_3p`** | `argus_extraction` *(đủ 5 vòng: 3/3 phân hệ, `Rin 3/3`, mở cửa thép V4, rút nhân chứng V5)* | **VICTORY V5** (`K:352, L:468, O:539`) | **VICTORY V5** (`K:337, L:464, O:528`) | Chốt *Xả Tụ* `1.65×` & Sóng Âm `Tech TATK 100` (`50\|52` lên Lyra, `62\|65` lên Orin). Đã kiểm thử thêm **nhánh ứng biến 4 HP** (Kael kết liễu V3) và **nhánh vô hiệu hóa phi phá hủy** (`wall_pwr` giữ `195/195 HP`). |
| **`dream_lv30_sync0`** | `dream_solen_debate` *(Mỏ neo + 3/3 Tranh luận + Trang 4 + `Emergency Exit`)* | **VICTORY V4** (`K:662, O:622, Echo:244`) | **VICTORY V4** (`K:652, O:604, Echo:251`) | Bỏ bất kỳ bước đối chứng hay Mỏ neo nào đều bị chặn thắng (`INCOMPLETE`). |
| **`dream_lv30_sync1`** | `dream_solen_debate` *(+ `Đồng nhịp Nấc 1` V2 → `Break Sync` V3)* | **VICTORY V4** (`K:644, O:727, Echo:0`) | **VICTORY V4** (`K:632, O:715, Echo:0`) | Giữ `Stagger` thực tế lên `The Echo` ở V3 (`119\|113 DMG`); lãi ròng toàn đội `+87\|+91 HP`. |

---

## 2. XÁC MINH CƠ CHẾ THỜI HẠN, CÔNG THỨC & KẾT NỐI BUILD THỰC TẾ (`builder.py`)

### 2.1. Kiểm chứng các cơ chế cốt lõi (17/17 `unittest` ĐẠT)
- **`Overheat` đúng từng mốc vòng:** Kích hoạt ở V4 (`59% + 42% = 101%`) → ngay lập tức mất `-12% Max HP` (`-48 HP`), nhiệt về `50%` → **khóa trọn V5** (cố xả Khe 3 ở V5 bị bắt lỗi `INVALID_EQUIPMENT_OR_STATE`) và áp **`-15% PWR/TEC`** (xác minh `PWR 20 → 17` ra đúng `44 DMG`) → cuối V5 chịu DoT **`-8% Max HP` (`-32 HP`)** rồi giải trừ → V6 xả lại bình thường.
- **`Break Sync` cooldown 1 vòng:** Bấm ở V3 → V4 bị khóa không thể bật lại Đồng nhịp (kiểm thử âm tính bắt đúng lỗi), V5 mở lại hợp lệ.
- **Công thức đầy đủ đã chạy kiểm thử:** `EVA` trần `25%`, `CRIT` trần `45%`, `Hit%` kẹp `75–100%`, `StatusRES` + `Apply%` (`Guard` chia đôi `Apply%`, `Ngoại tuyến` **không** tự miễn `DREAM`, `Cuộn Băng Analog` cộng `+25%` trong `DREAM`), độ mòn `< 20%` tụt `-15% Wpn`, chốt cơ học (`50%` không chốt / `75%` bật chốt 1 hành động / `85%` chốt tích hợp), Tiền chiến Khe 1 + Khe 3 (`Pen = min(45%, max+5%)`, nhiệt `+10%` không nhân đôi, giảm nhiệt phẳng trần `-20%` trước `TEC`), và trần sàn `10 TP` / giảm thẳng tối đa `-10 TP`.

### 2.2. Kết nối dữ liệu Build thực tế (`builds.json` — Không nhập tay `HP/INIT/Wpn/PDEF/TDEF`)
Tám hồ sơ build thực tế đã được dựng tự động từ `Character + Lv + AP + SP + Skill Tree + Weapon + Upgrade + Armor + Module` và xác thực ngân sách `AP/SP`/Level/Tier/Arc/3 khe:

| Hồ sơ Build (`builds.json`) | Chỉ số tính động (`HP · INIT · Wpn · PDEF/TDEF`) | `AP` (`Trần 40%`) | `SP` | Hiệu ứng hỗ trợ / **Chưa hỗ trợ** *(báo cáo tường minh!)* |
|---|---|---:|---:|---|
| `kael_lv8_ls03` (`K1+1`, `arm_vita_1`, `Lõi I`) | `364 HP · INIT 19 · Wpn 35 (UTOPIA) · 22/20` | `11/11 (4)` | `6/9` | `4` hỗ trợ · `0` chưa hỗ trợ |
| `lyra_lv8_ls03` (`L1+1`, `arm_vita_1`) | `280 HP · INIT 22 · Tool 34 (NT) · 15/26` | `11/11 (4)` | `6/9` | `4` hỗ trợ · `0` chưa hỗ trợ |
| `orin_lv8_ls03` (`O1+1`, `arm_welder_2`, `Lõi I`) | `469 HP · INIT 9 · Wpn 43 (NT) · 31/21` | `11/11 (4)` | `6/9` | `3` hỗ trợ · **`1` chưa hỗ trợ** (`orin_a1_passive`) |
| `kael_lv22_argus` (`K4+2`, `arm_vet_steel_5`, `Chốt`) | `826 HP · INIT 35 · Wpn 65 (UTOPIA) · 55/38` | `32/32 (12)` | `21/26` | `7` hỗ trợ · **`2` chưa hỗ trợ** (`kael_a3_rule`, `kael_a3_adv`) |
| `lyra_lv22_argus` (`L5+2`, `arm_aurum_4`, `Kế thừa`) | `554 HP · INIT 46 · Tool 70 (NT) · 31/55` | `32/32 (12)` | `17/26` | `6` hỗ trợ · **`2` chưa hỗ trợ** (`lyra_a3_rule`, `lyra_b1_active`) |
| `orin_lv22_argus` (`O3+2`, `arm_sapper_4`, `Lõi II`) | `862 HP · INIT 17 · Wpn 67 (PREWAR) · 58/40` | `32/32 (12)` | `21/26` | `6` hỗ trợ · **`3` chưa hỗ trợ** (`orin_a1_passive`, `a3_rule`, `a3_adv`) |
| `seraphine_lv20_aurum` (`S1+1`, `arm_aurum_4`, `Chốt`) | `522 HP · INIT 48 · Tool 57 (UTOPIA) · 28/48` | `29/29 (11)` | `18/23` | `2` hỗ trợ · **`7` chưa hỗ trợ** *(toàn bộ nhánh đảo lượt/ký quỹ Seraphine dành cho `3d.2b`!)* |
| `kael_lv35_endgame_b` (`K1+3B → NT 78`, `arm_core_guard_7`, `Analog II`) | `1.372 HP · INIT 35 · Wpn 78 (NT) · 90/76` | `51/51 (20)` | `35/41` | `9` hỗ trợ · **`5` chưa hỗ trợ** (`kael_b2_active`, `b3_rule`, `b3_adv`, `indep_2`, `indep_3`) |

- **Kiểm chứng chiến đấu bằng build thực tế (`party_override`):** Đưa bộ 3 dựng động `lyra_lv8_ls03 + kael_lv8_ls03 + orin_lv8_ls03` (0 chỉ số nhập tay!) vào đấu `L-S03` trên biên bất lợi `adverse` → **THẮNG SẠCH V4, `0` lỗi bất biến**.

---

## 3. KIỂM TRA SỨC CHỊU ĐỰNG NGÂN SÁCH MẠCH CHÍNH 7 ARC (`economy.py`)

Kiểm thử ngân sách mạch chính `0.1.1` (`27.000 Cred` thu vs. `26.850 Cred` chi gốc, dư chỉ `+150 Cred`) dưới áp lực tăng **`+10% / +20% / +30%`** tiêu hao vật tư–bảo trì và mua thêm **`+1 / +2` `Calibration Kit`** (`450 Cred`/bộ):

| Kịch bản chịu tải | Chi phí thực tế | Số dư cuối (Nền `27.000` hiện tại) | Số dư cuối (Đề xuất đệm **`+2.000 Cred`** → `29.000`) | Số dư thấp nhất trong 7 Arc (có đệm) |
|---|---:|---:|---:|---:|
| Chuẩn (`+0%`, `+0` CalKit) | `26.850` | `+150` | **`+2.150`** | `+440` (Arc I) |
| `+10%` vật tư, `+1` CalKit | `27.660` | **`-660` (ÂM)** | **`+1.340`** | `+403` (Arc I) |
| `+20%` vật tư, `+1` CalKit | `28.016` | **`-1.016` (ÂM)** | **`+984`** | `+368` (Arc I) |
| `+30%` vật tư, `+0` CalKit | `27.924` | **`-924` (ÂM)** | **`+1.076`** | `+332` (Arc I) |
| **Cực hạn (`+30%` vật tư, `+2` CalKit)** | `28.824` | **`-1.824` (ÂM)** | **`+176`** | **`+176` (Arc VII — luôn dương!)** |

- **Đề xuất dự phòng `[ĐỀ XUẤT — CHƯA KHÓA CÂN BẰNG]`:** Bổ sung đệm **`+2.000 Cred`** rải vào thưởng `Objective Cred` mạch chính 7 Arc (`+200` Arc I–III · `+300` Arc IV–V · `+400` Arc VI–VII → tổng `29.000 Cred`, vẫn thấp hơn rất xa mức Khám phá đầy đủ `42.400 Cred`). Mức đệm này hấp thụ trọn kịch bản `+30%` vật tư + `+2` hoàn điểm mà không tạo áp lực grind.

---

## 4. NỘI DUNG CHƯA TRIỂN KHAI & GIỚI HẠN KIỂM CHỨNG HIỆN TẠI

1. **Hiệu ứng kỹ năng & nhánh vũ khí chưa lập trình vào `engine.py` (được báo cáo tường minh trong `unsupported_effects`, không giả lập ngầm):** Toàn bộ kỹ năng đảo `INIT` / *Ký Quỹ Lượt* / *Tổng Sổ* của Seraphine, các nút Tầng 3–4 đổi luật vùng (`Phản Đòn Kép Vùng`, `Hấp Thụ Tải Khớp`, `Cắt Xích Tiếp Viện`, `Hồi Sinh Cấp Cứu`, `Xả Áp Xung Kích`, `Thay Đầu Nhanh`), nhánh đặc biệt `+3A/+3B` của 25/28 vũ khí ngoài `K1+3B/S1+3B/O5+3B`, và `Đồng nhịp Nấc 2` Arc VII.
2. **Phạm vi chưa chạy (dành cho `3d.2b` và `3d.3`):** Chưa mở rộng 18+ mẫu kẻ địch World Bible Tập 7, chưa chạy quét cân bằng Monte Carlo đa hạt giống xuyên 12 build × 12 loadout và chưa khóa bất kỳ hệ số GDD nào.
