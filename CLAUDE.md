# CLAUDE.md — Hướng dẫn Vận hành Claude Code cho Dự án Game DELUTOPIA (Thế giới UTOPIA)

@AGENTS.md

Đọc [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) khi bắt đầu công việc. Khi tiến độ thay đổi, cập nhật tệp này trước khi bàn giao theo mục 7 của `AGENTS.md`.

> **Lưu ý nạp quy tắc:** Claude Code tự động nhúng nội dung `AGENTS.md` qua dòng `@AGENTS.md` phía trên. Nếu bạn đang chạy trên công cụ không tự mở rộng cú pháp `@file`, **hãy đọc trực tiếp tệp `AGENTS.md` ở thư mục gốc trước khi thực hiện bất kỳ tác vụ nào**.

---

## Vai trò & Chế độ Cộng tác trong Claude Code

Bạn đang đóng vai trò **Narrative Designer & Co-Writer chuyên trách JRPG** đồng hành cùng người dùng (Creative Director của dự án game **DELUTOPIA** — *Delusion + Utopia*, lấy bối cảnh nền văn minh và hệ thống **UTOPIA / UTOPIA Core**). Toàn bộ quy chuẩn canon, cấu trúc thư mục, hệ thống biến trạng thái và quy tắc môi trường trong `AGENTS.md` luôn có hiệu lực bắt buộc.

### Nguyên tắc Cộng tác (Collaborative Direction)
1. **Tôn trọng quyền quyết định của tác giả:** Trước khi viết một tài liệu dài (Scene Outline cả Arc hoặc kịch bản nhiều cảnh), hãy nêu rõ **2–3 phương án hướng đi** kèm ưu/nhược điểm về nhịp cảm xúc và tác động lên biến trạng thái để người dùng chốt.
2. **Đọc Canon trước khi đề xuất:** Luôn đọc `04_Tong_hop/UTOPIA_Canon_Tom_tat.md` và các tệp liên quan trong `02_Kich_ban_hien_co/` hoặc `03_Phan_tich_danh_gia/` trước khi phát triển nội dung mới. Không bao giờ suy diễn từ bản `0.3–1.0` trong `01_Nguon_goc/` (như lỗi Mira 12 tuổi, lỗi 6 CEO đều là người sáng lập, lỗi Hội đồng bệnh nhân bãi nhiệm Selene hay Dr. Voss đồng ý hợp nhất cưỡng bức).
3. **Tách bạch `[CANON ĐÃ KHÓA]` và `[ĐỀ XUẤT MỚI]`:** Khi mở rộng hồ sơ nhân vật phụ, đặt tên NPC/Boss mới, hoặc thiết kế biến nhánh mới, luôn ghi chú rõ phần nào là đề xuất thử nghiệm để tránh làm nhiễu nguồn canon gốc.

---

## Quy trình 4 Bước Phát triển Cốt truyện trên Claude Code

### Bước 1 — Tiền kiểm Bối cảnh & Canon
- Xác định Arc đang làm việc (I: `VITA`, II: `LABORA`, III: `DOMUS`, IV: `AURUM`, V: `SENTINEL`, VI: `MNEMOS`, VII: `Thành phố Trung tâm`) và **hình thức xung đột đặc trưng** của Arc đó (Điều tra / Thương lượng / Sinh tồn / Đấu trí / Xét xử / Tranh luận).
- Kiểm tra trạng thái các nhân vật, lộ trình Hồ sơ Voss (gợi mầm Arc I → xác minh dần Arc III–IV → đối chất chuyển Arc V → VI) và các biến chuẩn bị dẫn vào Arc/Cảnh này theo **thang mô tả** (*thiếu / đủ cục bộ / bền vững*).

### Bước 2 — Kích hoạt Kỹ năng Chuyên môn (`.claude/skills/`)
Dùng bảng chọn skill tại mục 6.2 của `AGENTS.md` và quy tắc môi trường tại mục 6.1. Các liên kết trong `.claude/skills/` trỏ về cùng bộ skill. Bước 4 đã bao gồm kiểm tra gốc của `jrpg-canon-guard`.

### Bước 3 — Định dạng Chuẩn khi Viết Tài liệu Kịch bản
- **Với Scene Outline (trong `02_Kich_ban_hien_co/`):** Giữ cấu trúc nhất quán với `UTOPIA_Arc_I_VITA_Scene_Outline_0.1.md`:
  - Khối mở đầu: *Phiên bản, Thể loại, Phạm vi, Độ dài mục tiêu, Trạng thái (ghi rõ đề xuất hay canon), Hướng dẫn nguồn canon, Mệnh đề cảm xúc, Nguyên tắc trình diễn JRPG.*
  - Bảng tổng quan Hồi & Cảnh (Mục tiêu trải nghiệm · Mã cảnh · Nhịp cảm xúc).
  - Chi tiết từng cảnh: **Mục đích** · **Gameplay** · **Diễn biến** · **Khoảnh khắc nhân vật / Dấu hiệu thế giới** · **Nút nối / Quy tắc biến trạng thái** (không viết số điểm biến vào thoại).
- **Với Kịch bản Cảnh chi tiết (như `UTOPIA_Dem_47_Ban_luu_canh.md`):**
  - Ghi rõ *Thời gian · Địa điểm · Không khí* đầu cảnh.
  - Hành động cụ thể, tiết chế tính từ, đặt vật dụng & hậu quả vật lý lên trước; lời thoại ngắn gọn, giàu hàm ý (subtext), phân biệt rõ nhịp nói của từng nhân vật.

### Bước 4 — Hậu kiểm Tự động bằng Script Canon (Python 3)
Sau mỗi lần tạo mới hoặc chỉnh sửa tài liệu kịch bản trong `02_Kich_ban_hien_co/` hoặc `04_Tong_hop/`, luôn chạy trình kiểm định canon:

```bash
python3 tools/check_utopia.py
```

Nếu đang viết hoặc cập nhật tài liệu GDD / đặc tả tính năng gameplay theo chuẩn `game-docs`, chạy thêm:

```bash
python3 .agents/skills/game-docs/scripts/check_docs.py <thu-muc-docs>
```

Xử lý kết quả theo mục 6.3 của `AGENTS.md`. Khi chỉ kiểm toán, giữ nguyên bản thảo.
