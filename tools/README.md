# Hậu kiểm UTOPIA

Từ thư mục gốc, chạy `python3 tools/check_utopia.py`. Lệnh chỉ đọc tệp. Có thể thêm một hoặc nhiều đường dẫn Markdown, TXT hay thư mục. Bản DOCX nằm ngoài phạm vi quét. Mã thoát 0 có thể kèm cảnh báo, 1 báo lỗi canon, 2 báo lỗi đối số hoặc không có tệp phù hợp.

## Phạm vi

- Bộ quét gốc trong `.agents/skills/jrpg-canon-guard/` vẫn chạy trước. Phần mở rộng chỉ thêm cảnh báo để người biên tập đối chiếu.
- Mẫu tiếng Việt nhận diện một số cách diễn đạt về chữ ký Đêm 47, ngưỡng sửa Core, D01/D02, nhân vật tái xuất sau khi chết, lựa chọn của Lyra và tên biến trong thoại. Phần mở rộng bỏ qua khối Mermaid. Mỗi mẫu xét trong một dòng. Mốc Arc lấy từ dòng hoặc tiêu đề Markdown có một Arc rõ ràng.
- Với DREAM, so số người và số phút ghi bằng chữ số với mức tạm dùng 12 chủ thể và 20 phút. Đọc lại ngữ cảnh nhiều trạm, nhiều phiên, lời phủ định và các câu bị xuống dòng.
- Trong [gói đề xuất 1.2](../02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat/), tệp 05 chứa bảng Rin. Kiểm tra đủ và không trùng 18 tổ hợp của ba mức cải cách, hai phán quyết với Thane và ba mức hồ sơ Rin. Kiểm tra riêng ba mức của từng biến trong tám biến trường tồn và trục Lyra.
- Tệp 02, mục 5.2 là nơi duy nhất lưu bảng Seraphine. Mỗi dòng cần cả nguyên nhân và hệ quả quan hệ. Tệp 03 dẫn về bảng này. Đường 1 và 3 mỗi đường có ba mức cầu nối. Đường 2 được so theo hai nhóm mô tả đối trọng yếu và có bảo vệ. Điều kiện phụ và chú thích trong ngoặc vẫn cần đọc lại. Khi đổi tên tệp, bố cục bảng hoặc nhãn mức, cập nhật bộ đọc và kiểm tra lại.

## Rà thủ công trước khi chốt

1. Ghi mốc thời gian, nơi ở, ai có mặt, ai đã biết gì và nguồn thông tin cho từng cảnh chuyển Arc. Đối chiếu thời gian hồi phục của Nia với các mốc trong World Bible. Phân biệt liên lạc từ xa, hiện diện thực địa và vào đội chiến đấu.
2. Với từng nhánh tử vong hoặc rời nhóm, tìm người hoặc vật mang chứng cứ tới cảnh kế. Kiểm tra nhánh hồi tưởng riêng. Thử cả trường hợp thiếu chứng cứ nhưng cải cách đủ cục bộ trong bảng Thane.
3. Truy ngược mỗi Ending đến lựa chọn trước đó. Kiểm tra cái giá tháo mạng ở I, tư cách sáu ghế ở II, quyền quyết định tích lũy của Lyra và cách ly vật lý ở III. Bộ quét chưa mô phỏng đường đi xuyên bảy Arc.
4. Khi sửa bộ quét, dùng bản sao tạm của tệp 05 để thử xóa và lặp một dòng bảng Rin, bỏ một mức biến. Thử bỏ cột quan hệ trong bản sao tệp 02, chép bảng sang bản sao tệp 03 hoặc xóa liên kết. Kiểm tra các mã `RIN-COVER`, `STATE-LEVEL`, `SERA-ROW`, `SERA-COPY`, `SERA-LINK` rồi quét lại bản gốc.
