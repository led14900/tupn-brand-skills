# Bài thử, bảng điểm và cách ghi kết quả

Phỏng theo vnlogos (`vn-logo/references/kiem-thu.md`, MIT).

Script kiểm được phần máy kiểm (cấu trúc SVG, tương phản, độ phủ chữ Việt). Ý tưởng, độ đọc ở cỡ nhỏ, độ giống logo khác phải thử bằng mắt. Làm ít nhất **hai vòng**: mỗi vòng ghi ba lỗi nặng nhất, sửa bản gốc, xuất lại, thử lại. Quá vòng ba chưa ổn thì báo người dùng.

Agent không render được ảnh thì nói rõ bài nào chưa làm được bằng mắt, không tự nhận "đã kiểm 16 px".

**Script kiểm được gì:** `svg_lint.py` đọc cả thuộc tính trực tiếp, `style="..."` và giá trị thừa kế từ nhóm cha; báo lỗi với chữ chưa outline, ảnh nhúng, gradient, filter, mask, clipPath, stroke, transform; cảnh báo với độ trong suốt, số lẻ dài, path quá dài, quá 4 màu, hình không khai fill, bản `mono` còn màu cứng, symbol không vuông (`--strict` để coi cảnh báo là lỗi). Path nhiều đường con phải khai `fill-rule`: `evenodd` cho hình khoét lỗ, `nonzero` cho chữ outline từ font. `contrast.py` đo tương phản; `vn_glyphs.py` kiểm font có đủ chữ.

**Xếp mức lỗi** (dùng chung cả bộ skill): **Nặng** — logo không dùng được hoặc gây rủi ro (không đọc được ở cỡ dùng thật, sai chính tả/dấu, giống logo có sẵn, hình bị đọc thành thứ phản cảm, dưới sàn tương phản); **Vừa** — dùng được nhưng yếu rõ (mối nối, khoảng chữ, bản tối, lockup chưa cân); **Nhẹ** — tinh chỉnh.

## 15 bài thử

1. **16 px.** Xem symbol ở 16, 24, 32, 64 px: dấu chính còn nhận ra, khoảng âm không bít, không mảng nào nhỏ hơn 1 px ở 16 px.
2. **Một màu.** Đen trên trắng và trắng trên đen; không hình nào chỉ phân biệt nhờ màu.
3. **Âm bản.** Bản tối trên nền tối: mảng sáng trên nền tối trông béo ra — có khi phải làm mảnh hơn.
4. **Lật gương.** Lật ngang symbol: nếu trông "đúng" hơn bản gốc, hoặc bất đối xứng trông như lỗi → sửa.
5. **Nheo mắt.** Làm mờ 4–6 px: bóng dáng còn đọc không; có thành khuôn mặt, bia tập bắn, cây nấm, cái que không.
6. **Chữ cái ngoài ý muốn.** Symbol có vô tình thành chữ cái, chữ Hán (大, 井, 王), dấu cộng, chữ thập, chữ vạn? Wordmark có cặp dính (rn→m, cl→d, vv→w)? Chữ i có mất chấm, dấu cách điệu có bị đọc thành thiếu dấu?
7. **Mối nối.** Phóng 400–800%: không nút thắt, bậc gãy, cong gãy, lỗ chữ bị bóp.
8. **Cạnh đối thủ.** Đặt cùng cỡ quang học với 3–4 logo cùng ngành (logo thật chỉ dùng để so, không đưa vào bản giao): lẫn không, nổi không.
9. **Lặp lại.** Xếp hàng, lưới, họa tiết, avatar tròn: còn đẹp và đọc được.
10. **Nền.** Trên nền brand, nền trắng, trên ảnh chụp, giao diện tối, nền màu của đối tác (tình huống tài trợ).
11. **Tiếp cận.** Tương phản đạt sàn; favicon nhận ra được; logo cạnh chữ cùng tên thì để `title=""` cho trình đọc màn hình không đọc hai lần.
12. **Đổi màu.** Đổi một màu trong bảng → mọi phiên bản theo; đổi lại như cũ.
13. **Mắt người địa phương.** Hình dùng vật/công trình/hoa văn địa phương: người ở đó có thấy đúng của họ, hay thấy lai Trung, Nhật, Thái? Chưa ai xem thì ghi vào "Giới hạn".
14. **Giống logo có sẵn.** Tìm ảnh ngược (reverse image search) và tìm tên kèm ngành. Giống một logo có thật thì làm lại, không "chỉnh khác đi một chút".
15. **In và khắc.** Không mảng nào mảnh hơn ~1/40 chiều rộng logo (khắc gỗ, đóng dấu, thêu sẽ mất); bản một màu in được bằng một bản lụa.

**Thử mắt lạ (tùy chọn, logo quan trọng):** trộn symbol với 5–7 hình khác cùng cỡ, bỏ tên, đưa một người/agent chưa biết gì đoán "đây là gì, ngành nào". Kết quả là thông tin; người dùng quyết.

## Bảng điểm (chế độ Phê bình hoặc sau vòng cuối)

Chấm 1–5, mỗi dòng một câu lý do:

| Tiêu chí | Câu hỏi |
|---|---|
| Ý tưởng | Kể được câu chuyện thật bằng một hình? |
| Bóng dáng | Đọc được khi chỉ còn bóng đen? |
| Cỡ nhỏ | Sống ở 16 px? |
| Khác biệt | Không lẫn đối thủ, không giống logo có sẵn? |
| Tay nghề | Mối nối, khoảng âm, cân thị giác? |
| Chữ | Font đủ dấu, đúng chính tả, khoảng chữ đều? |
| Hệ thống | Lockup, favicon, app icon, đơn sắc cùng một giọng? |
| Màu | Có gốc chất liệu, đủ tương phản, đứng được một màu? |
| Hợp | Hợp ngành, khách, nơi chốn, tính cách thương hiệu? |
| Bền | Mười năm sau còn dùng được, không theo mốt? |

Điểm 5 ở mọi dòng là đáng ngờ.

**Mẫu phê bình:**
```
**Chế độ:** Phê bình
**Tổng quan:** <một câu>
<bảng điểm>
**Ba lỗi nặng nhất:**
1. [Nặng/Vừa/Nhẹ] <lỗi> → <sửa cụ thể>
2. …
3. …
**Giữ lại:** <điểm tốt>
**Chưa đánh giá được:** <ví dụ: ảnh mờ nên chưa xét mối nối; chưa tra trùng logo>
```

## Ghi kết quả

```
Đã thử:   <bài, cỡ, nền>
Script:   svg_lint <số lỗi>/<cảnh báo>; contrast thấp nhất <x:1>; vn_glyphs <đủ/thiếu>
Ảnh đã nhìn: <đường dẫn render/preview>
Chưa thử: <bài nào và vì sao>
```
