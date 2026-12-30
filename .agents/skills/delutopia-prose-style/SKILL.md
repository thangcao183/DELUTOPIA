---
name: delutopia-prose-style
description: >-
  Applies DELUTOPIA's 4-pillar Vietnamese Dark Sci-Fi JRPG literary style
  (Franz Kafka, Edgar Allan Poe, Philip K. Dick, and Blade Runner) to scene
  outlines, scene scripts, dialogue, character dossiers, and prose revisions.
  Use whenever drafting, rewriting, or polishing DELUTOPIA narrative prose,
  dialogue, atmosphere, or HD-2D scene direction alongside jrpg-canon-guard.
---

# DELUTOPIA — Bốn Trụ Cột Văn Phong (Kafka · Poe · Philip K. Dick · Blade Runner)

Chuyển hóa nền văn minh kỹ trị **UTOPIA** thành văn xuôi và lời thoại tiếng Việt tiết chế, cụ thể, lạnh mà đau — hòa quyện bốn trụ cột thẩm mỹ mà **không phá vỡ canon**, **không biến thoại thành diễn văn triết học** và **không làm rườm rà nhịp đọc HD-2D**.

## Quy Trình Áp Dụng

1. **Đọc ngữ cảnh & chọn tỷ lệ phối trộn theo Arc**
   - Luôn chạy song song với `jrpg-canon-guard` và đối chiếu [05_Tu_dien_HD2D_va_Doi_song.md](../../../04_Tong_hop/World_Bible/05_Tu_dien_HD2D_va_Doi_song.md) (mục *Một ngày bình thường* & *Lời nói và đồ vật*).
   - Mở [references/four-pillars-craft.md](./references/four-pillars-craft.md) để chọn đúng tỷ lệ 4 trụ cột cho Arc/cảnh đang viết:
     - **Arc I (`VITA`) & Arc IV (`AURUM`):** Kafka + Blade Runner.
     - **Arc II (`LABORA`) & Arc III (`DOMUS`):** Blade Runner + Philip K. Dick + Poe.
     - **Arc V (`SENTINEL`):** Kafka + Blade Runner.
     - **Arc VI (`MNEMOS`) & Arc VII (`Thành phố Trung tâm`):** Philip K. Dick + Poe.

2. **Bốn thao tác viết bắt buộc**
   - **Kafka (Thủ tục bình thản):** Dùng thì bị động lịch sự cho thông báo hệ thống (*"quyền truy cập được tạm ngưng"*); đặt ngay bên cạnh một hành động đời thường hoặc bàn tay cụ thể của người chịu hậu quả.
   - **Poe (Ám ảnh giác quan trong không gian kín):** Neo mỗi cảnh căng thẳng vào **một âm thanh hoặc vật thể lặp lại** (nhịp máy tim, tiếng máy bơm Khu 7, tiếng *tách* đồng hồ 20 phút, vết xước phút thứ 7, bốn vạch dao trên ca thiếc). Để chính nhịp lặp đó gõ vào lương tâm nhân vật thay vì tả cảm xúc trực tiếp.
   - **Philip K. Dick (Bất ổn bản thể & đời thường bình dân):** Đặt câu hỏi *"còn là cùng một người không?"* qua chi tiết rất nhỏ (phí giữ giọng theo năm ở `Memory Archive`, gói ký ức quá hoàn hảo của Dr. Voss, tiếng loa quảng cáo êm trên đầu người đỏ đèn cổ tay, đồ gia dụng biết từ chối chủ).
   - **Blade Runner (Tech-noir dọc & khoảng lặng analog):** Dựng phân tầng sáng/tối theo chiều dọc đô thị; ưu tiên thoại cực ngắn, khoảng lặng dài và đồ vật cơ học sống sót giữa thế giới số (sổ bút chì, băng từ, cầu dao cam, khóa cơ).

3. **Ranh giới chống viết hỏng (Anti-Patterns)**
   - **Không viết Poe bị sến/gothic:** Tránh tính từ cảm thán rườm rà, than khóc hay hồi tưởng dài dòng.
   - **Không viết Kafka thành biên bản khô:** Không xả điều khoản luật/công thức nợ trong thoại; giữ toán chính sách ở nhật ký/UI.
   - **Không viết Philip K. Dick vỡ luật cứng:** Không tạo ảo giác hay thuyết âm mưu phá 3 giới hạn `DREAM` và kiến trúc 2 băng thông (`Seed` ≠ `DREAM`).
   - **Không viết Blade Runner rỗng:** Mưa, đèn neon hay kính ẩm phải chở theo tầng lớp hoặc hậu quả kinh tế, không trang trí suông.

4. **Hậu kiểm sau khi viết / biên tập**
   - Tự kiểm bằng 3 phép thử: *Che tên người nói* (vẫn phân biệt được tầng lớp & nhân vật), *Đồ vật trước* (mỗi cảnh có ít nhất 1 vật thể hữu hình mang cảm xúc), và *Cắt tính từ thừa*.
   - Chạy `python3 tools/check_utopia.py` từ thư mục gốc để bảo đảm `0 ERROR, 0 WARNING`.
