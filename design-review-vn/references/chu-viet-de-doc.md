# Chữ tiếng Việt dễ đọc: dấu, giãn dòng, chính tả, số liệu

`9-bi-kip.md` nói về font, khoảng cách chữ và dòng ở mức chung. File này bổ sung các điểm kiểm riêng cho **chữ Việt có dấu** theo thực hành dàn chữ phổ biến. Dùng khi soát nhóm 2 (khoảng trống), 4–5 (font) và 9 (ứng dụng).

Vì sao cần: tiếng Việt có dấu phụ (ă â ê ô ơ ư đ) và dấu thanh, nhiều chữ mang **hai tầng dấu** (ấ, ễ, ộ). Chữ cao hơn và thấp hơn chữ Latin không dấu, nên thiết kế làm theo mẫu tiếng Anh hay bị chật, cắt dấu, hoặc lệch font.

## 1. Dấu bị cắt, bị chạm

Dấu hiệu:
- Dấu của dòng dưới chạm chân chữ dòng trên (g, y, p, q hoặc dấu nặng) — nhất là tiêu đề nhiều dòng in hoa.
- Dấu bị cắt ở mép trên khung chữ, mép ảnh, mép nút bấm, hoặc bị mặt nạ/bo góc xén mất.
- Dấu nặng (ạ, ệ, ọ…) bị cắt ở mép dưới hoặc dính vào đường gạch chân.
- Chữ in hoa có dấu chồng (Ấ, Ễ, Ổ, Ẵ) cao vượt các chữ khác, đụng yếu tố phía trên.

Cách sửa (gợi ý, điều chỉnh theo font):
- Giãn dòng cho chữ Việt rộng hơn mặc định của tiếng Anh: chữ nội dung khoảng 130–150% cỡ chữ khi in và 150–160% trên màn hình; tiêu đề in hoa nhiều dòng khoảng 120–130% trở lên. Mốc tối thiểu là **không dòng nào chạm dấu dòng nào**.
- Thêm đệm trên và dưới cho khung chứa chữ (nút, nhãn, băng tiêu đề); căn giữa theo thân chữ, không theo hộp bao có dấu.
- Không ép chiều cao dòng cố định nhỏ hơn chiều cao thật của chữ có dấu.

## 2. Chữ lệch font ở ký tự có dấu

Dấu hiệu: trong cùng một từ, vài chữ có dấu trông khác kiểu (đậm nhạt khác, rộng hẹp khác, dấu to bất thường, có chân trong khi chữ khác không chân), hoặc hiện ô vuông, dấu hỏi.

Nguyên nhân: font không có đủ chữ Việt nên phần mềm lấy chữ thiếu từ font khác; hoặc văn bản gõ bằng bảng mã cũ (TCVN3, VNI) mở bằng font Unicode.

Xử lý: đây là lỗi **Nặng** ở ấn phẩm quy chuẩn (trông cẩu thả, mất tin cậy). Yêu cầu đổi sang font đủ chữ Việt hoặc chuyển văn bản về Unicode. Font trang trí, font viết tay tải miễn phí là nơi hay thiếu nhất.

## 3. Dấu khó phân biệt ở cỡ nhỏ

- Hỏi và ngã, sắc và huyền, ô và ơ, u và ư phải phân biệt được ở cỡ nhỏ nhất dùng thật. Font quá mảnh, quá nén hoặc quá cách điệu làm dấu thành chấm mờ.
- Chữ đặt trên nền ảnh rối: dấu là thứ mất trước. Cần lớp phủ hoặc vùng nền yên.
- Chữ chạy trên đường cong, chữ xoay, chữ bóp méo: dấu biến dạng nặng hơn thân chữ.
- Hiệu ứng viền, bóng đổ, 3D bít dấu ở cỡ nhỏ.

## 4. In hoa, giãn chữ, căn đều

- Đoạn dài viết toàn IN HOA có dấu khó đọc và tốn chiều cao; in hoa chỉ hợp tiêu đề ngắn.
- Giãn chữ (tracking) rộng cho tiêu đề in hoa thì được; kéo quá rộng làm dấu như rời khỏi chữ.
- Bóp chữ quá chặt làm dấu của hai chữ kề nhau đè lên nhau (ví dụ "ễn", "ời").
- Căn đều hai bên trong cột hẹp tạo các "sông trắng"; tiếng Việt toàn từ ngắn nên căn trái thường đều mắt hơn.
- Tiếng Việt **không ngắt từ bằng gạch nối** cuối dòng: mỗi âm tiết là một đơn vị. Thấy "nghi-ệp" là lỗi.

## 5. Ngắt dòng theo nghĩa

- Không tách cụm từ ghép, tên riêng, con số với đơn vị qua hai dòng: "Khu công / nghiệp", "Hà / Nội", "500 / ha", "20 / tháng 3" đều gây vấp.
- Tiêu đề nhiều dòng: ngắt ở ranh giới cụm ý, dòng trên không quá ngắn so với dòng dưới; tránh để một từ đứng một mình ở dòng cuối.
- Ngắt dòng sai có thể đổi nghĩa hoặc tạo cụm phản cảm: đọc to từng dòng riêng để kiểm.

## 6. Cỡ chữ và tương phản tối thiểu (gợi ý)

| Bối cảnh | Gợi ý |
|---|---|
| Nội dung in đọc cầm tay (tờ rơi, brochure) | khoảng 9–11 pt; chú thích không dưới khoảng 7 pt |
| Bài đăng, banner xem trên điện thoại | chữ nhỏ nhất vẫn đọc được khi ảnh thu về bề ngang màn hình điện thoại; thu nhỏ ảnh để kiểm |
| Website, ứng dụng | nội dung khoảng 16 px trở lên |
| Slide trình chiếu | nội dung khoảng 18–24 pt trở lên, kiểm từ hàng ghế cuối |
| Standee, băng rôn, biển | chữ chính đọc được từ khoảng cách xem thật; ít chữ, tương phản cao |

Tương phản chữ/nền: chữ thường khoảng 4,5:1 trở lên, chữ lớn 3:1 (chuẩn WCAG, đo được bằng công cụ khi có mã màu). Chữ mảnh cần tương phản cao hơn chữ đậm. Các con số trên là mốc tham khảo; font khác nhau cho độ lớn nhìn thấy khác nhau ở cùng cỡ.

## 7. Chính tả, dấu câu, số liệu — soát trước khi duyệt

Lỗi ở nhóm này luôn xếp **Nặng**:
- Chính tả và dấu thanh, nhất là tên riêng, tên thương hiệu, địa danh (so từng chữ với brief).
- Đặt dấu thanh nhất quán trong cả ấn phẩm ("hoà" hoặc "hòa", chọn một kiểu).
- Viết hoa tên riêng, tên cơ quan, chức danh theo một quy tắc.
- Số tiền: dấu chấm phân cách hàng nghìn (1.500.000 đ), đơn vị viết thống nhất (đ, VNĐ hoặc VND — chọn một).
- Ngày giờ: cùng một định dạng (20/3/2026 hoặc 20.3.2026); thứ và ngày khớp nhau; múi giờ nếu có khách quốc tế.
- Số điện thoại, email, website, mã QR: đúng, đang hoạt động, QR đủ lớn và đủ tương phản để quét (agent không quét được thì ghi "chưa kiểm").
- Số liệu trùng khớp giữa các chỗ lặp lại trong ấn phẩm và với bài gốc.
- Dòng bắt buộc theo ngành (ví dụ cảnh báo với thực phẩm chức năng, điều kiện khuyến mãi, ghi chú "hình ảnh minh họa") có mặt và đọc được. Agent chỉ nhắc kiểm, không khẳng định ấn phẩm đã đủ điều kiện pháp lý.

Agent chỉ soát được chữ **đọc rõ** trong ảnh. Chữ không đọc nổi thì ghi "không đọc được", không đoán.

## 8. Song ngữ

- Ngôn ngữ chính và phụ phân biệt bằng một quy tắc nhất quán (cỡ, độ đậm, màu hoặc nghiêng).
- Giãn dòng đặt theo tiếng Việt (ngôn ngữ cần chỗ hơn), rồi áp cho cả hai.
- Bản tiếng Anh của tên riêng Việt: giữ dấu hay bỏ dấu là quyết định của thương hiệu — kiểm tính nhất quán, đừng tự ý sửa.
- Chi tiết bố cục song ngữ: mục 8 trong `tinh-huong-dau-vao.md`.

## Checklist 60 giây

- [ ] Không dấu nào bị cắt hoặc chạm dòng khác
- [ ] Không chữ nào lệch font, không ô vuông
- [ ] Hỏi/ngã, ô/ơ, u/ư phân biệt được ở cỡ dùng thật
- [ ] Không ngắt dòng giữa cụm từ, tên riêng, số và đơn vị
- [ ] Chữ nhỏ nhất đọc được trên thiết bị hoặc khoảng cách xem thật
- [ ] Chính tả, tên riêng, số tiền, ngày giờ, liên hệ đã so với brief
