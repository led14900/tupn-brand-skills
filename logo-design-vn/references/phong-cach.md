# Dạng logo, lối tinh giản và bẫy văn hóa

Phần lối tinh giản và bẫy văn hóa phỏng theo vnlogos (`vn-logo/references/phong-cach.md`, `vn-icon/references/bai-hoc.md`, MIT). Phần dạng logo do TUPN tổng hợp.

## Ba dạng logo

| Dạng | Ví dụ kiểu | Mạnh | Yếu |
|---|---|---|---|
| Logo chữ (wordmark/lettermark) | tên đầy đủ cách điệu, hoặc viết tắt | đọc được tên ngay; hợp thương hiệu mới | cần font tốt và chữ Việt chuẩn |
| Logo biểu tượng | chỉ hình | gọn, đẹp ở cỡ nhỏ, vượt ngôn ngữ | cần thời gian dài để khách nhớ |
| Logo kết hợp | biểu tượng + chữ (tách hoặc lồng), có thể kèm tagline | linh hoạt nhất | phải có quy định khi nào tách |

Tagline không phải logo; bỏ ở cỡ nhỏ.

## Sáu lối tinh giản — chọn theo cỡ dùng nhỏ nhất

| Lối | Mạnh ở | Cỡ hợp | Rủi ro |
|---|---|---|---|
| Nét đơn (monoline) | sạch, đồng bộ bộ lớn | 16–32 px | nét mảnh mờ trên màn hình kém |
| Hình học hóa | cân đối, bền | mọi cỡ | cứng, mất chất thơ |
| Không gian âm | ấn tượng, thông minh | > 48 px | hình ẩn mất khi nhỏ |
| Mảng đặc phân lớp | nổi trên mọi nền | 24–64 px | bết khối nếu thiếu khe |
| Huy hiệu, ấn triện | trọn bố cục, chất lưu niệm | > 40 px | nhồi chữ, chi tiết |
| Nét cọ, khắc gỗ | giàu bản sắc | > 48 px | khó đồng bộ thành bộ UI |

**Nét đơn:** một độ dày cho cả hệ; bỏ mảng đặc, bóng, họa tiết nhỏ; đầu tròn/góc tròn → thân thiện; đầu vuông/góc nhọn → trang nghiêm. Một kiểu cho cả bộ.

**Hình học hóa:** đặt lưới dựng trước (góc 30/45/60°, vòng tròn tỉ lệ); mọi cung cùng bán kính; một bán kính bo. Giữ **một** chi tiết không hình học (đầu đao vểnh, nan cửa) để còn chất thơ. Lưới chỉ để trình bày trong guideline, không có trong file giao.

**Không gian âm:** một mảng đặc lớn bao ngoài (chữ cái đầu, đĩa tròn, giọt nước), khoét hình thứ hai vào trong bằng một path kép `evenodd`; các lỗ không chồng nhau. **Ý nghĩa hai lớp phải có thật.** Luôn kèm bản đơn giản cho cỡ dưới 48 px.

**Mảng đặc phân lớp:** không viền; tiền cảnh 100%, hậu cảnh ~40%; khe thở 1,5–3 px giữa các lớp, là khe thật (tách hoặc khoét), không vẽ viền màu nền đè lên.

**Huy hiệu, ấn triện:** khung khép kín (tròn, khiên, lục giác, tem răng cưa, vuông viền dày) giữ cân bằng cho hình bất đối xứng. Không chữ Hán/Nôm chưa kiểm; thay bằng hồi văn, vạch đứt, hình. Tên tiếng Việt có dấu chạy trên cung tròn dễ thành vết bẩn — dùng cỡ lớn hơn hoặc đặt tên nằm ngang dưới khung.

**Nét cọ, khắc gỗ:** 1–3 nét chính; khắc gỗ kiểu Đông Hồ: bản màu khoáng (đỏ son, vàng hoè, chàm, nâu) in trước, bản nét đen in sau, vết dao ngắn so le. Chép *ngữ pháp* của dòng tranh, không chép một bức cụ thể.

## Bẫy Trung Hoa / Nhật Bản

- Chấm tròn đỏ cạnh nét cọ = mặt trời kiểu Nhật. Vòng tròn một nét = ensō Thiền tông.
- Hai nét ngang trên hai cột = cổng torii. Mái Việt vểnh **hai đầu**, nóc gần phẳng, chỉ cong ở đầu đao.
- Nét cọ mái võng sâu ở giữa → trông như cái bát.
- Mái vút gắt, bầu hồ lô trên nóc, cửa vòm tròn giữa mặt tiền = chùa kiểu Trung Hoa chung chung.
- Đèn lồng đỏ tròn, thuyền mành buồm kiểu Trung Hoa không phải dấu Việt mặc định.
- Bản sắc Việt của lối nét cọ: thư pháp chữ Quốc ngữ, tranh Đông Hồ, Hàng Trống — đừng mượn thủy mặc Trung Hoa hay thiền họa Nhật.

## Hình dễ đọc nhầm ở cỡ nhỏ

| Vẽ | Bị đọc thành | Chữa |
|---|---|---|
| Hai chi tiết đối xứng trên đường cong | khuôn mặt, đôi mắt | lệch kích thước hoặc vị trí |
| Hình tròn lồng nhau | bia tập bắn | thêm chi tiết không đồng tâm |
| Vòm cầu đứng riêng | cây nấm | kéo dài mặt cầu, chân chạm nước |
| Con vật nét đơn | cái que | cho khối thân |
| Khung vuông chia ô có nét chéo | chữ Hán (大, 井) | tránh ô chia đều có chéo |
| Thanh song song đứng thẳng | song sắt, hàng rào | xếp chéo, hội tụ |
| Nan toả trong vòng tròn | mặt trời, bánh xe | nan toả ra ngoài vòng hoặc bỏ |
| Nón lá dựng đứng, quai cong dưới vành | mặt cười | nón nghiêng, quai rủ lệch |
| Tán cây đáy phẳng | bia mộ | cụm khối tròn chồng nhau |
| Vật thanh dài cạnh vật đựng | đôi đũa | đổi hướng, rút ngắn hoặc bỏ |
| Dải đồng tâm nhìn từ trên | bùng binh, sân vận động | giữ cảm giác độ cao |

## Đúng với vật thật

- Vẽ *một vật, một nơi, một thời điểm*: "chùa Một Cột" (đài vuông **một mái** trên một cột giữa hồ), không phải "một ngôi chùa".
- Số đếm được (tầng mái, gian, nhịp cầu, cột) phải đúng ảnh.
- Trí nhớ chung hay sai; ảnh có ngày chụp đáng tin hơn lời tả.
- Ở cỡ nhỏ, cận cảnh một đạo cụ đặc trưng thắng toàn cảnh nhiều vật li ti.
- Sáng tối trước màu: chủ thể phải tách nền ở bản đen trắng.
