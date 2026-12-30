# DELUTOPIA · Báo Cáo Kiểm Chứng Mô Phỏng Chiến Đấu (Đợt 3d.1)

**Phiên bản:** Báo cáo Mô phỏng 3d.1 · **Ngày chạy:** `30-12-2026` · **Trạng thái:** `[ĐÃ CHẠY THỰC TẾ — CHƯA CÂN BẰNG ĐẠI TRÀ]`  
**Công cụ thực thi cục bộ (Python 3 stdlib, 0 dependency ngoài):** [tools/combat_sim/run_sim.py](../tools/combat_sim/run_sim.py) · [tools/combat_sim/engine.py](../tools/combat_sim/engine.py) · [tools/combat_sim/test_combat_sim.py](../tools/combat_sim/test_combat_sim.py)  
**Tài liệu đối chiếu:** [Hệ thống Chiến đấu 0.2.1](../02_Kich_ban_hien_co/DELUTOPIA_He_thong_Chien_dau_0.2.md) · [Tiến triển Nhân vật 0.1.1](../02_Kich_ban_hien_co/DELUTOPIA_Tien_trien_Nhan_vat_va_Ky_nang_0.1.md) · [Trang bị, Chế tạo & Kinh tế 0.1.1](../02_Kich_ban_hien_co/DELUTOPIA_Trang_bi_Che_tao_va_Kinh_te_0.1.md)

---

## 1. TÓM TẮT KẾT QUẢ CHẠY THỰC TẾ (`3d.1`)

- **Kiến trúc tách dữ liệu hoàn toàn khỏi mã:** Toàn bộ chỉ số nhân vật (`characters.json`), 28 vũ khí & mô-đun Khe 3 (`equipment.json`), kỹ năng (`skills.json`) và 7 kịch bản của 5 trận mẫu (`encounters.json`) nằm trong [tools/combat_sim/data/](../tools/combat_sim/data/). Bộ máy `engine.py` **không đọc `doc_reference` và không hardcode bất kỳ kết quả thắng hay con số sát thương nào**; mọi lượt đánh được tính trực tiếp từ công thức gốc ở cả 3 chế độ: **`standard` (`1.00`)**, **`adverse` (`0.95` người chơi / `1.05` đối thủ)** và **`seeded_rng` (`seed=47`)**.
- **Kết quả kiểm thử tự động (`python3 -m unittest discover -s tools/combat_sim -v`):** **`12 / 12` kiểm thử ĐẠT** trong `0.011s`:
  - Xác minh toàn bộ **28 vũ khí tăng nghiêm ngặt `+0 < +1 < +2 < +3`** trong đúng dải `16–86`.
  - Xác minh `AP cap = max(1, floor(AP × 40%))`, `Orin Lv 35 Auto = 47/47/24/24/33/34`, và cả 4 nhân vật khớp tổng `260` ở `Lv 35` qua phân bổ `AP` trung tính hợp lệ.
  - **`21 / 21` lượt chạy** (7 kịch bản × 3 chế độ) đạt **`0` lỗi kiểm thử bất biến** (0 âm `TP`, 0 vượt ngân sách hành động, 0 sai thứ tự `INIT`, 0 dùng trùng Thiết bị Đối soát kế thừa, 0 vượt trần `Chain`, 0 phá nhầm `Part HP` khi `[TÁCH SẠCH]`).
  - **`7 / 7` bài kiểm thử tiêm lỗi cố ý (*fault-injection*) ĐẠT:** Chứng minh bộ kiểm thử tự động bắt được ngay lập tức lỗi âm `TP`, vượt 1 Hành động Chính/vòng, 2 người cùng dùng Thiết bị Đối soát kế thừa, ép đòn nặng ở `JS 2/2`, xả `Overdrive` khi thiếu `Chain`, phá nhầm `Part HP` khi `[TÁCH SẠCH]` và đảo thứ tự `INIT`.

---

## 2. BẢNG KẾT QUẢ 7 KỊCH BẢN (5 TRẬN MẪU × 3 CHẾ ĐỘ)

| Kịch bản (`encounter_id`) | `standard (1.00)` | `adverse (0.95 / 1.05)` | `seeded_rng (seed=47)` | Lỗi bất biến (`Audit`) | Trạng thái khớp tài liệu |
|---|---|---|---|---:|---|
| **`vita_lv3`** *(Arc I · Lv 3)* | **VICTORY V3** (`K:157, L:224`) | **VICTORY V3** (`K:152, L:224`) | **VICTORY V3** (`K:161, L:224`) | `0` | Có sai lệch `+11/+13 HP` Kael *(xem §3.1)* |
| **`elite_ls03_lv8`** *(Arc II · Lv 8)* | **VICTORY V4** (`K:306, L:224, O:180, H:34%`) | **VICTORY V4** (`K:303, L:220, O:169, H:34%`) | **VICTORY V4** (`K:306, L:227, O:180, H:34%`) | `0` | Có sai lệch Orin HP & Heat do dải hệ số `1.35–1.40×` *(§3.2)* |
| **`kors_lv9_build_a`** *(Arc II · 6 vòng)* | **VICTORY V6** (`K:257, O:396`, `PartHP 170/170`) | **VICTORY V6** (`K:250, O:394`, `PartHP 170/170`) | **VICTORY V6** (`K:259, O:396`, `PartHP 170/170`) | `0` | Lệch làm tròn `+1 HP` Kael; **Tách sạch 100%** |
| **`kors_lv9_build_b`** *(Arc II · 6 vòng)* | **VICTORY V6** (`K:263, O:351, L TP:30`, `PartHP 150/150`) | **VICTORY V6** (`K:256, O:347`, `PartHP 150/150`) | **VICTORY V6** (`K:263, O:351`, `PartHP 150/150`) | `0` | Lệch `+2 HP` Kael & **`+10 TP` Lyra** *(§3.3)*; **Điểm Ngắt 3 vòng chạy đúng!** |
| **`argus_lv22_3p`** *(Arc V · 3 người)* | **VICTORY V4** (`K:352, L:462, O:568`) | **INCOMPLETE V4** (`wall_pwr` còn **`4/195 HP`** ở `1.60×`!) | **INCOMPLETE V4** (`wall_pwr` còn **`3/195 HP`** ở `1.60×`!) | `0` | **Phát hiện quan trọng nhất (`1.60×` vs `1.65×`)** *(xem §3.4!)* |
| **`dream_lv30_sync0`** *(Arc VI · Nấc 0)* | **VICTORY V4** (`K:662, O:622, Echo:244`) | **VICTORY V4** (`K:652, O:604, Echo:251`) | **VICTORY V4** (`K:664, O:626, Echo:244`) | `0` | Lệch làm tròn `+1 HP` Kael *(§3.5)* |
| **`dream_lv30_sync1`** *(Arc VI · Nấc 1→Break)* | **VICTORY V4** (`K:644, O:727, Echo:0`) | **VICTORY V4** (`K:632, O:715, Echo:0`) | **VICTORY V4** (`K:646, O:734, Echo:0`) | `0` | Lệch `+1 HP` Kael; **lãi ròng đội `+87/+91 HP` xác nhận đúng!** |

---

## 3. BÁO CÁO SAI LỆCH CHÍNH XÁC GIỮA MÔ PHỎNG & TÀI LIỆU + ĐỀ XUẤT SỬA TẠI NGUỒN

Nhờ không hardcode số liệu, bộ mô phỏng phát hiện **6 sai lệch thực tế** trong bảng tính tay ở [DELUTOPIA_He_thong_Chien_dau_0.2.md](../02_Kich_ban_hien_co/DELUTOPIA_He_thong_Chien_dau_0.2.md) và [DELUTOPIA_Tien_trien_Nhan_vat_va_Ky_nang_0.1.md](../02_Kich_ban_hien_co/DELUTOPIA_Tien_trien_Nhan_vat_va_Ky_nang_0.1.md):

1. **Sai lệch #1 (`vita_lv3` — Kael HP lệch `+11 | +13`):**
   - *Nguyên nhân thực:* Đầu mục `§8.1` ghi `Bảo vệ #1/#2` có `PWR 14, Wpn 18` (`PATK = 46`, đánh vào Kael `PDEF 21` ra `25` sát thương thường / `16` khi đỡ `0.65×`), nhưng bảng diễn biến `§8.1` lại tính theo `29` thường / `19` đỡ (tức là `PATK = 50`).
   - *Đề xuất sửa tại nguồn:* Chốt chỉ số `Bảo vệ #1/#2` thành `PWR 16, Wpn 18` (`PATK = 50`) HOẶC cập nhật bảng `§8.1` theo `PWR 14, Wpn 18` (`Kael HP 157 | 152`).
2. **Sai lệch #2 (`elite_ls03_lv8` — Lõi còn HP ở V4 khiến Orin chịu thêm 1 đòn Slam ở mốc `1.00`, và Heat lệch `-25%`):**
   - *Nguyên nhân thực:* Tài liệu Character Progression `0.1.1 §4.3` ghi dải hệ số *Cô Lập Mạch* là **`1.35–1.40×`**. Khi JSON đặt ở đáy dải **`1.35×`**, Lyra đánh thiếu `4 DMG` ở V1 và thiếu `11 DMG` ở V4 khiến Lõi sống sót qua lượt Kael ở `1.00` (Orin phải kết liễu sau khi hứng thêm `Slam -90 HP`, đồng thời không xả Tiền chiến ở V4 nên nguội thêm `-25% Heat → 34%`). Ngoài ra, `Elite AoE` trong bảng `§8.2` tính theo `PATK = 82` thay vì `84`.
   - *Đề xuất sửa tại nguồn:* **Xóa toàn bộ ký hiệu dải hệ số** trong cây kỹ năng — chốt cứng *Cô Lập Mạch* = **`1.40×`** và ghi rõ `PWR/Wpn` của *Máy Kiểm Định* trong `§8.2`.
3. **Sai lệch #3 (`kors_lv9_build_b` — `Lyra TP` cuối V6 là `30` thay vì `20`):**
   - *Nguyên nhân thực:* Ở `C04 V2` (V6), Lyra thực hiện thao tác mục tiêu *Kiểm tra vai* (`Objective +10 TP`), nâng `TP` từ `20 → 30`, trong khi bảng `§8.3b` ghi sót cộng `+10 TP`. Các chỉ số Kael lệch `+1/+2 HP` do nhân hệ số quét mob `0.78×/0.80×` làm tròn xuống.
   - *Đề xuất sửa tại nguồn:* Cập nhật `Lyra TP = 30` ở cuối `§8.3b` và ghi rõ hệ số mob `C03` trong bảng đầu mục.
4. **Sai lệch #4 (`argus_lv22_3p` — PHÁT HIỆN QUAN TRỌNG NHẤT: `Nguồn Nâng Vách` sống sót ở `4/195 HP` trong biên bất lợi `0.95`!):**
   - *Nguyên nhân thực:* Character Progression `0.1.1 §4.4` ghi *Xả Tụ Xuyên Giáp* ở dải **`1.60–1.65×`**. Khi JSON chọn đáy dải **`1.60×`**, Orin (`PATK 146`, `Pen 35%`, `eff_DEF 32`) gây `201 DMG` ở `1.00` (đủ phá `195 HP`) **NHƯNG chỉ gây `191 DMG` ở biên `0.95`** (thiếu đúng **`4 HP`** → `INCOMPLETE` trong 4 vòng!). Kiểm thử phụ `test_argus_adverse_passes_when_prewar_piston_locked_at_165` xác nhận khi chốt cứng `1.65×`, Orin gây `208 | 198 DMG` và thắng sạch ở cả 3 chế độ!
   - *Ngoài ra (Orin HP `+23/+25` trong `ARGUS`):* `Súng Sóng Âm` trong `§8.4` gây `59` lên Orin (`TDEF 38`) nhưng chỉ `53` lên Lyra (`TDEF 50`) — chứng tỏ **Súng Sóng Âm là đòn Kỹ thuật (`Tech`, đối chiếu `TDEF`)**, không phải đòn Vật lý (`PDEF`).
   - *Đề xuất sửa tại nguồn:* **(a)** Chốt cứng *Xả Tụ Xuyên Giáp* = **`1.65×`** (xóa dải `1.60–1.65×`); **(b)** Ghi rõ `Súng Sóng Âm` dùng sát thương **`Tech`** (`TATK = 97–103`, đối chiếu `TDEF`) trong `§8.4` và `encounters.json`.
5. **Sai lệch #5 (`dream_lv30_sync0/1` — Kael HP lệch `+1` & Stagger trên `The Echo`):**
   - *Nguyên nhân thực:* Ở V1, `floor((172 × 1.23 - 61) × 0.65) = floor(97.86) = 97` thay vì `98` (`+1 HP` làm tròn). Đáng chú ý hơn, ở nhánh `Đồng nhịp Nấc 1`, bộ mô phỏng phát hiện combo Kael (`STB 52`) + Orin (`STB 55`) ở V2 đã đưa **`The Echo` (`STB 100`) vào trạng thái `Stagger`**, nên ở V3 Kael kết liễu `The Echo` với `119 | 113 DMG` (còn dư sát thương hơn cả bản tính tay `92 | 87 DMG`!).
   - *Đề xuất sửa tại nguồn:* Giữ nguyên cơ chế `Stagger` chuẩn và cập nhật nhẹ số liệu làm tròn V1 (`97 | 102 DMG`) khi khóa GDD.
6. **Sai lệch cấu trúc định nghĩa cần lưu ý cho `3d.2`:**
   - Bộ mô phỏng cũng chỉ ra cần chuẩn hóa **quy tắc đếm thời hạn trạng thái/điểm ngắt** trong GDD: trạng thái áp dụng trong vòng `R` chỉ bắt đầu trừ thời hạn từ cuối vòng `R+1` để `Exposed (1 vòng)` luôn sống qua vòng kế tiếp và `Điểm Ngắt Khóa Dấu (3 vòng)` sống đủ 3 vòng tiếp theo (`C03 V1 → C03 V2 → C04 V1`).

---

## 4. PHÂN BIỆT PHẦN ĐÃ CHẠY THỰC TẾ VS. PHẦN CÒN GIẢ ĐỊNH

| Phạm vi | Trạng thái | Ghi chú minh bạch |
|---|---|---|
| **Kiểm định đại số 7 kịch bản (5 trận mẫu) × 3 chế độ (`21` lượt chạy)** | **ĐÃ CHẠY THỰC TẾ** | Chạy bằng `tools/combat_sim/run_sim.py`, 0 lỗi bất biến, báo cáo đầy đủ 6 sai lệch thực so với bản tính tay. |
| **Kiểm thử tự động 6 lớp lỗi (`fault-injection`) & dữ liệu 28 vũ khí / Orin `Lv 35`** | **ĐÃ CHẠY THỰC TẾ** | `12/12` `unittest` đạt trong `0.011s` (`tools/combat_sim/test_combat_sim.py`). |
| **Cân bằng đại trà 18+ mẫu kẻ địch World Bible Tập 7 & 12 build × 12 loadout** | **CHƯA KIỂM CHỨNG** | Chuyển sang **Đợt `3d.2`–`3d.3`** sau khi tác giả duyệt báo cáo `3d.1` và chốt các đề xuất sửa hệ số gốc ở §3. |
| **Tỷ lệ thắng dài hạn, rủi ro *dominant strategy* & tiêu hao `Cred`/vật tư qua chuỗi dungeon liên tiếp** | **CHƯA KIỂM CHỨNG** | Sẽ mô phỏng Monte Carlo đa hạt giống ở **Đợt `3d.2`–`3d.3`**; hiện tuyệt đối chưa tuyên bố cân bằng toàn game. |
