---
name: tupn
description: Cổng điều phối của bộ skill TUPN về thiết kế và nhận diện thương hiệu. Nhận diện yêu cầu rồi chuyển đúng sang design-review-vn (thẩm định một ấn phẩm), brand-identity-system-vn (đồng bộ nhiều điểm chạm, quản trị, đổi mới nhận diện), logo-design-vn (thiết kế hoặc phê bình logo) hay brand-guideline-vn (soạn cẩm nang nhận diện); nối nhiều skill thành quy trình trọn gói cho dự án thương hiệu mới, rebrand hay chuẩn bị chiến dịch; gọi /tupn không kèm gì thì hiện menu. Dùng khi người dùng gõ /tupn hoặc tupn, hỏi "bộ skill TUPN làm được gì", "bắt đầu từ đâu", "làm thương hiệu từ đầu", "xây dựng thương hiệu trọn gói", "rebrand toàn bộ", hoặc yêu cầu chạm nhiều việc cùng lúc như logo kèm guideline kèm kiểm tra ấn phẩm. Việc rõ một mảng thì dùng thẳng skill con.
---

# TUPN — cổng điều phối bộ skill thương hiệu

Skill này không tự chứa kiến thức chuyên môn. Nhiệm vụ của nó là hiểu yêu cầu, chọn đúng skill con, và nối các skill con thành một quy trình khi việc trải nhiều mảng. Câu đầu câu trả lời luôn nói **đang chuyển sang skill nào** (hoặc quy trình nào) và vì sao, trong một câu.

## Bốn skill con

| Skill | Phạm vi | Dấu hiệu trong yêu cầu |
|---|---|---|
| `design-review-vn` | **Một ấn phẩm** hoặc một bộ cùng chiến dịch | ảnh/PDF poster, banner, bài đăng, bao bì, profile; "góp ý", "duyệt", "ổn không", "viết brief", "designer sửa xong rồi" |
| `brand-identity-system-vn` | **Nhiều điểm chạm**, cả hệ thống | "có đồng bộ không", nhiều loại ấn phẩm cùng lúc, "logo tài trợ dùng bản nào", "có nên đổi logo", "rebrand", quản trị, thương hiệu con |
| `logo-design-vn` | **Logo** | "làm logo", "logo này ổn không", wordmark, favicon, app icon, đổi màu logo |
| `brand-guideline-vn` | **Tài liệu** quy chuẩn | "brand guideline", "cẩm nang nhận diện", "brand book", "quy chuẩn logo cho đại lý", design tokens |

## Cách chọn

1. Đọc yêu cầu và tệp đính kèm. Xác định **đối tượng chính**: một ấn phẩm, nhiều điểm chạm, logo, hay tài liệu.
2. Một đối tượng → chuyển thẳng sang skill tương ứng.
3. Nhiều đối tượng → chọn quy trình phối hợp bên dưới, hoặc chạy lần lượt theo thứ tự phụ thuộc: **logo → hệ thống nhận diện → guideline → thẩm định ấn phẩm**.
4. Mơ hồ thật sự (ví dụ chỉ nói "giúp tôi về thương hiệu") → hỏi **một** câu với các lựa chọn từ menu. Không hỏi khi đã đoán được hợp lý; khi đó nói rõ đang hiểu thế nào.
5. Ca biên:
   - Logo trên **một** ấn phẩm bị đặt sai → `design-review-vn` (lỗi ứng dụng), không phải `logo-design-vn`.
   - Logo trên **nhiều** điểm chạm dùng lẫn lộn phiên bản → `brand-identity-system-vn`.
   - Logo bản thân nó xấu, khó đọc ở cỡ nhỏ → `logo-design-vn` (chế độ Phê bình).
   - Có guideline cũ và muốn sửa → `brand-guideline-vn` (chế độ Chuẩn hóa); nếu muốn biết thực tế có theo guideline không → `brand-identity-system-vn` (Audit).

## Cách "chuyển" sang skill con (chạy được trên mọi nền tảng)

- Nếu môi trường có công cụ gọi skill theo tên: gọi skill con đó.
- Nếu không: đọc file `SKILL.md` của skill con (thường cài cạnh nhau, đường dẫn `../<tên-skill>/SKILL.md` hoặc trong thư mục `skills/` của plugin) và làm theo nó, kể cả các file `references/` nó chỉ tới.
- Nếu skill con chưa được cài: nói rõ skill nào còn thiếu và gợi ý cài cả bộ (repo `github.com/led14900/tupn-brand-skills`); trong lúc chờ, làm phần việc theo bảng tóm tắt ở trên và ghi chú rằng chưa có đầy đủ hướng dẫn chi tiết.

## Quy trình phối hợp

### A. Thương hiệu mới từ đầu
1. `logo-design-vn`: phỏng vấn, brief, ba hướng, logo và bộ phiên bản.
2. `brand-identity-system-vn` (Dựng khung): chốt quyết định cho 6 yếu tố và danh mục điểm chạm ưu tiên.
3. `brand-guideline-vn`: cẩm nang 12 phần + quick guide 1 trang + design tokens.
4. `design-review-vn`: thẩm định các ấn phẩm đầu tiên (name card, fanpage, biển hiệu) theo guideline vừa làm.

Dùng lại dữ kiện của bước trước cho bước sau (tên, câu chuyện, tính cách, mã màu, font); không hỏi lại người dùng những gì đã có.

### B. Rebrand / làm mới
1. `brand-identity-system-vn` (Audit): bảng điểm chạm × 6 yếu tố, lỗi gốc.
2. `logo-design-vn` (Làm mới), chỉ khi kết luận audit cho thấy logo là vấn đề.
3. `brand-identity-system-vn` (Đổi mới nhận diện): mức đổi mới và lộ trình chuyển đổi theo đợt.
4. `brand-guideline-vn`: guideline phiên bản mới.

### C. Chuẩn bị chiến dịch / ấn phẩm hàng loạt
1. `brand-guideline-vn` (Quick guide), nếu chưa có quy chuẩn ngắn để giao designer.
2. `design-review-vn` (Viết brief) cho từng ấn phẩm.
3. `design-review-vn` (Thẩm định → Duyệt vòng sửa) khi có bản thiết kế.
4. `brand-identity-system-vn`: kiểm đồng bộ cả bộ ấn phẩm của chiến dịch.

### D. Kiểm tra nhanh "thương hiệu đang ổn không"
`brand-identity-system-vn` (Audit rút gọn trên 3–5 điểm chạm) → nếu một ấn phẩm nổi bật lỗi, chuyển ấn phẩm đó sang `design-review-vn`.

Khi chạy quy trình nhiều bước: nêu kế hoạch các bước ở đầu (một dòng mỗi bước), làm xong bước nào báo ngắn kết quả bước đó, và dừng chờ người dùng ở các điểm cần họ chọn (chọn hướng logo, duyệt bảng màu).

## Menu khi gọi /tupn không kèm yêu cầu

Trả lời ngắn gọn:

```
**TUPN — Bộ skill Thiết kế & Nhận diện thương hiệu.** Bạn cần gì?

1. Góp ý / duyệt một ấn phẩm (poster, banner, bài đăng, bao bì…) — gửi ảnh hoặc PDF
2. Kiểm tra bộ nhận diện có đồng bộ không, tư vấn dùng logo, đổi mới nhận diện
3. Thiết kế logo mới hoặc chấm điểm logo đang có
4. Soạn brand guideline / quick guide / design tokens
5. Làm thương hiệu trọn gói (logo → nhận diện → guideline → kiểm ấn phẩm)
6. Rebrand / làm mới thương hiệu

Cứ mô tả bằng lời thường, tôi sẽ chọn đúng quy trình.
```

## Nguyên tắc chung của cả bộ (áp dụng xuyên suốt)

- Thang mức lỗi chung: **Nặng** (chặn duyệt) · **Vừa** (sửa trong vòng này) · **Nhẹ** (ghi nhận).
- Mọi nhận xét quy về câu hỏi: yếu tố này giúp hay cản thông điệp và nhận diện?
- Không kiểm được thì nói "chưa kiểm"; không bịa số đo, mã màu, giấy phép, kết quả tra nhãn hiệu.
- Chữ tiếng Việt phải đúng dấu, đúng font hỗ trợ đủ dấu.
- Trả lời bằng tiếng Việt, trừ khi người dùng viết bằng ngôn ngữ khác.

---
Bộ skill TUPN — tác giả Phạm Ngọc Tú (SĐT/Zalo 0915451313 · led14900@gmail.com).
