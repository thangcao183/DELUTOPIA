# DELUTOPIA · Báo Cáo Kiểm Chứng Bộ Mô Phỏng & Khung 18 Mẫu Kẻ Địch (Đợt 3d.2b-1)

**Phiên bản:** Báo cáo 3d.2b-1 · **Ngày chạy:** `30-12-2026` · **Trạng thái:** `[ĐÃ CHẠY THỰC TẾ — CHƯA CÂN BẰNG MONTE CARLO ĐẠI TRÀ]`  
**Công cụ cục bộ (Python 3 stdlib, 0 dependency ngoài):** [tools/combat_sim/README.md](../tools/combat_sim/README.md) (`14/14` `unittest` ĐẠT trong `0.062s`; `42/42` lượt chạy `VICTORY`, `0` lỗi bất biến)  
**Tài liệu nền đối chiếu:** [World Bible Tập 7 §5](../04_Tong_hop/World_Bible/07_Ke_dich_va_Dai_canh_7_Arc.md) · [Combat Foundation 0.2.1](../02_Kich_ban_hien_co/DELUTOPIA_He_thong_Chien_dau_0.2.md) · [Character Progression 0.1.1](../02_Kich_ban_hien_co/DELUTOPIA_Tien_trien_Nhan_vat_va_Ky_nang_0.1.md) · [Equipment 0.1.1](../02_Kich_ban_hien_co/DELUTOPIA_Trang_bi_Che_tao_va_Kinh_te_0.1.md)

---

## 1. PHẦN A — KẾT QUẢ VÁ 6 ĐIỂM TÍNH ĐÚNG ĐẮN CỦA SIMULATOR

1. **ARGUS trung thực (`wall_pwr STB = 90` nguyên bản & cấm cộng hộ tống Rin khi đánh thường):**
   - Khôi phục đúng **`STB = 90`** gốc của `Nguồn Nâng Vách` (không hạ về `35`). Kiểm thử thực tế xác nhận ở `Lv 22`, *Kẹp Khóa Trục* của Orin chỉ gây **`51 STB`** (còn dư **`39 STB > 0`**) nên **không tồn tại đường vô hiệu hóa phi phá hủy 1 lượt cho đội 3 người yếu nhất trong khung 5 vòng**; cố bấm `[TÁCH SẠCH]` khi `STB > 0` bị bắt lỗi `INVALID_EQUIPMENT_OR_STATE`. *Đề xuất thiết kế tại nguồn:* Vì `Nguồn Nâng Vách` là máy quân sự không người lái (được phá hủy hợp lệ), giữ hướng phá hủy làm chuẩn; nếu muốn thêm đường phi phá hủy ở `B03`, bổ sung cần gạt xả áp cơ học ngoài tường (`Objective 100% Hit`) thay vì giảm chỉ số `STB`.
   - Cấm `basic_phys` của Kael tự cộng `rin_escort_step` (kiểm thử âm tính bắt ngay lỗi `INVALID_OBJECTIVE_EVENT`).
2. **Xác thực `ObjectiveState` nghiêm ngặt (`_validate_and_record_objective`):**
   - Mọi sự kiện mục tiêu chỉ được ghi nhận **sau khi hành động thực thi thành công** và khớp đúng **nhân vật, kỹ năng, mục tiêu, thời điểm và thứ tự**.
   - Kiểm thử âm tính chứng minh: `DREAM` bắt đúng lỗi khi tranh luận trước khi giải `Mỏ Neo`, khi đưa `Trang 4` trước `3/3` Tranh luận, hoặc khi Kael cố mạo danh Lyra; `Kors` bắt đúng lỗi khi Orin cố rút chốt vai trước khi Kael cắt mạch khung ở `C04`; `ARGUS` bắt đúng lỗi khi mở cửa thép trước khi phá Trạm Áp Chế hoặc rút nhân chứng trước `Rin 3/3`.
3. **Kiểm chứng thực thi toàn bộ `supported_effects`:**
   - Đã lập trình & kiểm thử biến thiên chỉ số/hành vi thực tế cho mọi nút gắn `supported=true`: `lyra_a1_passive` (`+10 STB` đo chênh lệch thực trên mục tiêu), `kael_a1_passive` (`+10 TP` & `+15%` sát thương chiêu kế khi phản công trúng), `kael_b1_passive` (`+15% PDEF` khi đỡ/san tải — nhận ít sát thương hơn rõ rệt), `orin_b1_passive` (tự giảm `-5 TP` trên kỹ năng rigging), `indep_1` (`+10 TP` đầu V2 chỉ khi KHÔNG bật Đồng nhịp — chặn lỗ hổng vừa bật Đồng nhịp vừa ăn thưởng), `sync_1` (hạ đỡ chung `0.70× → 0.62×` xác nhận trong nhật ký trận), cùng **tự động áp giảm `TP` trang bị/bị động** trên mọi nhân vật dựng từ `builder.py` (không phụ thuộc cờ `apply_tp_reduction`).
4. **Capstone Phòng thủ Kael/Orin (`T4`) đúng cơ chế kích hoạt có thời hạn:**
   - Học `kael_b4_cap` / `orin_b4_cap` **không còn cấp thường trực `max_reactions = 2`**; thay vào đó mở kỹ năng chủ động `capstone_kael_anchor` / `capstone_orin_leverage` (`35 TP`, `CD 3 vòng`, hiệu lực `2 vòng`) chỉ cấp thêm Reaction thứ 2 cho **phản ứng phòng thủ** (*San tải / Che chắn*). Kiểm thử xác nhận V2 hứng trọn 2 đòn phòng thủ, V4 hết hạn trở về 1, và cố dùng Reaction thứ 2 cho *Overdrive* (tấn công) bị chặn ngay bằng `ACTION_BUDGET_EXCEEDED`.
5. **Xác thực Build & Đội hình mở rộng (`builder.py`):**
   - Bổ sung kiểm tra **`min_arc` cho mọi mô-đun Khe 3**, chặn gắn `inherited_terminal` khi trước Arc V hoặc khi **Seraphine đang trong đội**, chặn trùng trang bị độc bản / mô-đun duy nhất qua `validate_party_builds`, và kiểm tra **`UNLEARNED_SKILL_USED`** ngay trong trận với nhân vật dựng động.
6. **Kinh tế thử nghiệm `29.000 Cred` & làm tròn trần số nguyên chính xác (`economy.py`):**
   - Cập nhật [Equipment 0.1.1 §5.2a](../02_Kich_ban_hien_co/DELUTOPIA_Trang_bi_Che_tao_va_Kinh_te_0.1.md) & `economy.py` lên ngân sách thử nghiệm **`29.000 Cred`** (giữ đối chiếu gốc `27.000 Cred`). Thay `math.ceil(cm * (1 + pct/100))` bằng phép chia số nguyên `(cm * (100 + pct) + 99) // 100` — sửa sai số floating-point (`580 × 1.10 = 638` thay vì `639` do IEEE-754, hạ chi `+10%` từ `27.210 → 27.208 Cred`). Dưới tải cực hạn (`+30%` vật tư + `+2` `Cal Kit`), nền `29k` vẫn dư **`+176 Cred`** (so với âm `-1.824 Cred` ở nền `27k`).

---

## 2. PHẦN B — KHUNG 18 MẪU KẺ ĐỊCH, AI THEO TRẠNG THÁI & 7 TRẬN BUILD THỰC TẾ

### 2.1. Dữ liệu 18 Mẫu Kẻ Địch (`tools/combat_sim/data/enemies.json`) & AI theo Trạng thái (`enemy_ai.py`)
- Trích xuất **đúng 18 mẫu thực địa từ World Bible Tập 7 §5** (`index 1..18`, **0 chủng loài tự bịa**):
  - **Arc I (4):** `macro_phage_unit`, `shared_perfusion_node`, `orphan_graft_mass`, `gantry_suture_rig`.
  - **Arc II (4):** `hex_limb_rig`, `shared_motor_quartet`, `dead_man_press_rig`, `arena_veteran`.
  - **Arc III (2):** `cryo_sealer_crawler`, `leviathan_intake`.
  - **Arc IV (2):** `hybrid_repossessor`, `escrow_pylon`.
  - **Arc V (1):** `argus_platform`.
  - **Arc VI–VII (5 thực thể `DREAM`):** `the_echo`, `the_choir`, `the_unfinished`, `the_nameless`, `the_witness`.
- **AI chọn hành động theo trạng thái trận (`enemy_ai.py`):** Đọc trực tiếp `% HP`, trạng thái bộ phận (`part_active`), cooldown kỹ năng, hành động lặp của người chơi (`The Echo`), vòng chẵn/lẻ (`The Choir` luân phiên điệp khúc & cầu xin dừng lại, `LEVIATHAN` xoáy nước vòng chẵn), người mang đồ `UTOPIA` (`Hybrid Repossessor`), và thực thi quy tắc bản thể (**khóa an toàn `1 HP` cho ý thức sống `The Choir`/`The Nameless`**, phá khoang ngực `Dead-Man Press Rig` gây **`civilian_loss = 1` & `DEFEAT`**!).

### 2.2. Kết quả Chạy Thực Tế: 7 Kịch Bản Regression + 7 Trận Build Thực Tế Arc I–VII (`42/42` lượt)

| Bộ kiểm chứng (`suite`) | Số lượt (`×3` chế độ) | `Win Rate` | `Clean Victory` | `Avg Rounds` | `Avg HP Loss` | `Peak Heat / JS` | `CivLoss / InfraDmg` |
|---|---:|---:|---:|---:|---:|---|---|
| **Regression (7 fixture Combat Foundation)** | `21` | **`100.0%`** | **`100.0%`** | `4.57` | `23.95%` | `59% / 2/2` | `0 / 0` |
| **Arc I–VII Build thực tế (`arc_encounters.json`)** | `21` | **`100.0%`** | **`100.0%`** | `2.43` | `9.17%` | `37% / 2/2` | `0 / 0` |
| **TỔNG HỢP (`metrics.py`)** | **`42`** | **`100.0%`** | **`100.0%`** | **`3.50`** | **`16.61%`** | **`59% / 2/2`** | **`0 / 0`** |

- **Chi tiết 7 trận Arc I–VII theo 5 dạng trận bắt buộc (`standard`):**
  1. `arc1_vita_protect` (*đặt tên bảo vệ mục tiêu, thực tế mới là hạ toàn bộ kẻ địch: chưa có máy tim hay bể tạng nào có thể thua · Lv 5*): **VICTORY V4**, HP mất `20.44%`, `CivLoss 0`, `0` hiệu ứng chưa hỗ trợ.
  2. `arc2_labora_clean_detach` (*Tách sạch `Dead-Man Press Rig` · Lv 9*): **VICTORY V2**, cứu thợ ngất giữ `Part HP 140/140`, HP mất `9.24%` *(kiểm thử âm tính chứng minh phá vỡ ngực gây `DEFEAT` + `CivLoss = 1`)*.
  3. `arc3_domus_time_pressure` (*Áp lực `4` vòng · Lv 15*): **VICTORY V1** (`1` hiệu ứng chưa hỗ trợ: `orin_a1_passive`).
  4. `arc4_aurum_free_destroy` (*Phá hủy tự do đội 4 người có Seraphine · Lv 20*): **VICTORY V2**, HP mất `2.66%` (`8` hiệu ứng chưa hỗ trợ, chủ yếu nhánh đảo lượt Seraphine).
  5. `arc5_sentinel_argus_free` (*Phá hủy tự do đội 3 người thiếu Seraphine · Lv 22*): **VICTORY V1**, HP mất `7.26%` (`7` hiệu ứng chưa hỗ trợ).
  6. `arc6_mnemos_dream_choir` (*Nhận thức `DREAM` giải cứu ý thức sống · Lv 30*): **VICTORY V4**, giải cứu `The Choir` bằng `3/3` *Tách Âm Vực* & phá `The Unfinished`, HP mất `10.93%` (`4` hiệu ứng chưa hỗ trợ).
  7. `arc7_core_dream_witness` (*Nhận thức `DREAM` thích ứng 3 góc nhìn · Lv 35*): **VICTORY V3**, vượt `The Witness` với đúng `3/3` thành viên Kael–Lyra–Orin, HP mất `13.69%` (`10` hiệu ứng chưa hỗ trợ).

---

## 3. TÍN HIỆU CÂN BẰNG SỚM & NỘI DUNG CHƯA TRIỂN KHAI (CHUYỂN SANG `3d.2b-2` / `3d.3`)

- **Tín hiệu cân bằng sớm phát hiện từ build thực tế (chưa tự chỉnh cân bằng tại `3d.2b-1`):** Ở `Arc III` (`cryo_sealer_crawler 310 HP`) và `Arc V` (`argus_platform 210 HP`), đội dựng động có vũ khí `+1/+2` & Lõi Tiền chiến kết thúc kẻ địch đơn lẻ ngay **V1** (`Avg Rounds = 2.43`). Đây là dữ liệu thực tế quan trọng để **Đợt `3d.2b-2` / `3d.3`** điều chỉnh mật độ tổ đội địch (2–3 đơn vị/trận) và đường cong HP giữa–cuối game.
- **Hiệu ứng vẫn đang `unsupported` (báo cáo tường minh trong mọi lần chạy):** Toàn bộ nhánh đảo lượt/ký quỹ Seraphine (`7` nút), các nút đổi luật Tầng 3–4 vùng của Kael/Lyra/Orin (`13` nút), `indep_2/3` & `sync_2/3`, và nhánh công năng đặc biệt `+3A/+3B` của 25/28 vũ khí.
- **Giới hạn bổ sung (đính chính 01-01-2027, chưa sửa trong mã):**
  - *Đóng Băng Bảo Lãnh* và *Cầu Chuyển Mạch* (bản nền và bản kế thừa) mới chỉ trừ `TP` và ghi nhật ký; chưa ngắt chi viện, hồi giáp hay tạo lá chắn, và mô phỏng chưa tự báo `unsupported` cho hai kỹ năng này.
  - *Khóa Xác Thực* do đòn địch gắn, *Êm Dịu Nhân Tạo* và *Hút Mảnh Cảm Giác* mới là nhãn, chưa đổi chỉ số hay chặn kỹ năng. HP mất ở trận Arc IV, VI, VII vì vậy là cận dưới.
  - Trận `ARGUS` build động chưa có Rin và cho đánh thẳng thân máy, nên không dùng để đánh giá `B02–B03` Arc V.
  - Trận Arc II để Orin làm cả hai việc kẹp và rút chốt; trận Arc IV ghép hai kẻ địch không cùng cảnh. Cả hai là trận thử số liệu, chưa đúng cảnh trong đề cương.
- **Chưa chạy:** Chưa chạy Monte Carlo đại trà nhiều hạt giống, chưa cân bằng boss toàn bộ 7 Arc và chưa triển khai Scene Script.
