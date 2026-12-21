# Chữ tiếng Việt trong logo và nhận diện

Phỏng theo vnlogos (`vn-logo/references/chu-viet.md`, MIT), bổ sung quy tắc font của bộ skill TUPN.

## Chọn font

- **Kiểm đủ chữ Việt trước khi thích font.** Đủ nghĩa là có đủ nguyên âm thường và hoa với mọi dấu thanh, cùng ă â đ ê ô ơ ư. Thiếu một glyph, trình duyệt/máy in lấy glyph đó từ font khác → dấu lệch kiểu.
  ```
  python3 scripts/vn_glyphs.py Font.ttf        # cần: pip install fonttools
  ```
  Thêm `--text "Tên Thương Hiệu"` để chỉ kiểm các chữ trong tên (script báo luôn nếu bản IN HOA của tên thiếu chữ). Script ghi "có thể ghép" khi font thiếu chữ dựng sẵn nhưng có dấu tổ hợp — khi đó phải render thử, đừng coi là đủ.
  Không chạy được script: gõ thử chuỗi "Ấ Ầ Ẩ Ẫ Ậ Ế Ồ Ổ Ỗ Ộ Ớ Ờ Ở Ỡ Ợ Ứ Ừ Ử Ữ Ự đ Đ ẵ ỹ" bằng font đó và nhìn: chữ nào đổi kiểu, dấu lệch độ dày hoặc hiện ô vuông là thiếu.
- Font hỗ trợ tiếng Việt tốt, giấy phép mở (danh sách khởi điểm theo vnlogos; **luôn kiểm lại bằng file font thật** vì mỗi phiên bản một khác): Be Vietnam Pro, Lexend, Inter, Montserrat, Nunito, Roboto, Open Sans, Noto Sans, Noto Serif, Playfair Display, Lora, Fraunces. Font Việt hóa thương mại (ví dụ dòng UTM) cần giấy phép.
- Đừng tin tên tuổi: nhiều font miễn phí rất phổ biến có bản phát hành **không đủ chữ Việt** (ví dụ Poppins và một số bản DM Sans thiếu ơ, ư và toàn bộ chữ mang dấu thanh từ dải Latin Extended Additional). Font "đủ dấu" trên trang tải vẫn có thể thiếu ở bản cài trong máy.
- Ghi **tên font, phiên bản, giấy phép, nơi tải** trong bàn giao. Font thương mại: khách phải có giấy phép dùng trong logo.
- Một logo tối đa hai họ font, thường là một.
- Chọn nhóm font theo tính cách: không chân = trẻ, năng động, hiện đại; có chân nhọn = tinh tế, sang; chân vuông = chắc chắn, tin cậy; viết tay = thân thiện, thủ công (chỉ làm điểm nhấn); trang trí = gây chú ý (chỉ cho logo/tiêu đề). Bo tròn = gần gũi, trẻ em, đồ ăn; sắc nhọn = bí ẩn, mạnh.

## Dấu

- Dấu không chạm chữ dòng trên/dưới. Chữ hoa dấu chồng (Ấ Ầ Ẩ Ẫ Ậ Ế Ề Ể Ễ Ệ Ố Ồ Ổ Ỗ Ộ Ắ Ằ Ẳ Ẵ) cao vượt đường đỉnh chữ hoa; dấu nặng (Ạ Ệ Ị Ọ Ụ Ỵ) thò xuống dưới đường chân chữ. Vì vậy: tính vùng an toàn và khung cắt (viewBox, avatar tròn, app icon) theo **hộp bao cả dấu**, không theo thân chữ; tên hai dòng cần giãn dòng rộng hơn tên không dấu.
- Căn giữa theo chiều dọc bằng mắt theo thân chữ: căn theo hộp bao có dấu thì chữ trông tụt xuống.
- Dấu hỏi và ngã phải phân biệt được ở cỡ nhỏ nhất của wordmark (nheo mắt ở 16–24 px chiều cao chữ).
- Râu của ơ, ư gắn vào thân chữ, không lơ lửng.
- Chữ tự vẽ: dấu cùng độ dày nét và góc với chữ.
- **Giữ chấm trên của chữ i thường, kể cả khi có dấu nặng (ị).** Biến dấu nặng thành chấm màu mà dùng chữ ı không chấm thì người đọc thấy thiếu dấu ("Dıch"). Các dấu ngồi trên đầu (í, ì, ỉ, ĩ) thay chỗ dấu chấm như trong font. Mọi chỗ cách điệu dấu: so từng chữ với tên gõ bằng font gốc.
- **Không bỏ dấu cho gọn** trừ khi khách chủ động chọn tên không dấu (ra nước ngoài); khi đó vẫn giữ bản có dấu cho thị trường trong nước và hỏi trước.

## Chuyển chữ thành path

File giao không chứa `<text>`: máy người xem không có font thì chữ đổi kiểu, dấu lệch.
- Chuẩn hóa văn bản về Unicode NFC trước (ví dụ "ớ" là một ký tự dựng sẵn, không phải o + dấu tổ hợp).
- Công cụ: trình vẽ vector (Illustrator/Figma/Inkscape "Create outlines"/"Object to path"); hoặc nếu chạy được code: `python3 scripts/text_to_path.py --font Font.ttf --text "Tên" --out wordmark.svg` (cần fontTools; có `--tracking`, `--kern`, `--wght` cho font biến thiên). Script từ chối ghi file nếu font thiếu chữ.
- Không có cả hai: giao bản nháp còn `<text>` và nói rõ "chưa outline" (xem SKILL.md bước 4). Không tự bịa tọa độ path cho chữ.
- Nhiều công cụ không áp kern của font khi outline: chỉnh tracking cả từ và kerning từng cặp bằng mắt ở cỡ lớn và nhỏ.
- Lưu "bản chữ sống": font, cỡ, tracking, kerning — để sửa sau ra đúng như cũ.

## Chính tả và cách viết

- Tên riêng viết hoa theo cách khách dùng: Phở Thìn, Bánh Mì Phượng, Hội An. Không "HÀ NỘi", không "Ha Noi" khi khách không yêu cầu.
- Kiểm từng chữ có dấu trên bản render cuối, so với tên khách viết.
- Thư pháp chữ Quốc ngữ là lựa chọn bản sắc Việt tốt hơn chữ Hán/Nôm chưa kiểm.

## Hai chỗ dễ đọc nhầm

- Ghép chữ với hình (chữ P thành cái phin, chữ H thành Tháp Rùa): che hình đi vẫn đọc được tên, che tên đi vẫn nhận ra hình.
- Chữ chạy trên cung tròn (con dấu): dấu bị xoay, dễ thành vết bẩn.

## Quy chuẩn chữ trong nhận diện (để ghi vào guideline)

- Typeface chính + quy định vai: in hoa/đậm cho tiêu đề, thường/nghiêng cho nội dung.
- Font thay thế cho PowerPoint, email, web khi font chính không có (chọn font tương đồng, phổ biến, đủ dấu Việt).
- Quy cách: cỡ chữ theo tỉ lệ tiêu đề–thân–ghi chú; leading, tracking cụ thể.
- Gửi in: kèm font hoặc chuyển outline; gửi tài liệu: xuất PDF.
