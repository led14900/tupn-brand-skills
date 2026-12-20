# Màu từ chất liệu Việt và kiểm tương phản

Phỏng theo vnlogos (`vn-logo/references/mau.md`, MIT), bổ sung quy tắc chọn và quản trị màu của bộ skill TUPN.

Màu đúng là màu kể được nó lấy từ đâu. "Đỏ son của cửa đình", "nâu cà phê rang bơ", "chàm vải Tày" đứng vững; "xanh tím công nghệ" là hàng đại trà.

## Bốn vai màu (mỗi vai có bản sáng và bản tối)

| Vai | Dùng cho | Ghi chú |
|---|---|---|
| `paper` | nền chính | giấy, gỗ, vải nền; không nhất thiết trắng |
| `ink` | nét, chữ, khối chính | thường nâu đen hoặc chàm đậm, ít khi đen tuyền |
| `brand` | màu nhận diện | màu người ta nhớ; một màu |
| `accent` | nhấn | tùy chọn, dùng ít |

Bản tối không phải đảo màu: `ink` thành màu sáng giấy, `brand` sáng lên một bậc, `paper` là nâu đen ấm hoặc chàm đêm thay vì #000.

## Ba hướng chọn màu thương hiệu
1. Theo màu phổ biến của ngành — dễ nhưng khó khác biệt.
2. Theo nguyên liệu/chất liệu sản phẩm.
3. Theo tính cách thương hiệu và khách hàng — mở nhất. Kết hợp 3 với 1 hoặc 2 là tốt nhất.

Kiểm thêm: đặt cạnh đối thủ trực tiếp; nếu trùng, chỉnh thông số hoặc thêm màu thứ cấp. Kiểm ý nghĩa văn hóa (đỏ: may mắn ở VN nhưng tang tóc ở một số nơi).

## Bảng chất liệu Việt (điểm xuất phát — đối chiếu ảnh thật trước khi chốt mã)

| Chất liệu | Sắc | Hợp với |
|---|---|---|
| Đỏ son (cửa đình, sơn mài, tranh Đông Hồ) | đỏ cam trầm | đình làng, sơn mài, quà Tết |
| Then (sơn mài đen) | đen nâu bóng | nền sang |
| Điệp (vỏ sò nghiền trên giấy dó) | trắng ngà có ánh | nền giấy, tranh dân gian |
| Vàng hoa hoè | vàng đất ấm | tranh dân gian, trà |
| Chàm (vải nhuộm Tày, H'Mông, Dao) | xanh tím than | thủ công, vải, Tây Bắc |
| Men lam (gốm Chu Đậu, Bát Tràng) | xanh cobalt trên men ngà | gốm, quán ăn miền Bắc |
| Ngói lưu ly (cung đình Huế) | vàng hoàng lưu ly, xanh lục | Huế (vàng gắn với vua — cân nhắc) |
| Gạch Chăm | đỏ cam gạch nung | miền Trung |
| Than tre | đen ấm | nét mực |
| Lá dừa nước, lục bình | xanh lục ngả vàng | miền Tây |
| Đất đỏ bazan | đỏ nâu | Tây Nguyên, cà phê |
| Cà phê rang bơ | nâu đỏ sậm | cà phê |
| Lúa chín, rơm | vàng rơm | nông sản, làng quê |
| Nhôm, gang cũ | xám than ấm | phin, nồi, quán bình dân |
| Bê tông, thép, kính (bổ sung) | xám lạnh, xanh thép | công nghiệp, hạ tầng, khu công nghiệp |

Không có trong bảng: lấy mẫu từ ảnh thật dưới ánh sáng thường (không ảnh đã chỉnh màu), lấy vùng giữa sáng và tối của vật, làm tròn thành màu dễ in.

## Sàn tương phản (WCAG, đo với `paper` ở cả hai chế độ)

| Màu trên paper | Sàn | Vì sao |
|---|---|---|
| ink | 4,5:1 | chữ, nét nhỏ |
| brand | 3:1 | hình đồ họa lớn |
| accent | 3:1 nếu vẽ trong master; nếu không, chỉ cảnh báo đừng dùng cho chữ | |

```
python3 scripts/contrast.py <paper> <ink> <brand> [accent]     # theo vai, thoát mã 1 nếu dưới sàn
python3 scripts/contrast.py --pairs <màu1> <màu2> <màu3> ...   # bảng mọi cặp chữ/nền cho guideline
```
Script nhận `#RGB`, `#RRGGBB`, `#RRGGBBAA`, `rgb(...)`, `rgba(...)`; màu có độ trong suốt được trộn lên nền trước khi đo. Dưới sàn thì sửa màu, không sửa sàn.

**Tính tay khi không chạy được code** (ghi kết quả là "ước lượng"):
1. Mỗi kênh R, G, B chia 255 được c. Nếu c ≤ 0,04045 thì c′ = c / 12,92; ngược lại c′ = ((c + 0,055) / 1,055)^2,4.
2. Độ sáng tương đối L = 0,2126·R′ + 0,7152·G′ + 0,0722·B′.
3. Tương phản = (L sáng + 0,05) / (L tối + 0,05).
Mốc để tự kiểm: đen trên trắng 21:1; xám #777777 trên trắng khoảng 4,5:1; #F4ECDF với #2B211B khoảng 13,4:1.

Sàn 4,5:1 áp cho chữ thường; chữ lớn (từ khoảng 18 pt, hoặc 14 pt đậm) và hình đồ họa được phép 3:1. Tương phản đo trên màn hình không thay được in thử: giấy kraft, giấy không tráng làm màu tối đi và đục hơn.

## Luật

- 1–2 màu chính, 1 màu nhấn; symbol + wordmark tối đa 4 màu, tốt nhất 3. (Số liệu tham khảo do TUPN tổng hợp: ~95% thương hiệu hàng đầu chỉ dùng 1–2 màu nhận diện.)
- Không gradient trang trí, bóng đổ, ánh kim, glow trong logo chính.
- Logo phải đứng được ở **một màu**: không hình nào chỉ phân biệt nhờ màu; hai mảng khác màu sát nhau cần khe thở hoặc khoét evenodd.
- Đỏ + vàng là màu quốc kỳ: đỏ trên vàng hay sao vàng trên đỏ dễ đọc thành biểu tượng quốc gia — dùng có chủ ý.
- Màu tín ngưỡng (vàng hoàng lưu ly, đỏ đền phủ) dùng cho thương mại thì cân nhắc và nói với khách.

## Mã màu để giao

Mỗi màu ghi: tên + chất liệu, HEX, RGB, và nếu có thì CMYK, Pantone gần nhất. Nói rõ CMYK/Pantone chuyển từ màn hình là **ước lượng**, phải in thử trên chất liệu thật. Tỉ lệ dùng trong ấn phẩm gợi ý: chủ đạo ~60%, cấp hai ~30%, nhấn ~10%.
