# Bàn giao bộ logo và quy chuẩn sử dụng

Phần bộ file phỏng theo vnlogos (`vn-logo/references/giao.md`, MIT); phần quy chuẩn sử dụng do TUPN tổng hợp.

## Bộ file tối thiểu

| File | Dùng cho |
|---|---|
| `symbol.svg`, `symbol-dark.svg`, `symbol-mono.svg` | biểu tượng: màu/nền sáng, màu/nền tối, một màu (`currentColor`) |
| `wordmark.svg` (+ dark, mono) | chữ đã outline |
| `lockup-ngang.svg` (+ dark, mono) | biểu tượng trái, chữ phải: header, biển ngang |
| `lockup-doc.svg` (+ dark, mono) | biểu tượng trên, chữ dưới: biển đứng, ly, túi, bao bì |
| `favicon.svg` (+ PNG 16/32/48) | tab trình duyệt — bản đơn giản hóa |
| `app-icon.svg` (+ PNG 180/512/1024) | icon ứng dụng bo góc |
| `maskable.svg` (+ PNG 512) | Android/PWA: tràn nền, hình trong vùng an toàn 80% |
| `palette.css` / `tokens.json` | biến màu sáng/tối, mã màu, tương phản đo được |
| (tùy) component React/HTML, trang preview | dùng trong sản phẩm số |

Chưa có thì nói rõ: `.ico` (thường không cần: `favicon.svg` + PNG 32 là đủ), file CMYK/Pantone cho in offset (phải chuyển màu và in thử), AI/EPS gốc nếu khách cần cho nhà in.

Dùng trong HTML:
```html
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/app-icon-180.png">
```

**Đặt tên file:** không dấu, chữ thường, gạch nối (`ten-thuong-hieu-lockup-ngang-mono.svg`) để không vỡ tên trên máy in, email, web.

Nếu agent có môi trường chạy code: sinh các phiên bản từ hai bản gốc + một file cấu hình (màu, khoảng cách lockup) bằng script, không sửa tay từng file. Bộ công cụ đầy đủ có sẵn trong vnlogos: `npx skills add RinNguyens/vnlogos --skill vn-logo` (cần Node 18+, Python fontTools, Chrome để xuất PNG).

## Quy chuẩn sử dụng logo (đưa vào guideline hoặc file HUONG-DAN.md)

- **Cấu trúc:** lưới dựng, tỉ lệ các thành phần (chỉ để trình bày, không có trong file dùng).
- **Vùng an toàn:** khoảng trống quanh logo bằng chiều cao một bộ phận dễ đo (ví dụ chiều cao chữ đầu của wordmark); không yếu tố nào được xâm phạm. Tên có dấu chồng hoặc dấu nặng: đo từ hộp bao cả dấu.
- **Kích thước tối thiểu:** riêng cho biểu tượng, lockup ngang, lockup dọc; riêng cho in (mm) và màn hình (px). Gợi ý: symbol 16 px; lockup ngang khi chữ còn cao ≥ 10 px; nhỏ hơn thì dùng symbol một mình; tagline bỏ ở cỡ nhỏ.
- **Phiên bản theo nền:** bản màu trên `paper`; bản tối trên nền tối; bản đơn sắc khi in một màu, khắc, thêu, đóng dấu; danh sách nền màu được phép; trên ảnh phải đủ tương phản (thêm lớp phủ nếu cần).
- **Vị trí ưu tiên:** ví dụ góc trên trái cho ấn phẩm in và web; tránh đặt giữa văn bản.
- **Sai cách dùng** (minh họa bằng lời hoặc hình): kéo méo, xoay, đổi màu ngoài bảng, thêm bóng đổ/viền/glow, đặt trên nền rối không có vùng đệm, tách chữ khỏi hình rồi xếp lại kiểu khác, đổi font chữ trong logo, thay đổi vị trí biểu tượng và chữ.
- **Thi công:** chọn âm/dương/đơn sắc theo chất liệu; khắc/đắp nổi cần cỡ lớn hơn và vùng an toàn rộng hơn.
- **Font và giấy phép:** tên font, giấy phép, nơi tải, thông số outline.
- **Màu:** HEX, RGB (+ CMYK/Pantone ước lượng) của bốn màu ở hai chế độ, kèm chất liệu.
- **Đồng thương hiệu** (logo đứng cạnh logo chủ đầu tư, đối tác, nhà tài trợ): khoảng cách tối thiểu bằng một vùng an toàn mỗi bên, cân theo kích thước quang học chứ không theo chiều cao hộp, có thể thêm vạch phân cách mảnh.
- **Linh hoạt có kiểm soát:** khi nào dùng biểu tượng một mình, khi nào được thêm họa tiết lễ hội (Tết, sinh nhật thương hiệu) mà vẫn giữ dấu cốt lõi.

## Giới hạn phải nói rõ

- **Chưa phải tra cứu nhãn hiệu.** Trước khi đăng ký hay in số lượng lớn, khách nên tra tại Cục Sở hữu trí tuệ (ipvietnam.gov.vn) và hỏi luật sư. Nhãn hiệu được bảo hộ phải gia hạn định kỳ (thông tin tham khảo: mỗi 10 năm — kiểm lại quy định hiện hành).
- **Giấy phép font:** đã kiểm hay chưa.
- **Tên miền, mạng xã hội:** chưa kiểm, không đăng ký hộ.
- **Bản in:** màu màn hình khác màu in; in thử trên đúng chất liệu (kraft, ly nhựa, vải).
- **Văn hóa:** hình dùng vật/công trình/hoa văn địa phương mà chưa có người địa phương xem thì ghi rõ.
- **Bài thử chưa làm:** liệt kê.
