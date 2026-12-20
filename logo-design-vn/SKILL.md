---
name: logo-design-vn
description: Thiết kế logo gốc cho thương hiệu Việt Nam (quán, sản phẩm, homestay, làng nghề, sự kiện, công ty B2B, dự án, khu công nghiệp) từ câu chuyện thật của khách — phỏng vấn, brief, tránh sáo mòn ngành, ba hướng ý tưởng, vẽ SVG sạch, chữ tiếng Việt có dấu đúng font, bảng màu có kiểm tương phản, 15 bài thử, bộ file bàn giao (lockup ngang/dọc, bản tối, đơn sắc, favicon, app icon). Cũng chấm điểm, phê bình, làm mới, vẽ lại logo của chính khách từ ảnh. Dùng khi người dùng nói "làm logo", "thiết kế logo cho quán/công ty/dự án", "wordmark tiếng Việt", "logo này ổn không", "chấm logo", "đổi màu logo", "làm favicon/app icon", "vector hóa logo", "refresh logo", "design a logo", "logo critique". Không chép hay làm giống logo thương hiệu có thật. Không dùng cho việc viết tài liệu quy chuẩn (dùng brand-guideline-vn); cân nhắc có nên đổi logo hay rà soát đồng bộ nhiều ấn phẩm (dùng brand-identity-system-vn); góp ý poster, banner (dùng design-review-vn).
---

# Thiết kế logo Việt

Một logo tốt kể **một câu chuyện cụ thể bằng một hình đơn giản**, và vẫn sống khi chỉ còn 16 px, một màu, khắc gỗ hay in trên túi kraft. Logo Việt hay hỏng ở hai chỗ: hình là "dấu Việt" dán lên (nón lá, hoa sen, rồng, tre) mà không có câu chuyện, và chữ có dấu bị lệch font hoặc sai chính tả. Skill này chữa cả hai, rồi đóng gói thành bộ file có quy chuẩn.

Nguồn: quy trình thiết kế logo Việt của dự án mã nguồn mở vnlogos (skill `vn-logo`, MIT, © Nguyễn Văn Rin, github.com/RinNguyens/vnlogos) — viết lại, rút gọn, bỏ phụ thuộc vào script riêng để chạy được trên mọi agent; kết hợp quy tắc quản trị logo của bộ skill TUPN.

## Chọn chế độ

Câu đầu câu trả lời nói chế độ.

| Chế độ | Khi nào | Làm gì |
|---|---|---|
| **Thiết kế** (mặc định) | "làm logo cho…" | toàn quy trình, chọn hướng tốt nhất rồi dựng bộ |
| **Duyệt** | khách muốn chọn, logo quan trọng, "cho xem vài hướng" | dừng sau bước 3 với ba hướng, chờ chọn |
| **Phê bình** | "logo này ổn không" | không vẽ; chấm theo bảng điểm `references/kiem-thu.md`, nêu ba lỗi nặng nhất và cách sửa |
| **Làm mới** | logo cũ của chính khách | giữ cái đáng giữ (màu, câu chuyện, dáng quen), nói rõ bỏ gì và vì sao |
| **Đổi màu** | "đổi màu", "thêm bản tối" | sửa bảng màu, kiểm tương phản, xuất lại các bản |
| **Bộ file** | đã có symbol và wordmark sạch | lập quy chuẩn + xuất các phiên bản |
| **Vẽ lại** | khách chỉ còn ảnh PNG/JPG, ảnh chụp biển hiệu của logo **chính họ** | hỏi xác nhận logo thuộc về họ; dựng lại vector có chủ đích (không auto-trace), ghi chỗ phải đoán, rồi sang Bộ file |

## Quy trình

### 0. Lấy dữ kiện
Tên chính xác (đúng dấu, hoa thường), ngành, nơi, khách, **câu chuyện thật**, nơi logo sẽ sống, cỡ nhỏ nhất, tài sản sẵn có, ràng buộc. Hỏi tối đa năm câu một lượt theo `references/phong-van-brief.md`; không được trả lời thì tự giả định, ghi rõ, đi tiếp.

Đầu vào hay gặp và cách xử lý:
- **Chỉ có mô tả bằng lời** (không ảnh, không file): vẫn làm được chế độ Thiết kế; chế độ Phê bình thì chỉ nhận xét ý tưởng và nói rõ chưa nhìn thấy logo.
- **Ảnh logo nhỏ, mờ, chụp màn hình:** phê bình được ý tưởng, bóng dáng, màu; không kết luận về mối nối, khoảng chữ, cỡ 16 px — ghi vào "chưa thử".
- **Ảnh do mô hình tạo ảnh sinh ra:** coi là bảng cảm hứng; rút ý tưởng rồi vẽ lại vector, không giao ảnh đó làm logo.
- **Tên pháp nhân dài, tên song ngữ, tên viết tắt** (hay gặp ở B2B, dự án, khu công nghiệp): chốt tên thương mại ngắn dùng trong logo trước khi vẽ — xem mục "Tên dài, song ngữ" trong `references/phong-van-brief.md`.
- **Logo của người khác:** chỉ phê bình để học hỏi; không vẽ lại, không "làm giống".

### 1. Brief (ghi chú làm việc, không phải sản phẩm giao)
Theo khuôn trong `references/phong-van-brief.md`.

### 2. Ngành và sáo mòn
Nếu có công cụ tìm kiếm: xem logo cùng ngành, liệt kê sáo mòn cần tránh. Không tìm được thì nói vậy và dùng bảng sáo mòn có sẵn. Hình dùng công trình, vật, hoa văn địa phương → tìm ít nhất ba ảnh thật, ghi dấu nhận diện và bẫy đọc nhầm (`references/phong-cach.md`).

### 3. Ý tưởng → ba hướng → một
Viết 8–12 ý, mỗi ý một câu; gạch ý sáo mòn; gom thành **ba hướng khác nhau thật sự** (biểu tượng hình / chữ lồng hình hoặc không gian âm / wordmark thuần hoặc huy hiệu). Ba biến thể của một ý không phải ba hướng. Chọn một, nói lý do bằng một câu. Chọn lối tinh giản theo **cỡ nhỏ nhất** (không gian âm, ấn triện, nét cọ chết dưới 48 px → cần bản đơn giản cho favicon).

Chế độ Duyệt: dừng ở đây, đưa ba hướng (SVG nháp đen trắng nếu vẽ được, mỗi hướng một câu chuyện và một mockup nhỏ như favicon/biển hiệu), chờ chọn.

### 4. Vẽ hai bản gốc

**Symbol (`symbol.svg`)**
- Lưới vuông (ví dụ `viewBox="0 0 64 64"`), hình học đơn giản; **một** bán kính bo, **một** độ dày, khoảng hở lặp lại.
- Chỉ hình phẳng có fill: `path`, `rect`, `circle`, `ellipse`, `polygon`. Không `<text>`, `<image>`, `filter`, gradient, bóng đổ, glow, `stroke` (đổi nét thành mảng trước khi giao).
- Khoét lỗ bằng `fill-rule="evenodd"`, không tô màu nền đè lên (đặt trên nền khác sẽ lộ mảng).
- Hai mảng khác màu sát nhau phải có khe 1,5–3 đơn vị (trên lưới 64) để bản đơn sắc không dính cục.
- Tọa độ tối đa 2 chữ số thập phân; path dài hàng trăm lệnh là dấu hiệu trace/AI sinh → vẽ lại.

**Wordmark (`wordmark.svg`)**
- Chọn font đủ dấu tiếng Việt **trước khi thích nó** (`references/chu-viet.md`); đổi chữ thành path (outline) trong file giao, vì máy người nhận không có font thì chữ đổi kiểu, dấu lệch.
- Chỉnh khoảng chữ bằng mắt; cặp hay hở: Ph, Ta, Vă, Tr; cặp hay dính: rn→m, cl→d.
- Tên in hoa có dấu chồng (Ấ, Ễ, Ộ…) cao hơn chữ thường: chừa khoảng phía trên trong lockup và vùng an toàn.
- Ghi lại font, phiên bản, giấy phép, cỡ, tracking, kerning đã dùng.

Có môi trường chạy code và có file font:
```
python3 scripts/vn_glyphs.py Font.ttf --text "Phin Sớm"          # font có đủ chữ của tên không
python3 scripts/text_to_path.py --font Font.ttf --text "Phin Sớm" --out wordmark.svg
python3 scripts/svg_lint.py symbol.svg wordmark.svg              # soát luật SVG
```
Không chạy được code hoặc không có file font: vẫn tự soát SVG theo các luật trên; wordmark giao ở dạng **bản nháp còn `<text>`** kèm tên font và thông số, ghi rõ "chưa outline — cần mở bằng Figma, Illustrator hoặc Inkscape để chuyển chữ thành path trước khi dùng", và ghi "chưa chạy script". Đừng giả vờ đã outline bằng cách tự bịa tọa độ path cho chữ: dấu sẽ sai.

### 5. Màu
Bốn vai: `paper` (nền), `ink` (nét chính, chữ), `brand` (màu nhận diện), `accent` (nhấn, tùy chọn) — mỗi vai có bản sáng và bản tối. Mỗi màu phải kể được **chất liệu** nó lấy từ đâu (`references/mau-chat-lieu.md`). Kiểm tương phản với `paper`: ink ≥ 4,5:1; brand ≥ 3:1; accent ≥ 3:1 nếu vẽ vào master.
```
python3 scripts/contrast.py "#F4ECDF" "#2B211B" "#8A4521" "#C98A2E"   # paper ink brand accent
# thêm --accent-in-master nếu accent có vẽ trong file logo; chạy lại với bộ màu bản tối
python3 scripts/contrast.py --pairs "#FFFFFF" "#F4ECDF" "#2B211B" "#8A4521"   # bảng mọi cặp chữ/nền
```
Không chạy được code: tính tay theo công thức trong `references/mau-chat-lieu.md` và ghi là "ước lượng, chưa đo bằng công cụ". Dưới sàn thì sửa màu (đậm hơn ở bản sáng, sáng hơn ở bản tối), không hạ sàn. Logo phải đứng được ở **một màu**.

### 6. Dựng bộ phiên bản
Symbol, wordmark, lockup ngang, lockup dọc — mỗi cái ba bản: màu, tối, đơn sắc (`currentColor`). Thêm favicon (bản đơn giản), app icon bo góc, maskable (hình trong vùng an toàn 80%). Chi tiết và quy chuẩn dùng logo trong `references/ban-giao.md`. Có công cụ chạy code thì sinh các bản bằng script/manifest thay vì sửa tay từng file; không có thì xuất SVG trực tiếp và ghi rõ.

### 7. Thử và sửa (ít nhất hai vòng)
Làm 15 bài thử trong `references/kiem-thu.md` (16 px, một màu, âm bản, lật gương, nheo mắt, chữ cái ngoài ý muốn, mối nối, cạnh đối thủ, lặp lại, nhiều nền, tiếp cận, mắt người địa phương, giống logo có sẵn, in/khắc…). Bài thử bằng mắt cần ảnh render: có công cụ thì xuất PNG ở 16/32/64/512 px rồi nhìn; không có thì ghi bài đó vào "chưa thử". Mỗi vòng ghi ba lỗi nặng nhất (xếp mức Nặng / Vừa / Nhẹ), sửa bản gốc, xuất lại.

### 8. Giao
Bộ file, quy chuẩn dùng, và **giới hạn** (nhãn hiệu chưa tra, giấy phép font, màu in, văn hóa, bài thử chưa làm).

## Luật cứng

- Không chép, trace, lật, hay "làm giống" logo của thương hiệu có thật, không ngụ ý liên kết với họ. Cần logo thật (ngân hàng, thương hiệu Việt) để đặt cạnh → lấy từ nguồn chính thức (`references/lay-logo-that.md`).
- Không giao logo sinh từ mô hình tạo ảnh; ảnh AI chỉ làm bảng cảm hứng. Bản gốc là vector vẽ có chủ đích.
- Không chữ Hán, Nôm, Chăm, Khmer khi chưa có người đọc kiểm tra. Không quốc huy, biểu trưng cơ quan nhà nước, biểu trưng UNESCO. Cờ đỏ sao vàng không làm chất độn.
- Không dùng nón lá, hoa sen, rồng, tre, trống đồng làm "dấu Việt" khi chúng không thuộc câu chuyện của khách. Rồng, phượng phải theo một triều cụ thể; họa tiết dân tộc phải đúng dân tộc.
- Không nói đã kiểm nhãn hiệu, giấy phép font hay một bài thử chưa làm.
- Không đăng ký tên miền, nhãn hiệu, tạo tài khoản thay khách.

## Báo cáo khi xong

Không dán cả khối mã SVG vào câu trả lời nếu đã giao file. Theo thứ tự:
1. **Chế độ và ý tưởng:** một câu logo kể chuyện gì.
2. **File:** danh sách file/phiên bản.
3. **Màu:** tên bảng, chất liệu từng màu, tương phản thấp nhất, ghi chú bản tối.
4. **Chữ:** font, giấy phép, thông số đã dùng.
5. **Đã thử:** bài nào, cỡ nào, kết quả script; bài nào chưa làm.
6. **Giới hạn** và **bước tiếp theo** (tra nhãn hiệu tại ipvietnam.gov.vn, in thử trên chất liệu thật…).

## Tài liệu kèm theo

| Việc | Đọc |
|---|---|
| Câu hỏi phỏng vấn, khuôn brief, sáo mòn theo ngành, từ câu chuyện tới hình | `references/phong-van-brief.md` |
| Ba dạng logo, sáu lối tinh giản, bẫy Trung/Nhật, hình dễ đọc nhầm | `references/phong-cach.md` |
| Font tiếng Việt, dấu, chuyển chữ thành path, chính tả tên riêng | `references/chu-viet.md` |
| Bảng màu chất liệu Việt, sàn tương phản, bản tối | `references/mau-chat-lieu.md` |
| 15 bài thử, bảng điểm phê bình, cách ghi kết quả | `references/kiem-thu.md` |
| Bộ file, quy chuẩn dùng logo, giới hạn bàn giao | `references/ban-giao.md` |
| Lấy logo thương hiệu Việt có thật và quy tắc sử dụng | `references/lay-logo-that.md` |
| Script (tùy chọn, Python 3): `contrast.py` đo tương phản, `svg_lint.py` soát SVG, `vn_glyphs.py` kiểm font đủ chữ Việt, `text_to_path.py` đổi chữ thành path (hai script sau cần `pip install fonttools`) | `scripts/` |

---
Thuộc bộ TUPN. Việc trải nhiều mảng (ví dụ logo + guideline + kiểm ấn phẩm, hoặc làm thương hiệu trọn gói) thì dùng skill điều phối `tupn` (gõ `/tupn`).

Bộ skill TUPN — tác giả Phạm Ngọc Tú (SĐT/Zalo 0915451313 · led14900@gmail.com).
