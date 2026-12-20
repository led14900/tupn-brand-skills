---
name: brand-guideline-vn
description: Soạn TÀI LIỆU quy chuẩn nhận diện thương hiệu (brand guideline, brand book, brand manual, cẩm nang / sổ tay nhận diện) bằng tiếng Việt hoặc song ngữ từ tài sản thương hiệu có sẵn — tính cách, logo (phiên bản, vùng an toàn, kích thước tối thiểu, nền cho phép, cách dùng sai), màu (mã HEX/RGB/CMYK/Pantone, tỉ lệ, cặp chữ/nền đo tương phản), chữ (font chính, font thay thế, quy tắc riêng cho chữ Việt có dấu), họa tiết, hình ảnh, bố cục, ứng dụng, linh hoạt, quy trình duyệt — kèm quick guide 1 trang và design tokens. Dùng khi người dùng nói "làm brand guideline", "viết cẩm nang thương hiệu", "brand book", "quy chuẩn logo", "hướng dẫn dùng logo cho đối tác/nhà in", "chuẩn hóa guideline cũ", "dịch guideline sang tiếng Việt", "design tokens", "logo usage guide", hoặc gửi logo, màu, font và muốn một tài liệu quy chuẩn. Không dùng để thiết kế hay chấm logo (dùng logo-design-vn); rà soát độ đồng bộ thực tế, kế hoạch rebrand (dùng brand-identity-system-vn); góp ý một poster, banner (dùng design-review-vn).
---

# Soạn brand guideline

Guideline tốt giúp **người không phải designer** (nhân viên, đại lý, nhà in, agency mới) dùng nhận diện đúng mà không cần hỏi lại. Vì vậy nó phải cụ thể (có số đo, mã màu, ví dụ đúng/sai), ngắn gọn ở phần hay dùng, và nói rõ chỗ nào được linh hoạt. Thuộc bộ skill Thiết kế & Nhận diện thương hiệu TUPN; phần quy chuẩn bàn giao logo có tham khảo vnlogos (MIT).

## Chọn chế độ

| Chế độ | Khi nào | Đầu ra |
|---|---|---|
| **Guideline đầy đủ** (mặc định) | có logo + màu + font, cần tài liệu quy chuẩn | tài liệu theo khung 12 phần |
| **Quick guide 1 trang** | cho đại lý, nhà in, nhân viên mới | 1 trang: logo, vùng an toàn, cỡ tối thiểu, màu, font, 6 điều cấm |
| **Chuẩn hóa guideline cũ** | guideline rời rạc, thiếu, lỗi thời, hoặc bằng tiếng Anh cần bản Việt | bảng rà soát theo khung 12 phần (Có / Thiếu / Mâu thuẫn / Lỗi thời) + bản viết lại; giữ nguyên mọi số đo, mã màu gốc, ghi lịch sử phiên bản |
| **Design tokens** | cần cho web/app | `tokens.json` + CSS variables từ `assets/tokens-template.json` |
| **Phụ lục riêng** | thêm thương hiệu nhánh, dự án, bản song ngữ, bộ quy chuẩn cho một điểm chạm | phụ lục bám tài liệu lõi, chỉ nêu phần khác |

Câu đầu nói chế độ và định dạng sẽ giao (tài liệu, slide, markdown…). Nếu môi trường có công cụ tạo tài liệu/slide, dùng nó; không thì giao markdown có cấu trúc rõ để dàn trang sau.

## Quy trình

1. **Thu thập** (hỏi gộp một lượt những gì thiếu):
   - Tên thương hiệu (đúng dấu), ngành, khách hàng, định vị, sứ mệnh/giá trị, tính cách (3–5 tính từ), câu chuyện logo.
   - File logo và các phiên bản; mã màu hiện có; font và giấy phép; họa tiết; ảnh mẫu; ấn phẩm đang dùng.
   - Ai sẽ dùng guideline (nội bộ, đại lý, nhà in, agency) và các điểm chạm chính.
   Thiếu dữ liệu → để trống có đánh dấu `[CẦN BỔ SUNG: …]`, **không bịa** số đo, mã Pantone, giấy phép.

   Đầu vào hay gặp:
   - *Chỉ có một ảnh logo (PNG/JPG):* mã màu lấy từ ảnh là ước lượng — ghi rõ và xin mã gốc; tên font đoán từ hình chỉ là phỏng đoán, ghi `[CẦN XÁC NHẬN]`; nhắc cần file vector và các phiên bản còn thiếu (đơn sắc, âm bản).
   - *Chưa có logo hoặc logo chưa ổn:* dừng, chuyển sang logo-design-vn trước; guideline viết trên logo sẽ đổi là công cốc.
   - *Guideline cũ dạng PDF/slide:* đọc hết trước khi viết; lập bảng rà soát; không âm thầm đổi quy định cũ — mọi thay đổi nêu lý do.
   - *Chỉ có ấn phẩm, không có quy chuẩn:* suy ra quy chuẩn ngầm từ cách dùng lặp lại nhiều nhất, đánh dấu `[SUY RA — CẦN DUYỆT]`.
   - *Thương hiệu B2B, dự án, song ngữ:* thêm quy định tên thương hiệu ở từng ngôn ngữ, đồng thương hiệu, mẫu văn bản và slide (xem `references/ung-dung-diem-cham.md`).
2. **Xác minh dữ liệu:**
   - Tương phản: ink ≥ 4,5:1 và brand ≥ 3:1 với nền; lập bảng cặp chữ/nền được phép. Có môi trường chạy code: `python3 scripts/contrast.py <paper> <ink> <brand> [accent]` và `python3 scripts/contrast.py --pairs <các màu>`. Không có: tính tay theo công thức ở mục 4 của `references/khung-guideline.md` và ghi "ước lượng".
   - Font chính và font thay thế đủ chữ Việt ở mọi độ đậm sẽ quy định (gõ thử "Ấ Ễ Ộ Ở Ữ ẵ ỹ đ Đ"; chữ khác kiểu hoặc ô vuông là thiếu). Chưa kiểm được thì ghi `[CẦN KIỂM: font đủ dấu]`.
   - Mã màu nhất quán giữa các hệ (HEX khớp RGB). CMYK/Pantone chuyển từ màn hình là ước lượng, phải in thử.
3. **Dàn khung** theo `references/khung-guideline.md` (12 phần). Bỏ phần không áp dụng và nói vì sao; thương hiệu nhỏ có thể gộp còn 6–8 phần.
4. **Viết** theo nguyên tắc dưới đây; dùng mẫu câu trong `assets/guideline-template.md`.
5. **Tự kiểm** bằng checklist cuối file này.
6. **Giao:** tài liệu + quick guide 1 trang + (nếu cần) tokens; liệt kê phần `[CẦN BỔ SUNG]`.

## Nguyên tắc viết

- **Cụ thể, đo được:** "vùng an toàn bằng chiều cao chữ H của wordmark", "tối thiểu 24 mm in / 120 px màn hình", không "để logo thoáng".
- **Mỗi quy tắc kèm lý do một dòng:** người làm theo dễ nhớ và biết khi nào được linh hoạt.
- **Đúng/sai bằng ví dụ:** mỗi phần quan trọng có "Nên" và "Không nên".
- **Phân tầng tuân thủ:** *bắt buộc* (logo, màu chính, font chính ở ấn phẩm quy chuẩn) — *khuyến nghị* (bố cục, ảnh) — *linh hoạt* (ấn phẩm chiến dịch, mùa lễ hội).
- **Tiếng Việt chuẩn, thuật ngữ có kèm tiếng Anh lần đầu** (vùng an toàn – clear space; giãn dòng – leading); dùng một từ cho một khái niệm trong cả tài liệu (bảng thuật ngữ ở mục 12 của mẫu).
- **Quy tắc riêng cho chữ Việt là bắt buộc**, không phải phụ lục: đủ dấu, font đủ chữ, giãn dòng theo chữ có dấu, không cắt dấu, cách viết số và ngày — vì đây là lỗi người dùng guideline phạm nhiều nhất.
- **Viết cho người dùng, không cho designer khoe:** phần hay tra nhất (logo, màu, font) đặt đầu và ngắn.
- **Không hứa pháp lý:** phần bảo hộ nhãn hiệu chỉ mang tính tham khảo.

## Checklist trước khi giao

- [ ] Có đủ các phiên bản logo và quy định dùng theo nền
- [ ] Vùng an toàn và kích thước tối thiểu có số đo cho in và màn hình
- [ ] Ít nhất 6 ví dụ sai cách dùng logo
- [ ] Màu chính/bổ trợ có HEX + RGB (+ CMYK, Pantone nếu có), tỉ lệ dùng, kết hợp chữ/nền cho phép, tương phản đã đo
- [ ] Font chính, font thay thế (PowerPoint/email/web/văn bản hành chính), giấy phép, quy cách cỡ – giãn dòng – giãn chữ
- [ ] Quy tắc chữ tiếng Việt: đủ dấu, font đủ chữ ở mọi độ đậm, giãn dòng theo chữ có dấu, không cắt dấu, cách viết số – ngày – tên riêng; quy tắc song ngữ nếu có
- [ ] Họa tiết: nguồn gốc, vị trí, tỉ lệ, điều cấm
- [ ] Hình ảnh: tinh thần, bố cục, màu, ví dụ nên/không nên
- [ ] Bố cục: lưới, vị trí logo, template cho ấn phẩm quy chuẩn
- [ ] Ứng dụng mẫu cho các điểm chạm chính
- [ ] Quy tắc linh hoạt (tài trợ, lễ hội, chiến dịch, logo rút gọn)
- [ ] Quy trình duyệt, in ấn, đầu mối liên hệ, phiên bản tài liệu
- [ ] Mọi chỗ thiếu dữ liệu đã đánh dấu `[CẦN BỔ SUNG]`; mọi số liệu suy ra hoặc ước lượng có ghi chú
- [ ] Thuật ngữ nhất quán (một từ cho một khái niệm); số mục trong tài liệu và các chỗ dẫn chéo khớp nhau
- [ ] Quick guide 1 trang khớp từng con số với bản đầy đủ

## Tài liệu kèm theo

| Việc | Đọc |
|---|---|
| Khung 12 phần, nội dung từng phần và lý do | `references/khung-guideline.md` |
| Quy tắc ứng dụng theo điểm chạm và tình huống linh hoạt | `references/ung-dung-diem-cham.md` |
| Mẫu câu, bảng điền sẵn cho từng phần + quick guide 1 trang | `assets/guideline-template.md` |
| Mẫu design tokens (màu, chữ, khoảng cách) | `assets/tokens-template.json` |
| Script đo tương phản và lập bảng cặp chữ/nền (tùy chọn, Python 3, không cần thư viện ngoài) | `scripts/contrast.py` |

---
Thuộc bộ TUPN. Việc trải nhiều mảng (ví dụ logo + guideline + kiểm ấn phẩm, hoặc làm thương hiệu trọn gói) thì dùng skill điều phối `tupn` (gõ `/tupn`).

Bộ skill TUPN — tác giả Phạm Ngọc Tú (SĐT/Zalo 0915451313 · led14900@gmail.com).
