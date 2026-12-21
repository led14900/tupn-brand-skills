# KIẾN THỨC GỘP — Bộ skill Thiết kế & Nhận diện thương hiệu TUPN (v1.2.1)

Tác giả: Phạm Ngọc Tú — SĐT/Zalo: 0915451313 — Email: led14900@gmail.com

File tri thức một tệp cho Custom GPT / Gem / bot không hỗ trợ Agent Skills: gồm toàn bộ SKILL.md, references và mẫu của 5 skill (tupn là cổng điều phối). Phần thiết kế logo phỏng theo vnlogos (MIT, © Nguyễn Văn Rin) — xem README.

## Mục lục
- **tupn**: SKILL.md
- **design-review-vn**: SKILL.md, references/20-cau-hoi.md, references/9-bi-kip.md, references/brief-va-phan-cap.md, references/chu-viet-de-doc.md, references/tinh-huong-dau-vao.md, references/ung-dung-in-an-online.md, references/vi-du-tham-dinh.md
- **brand-identity-system-vn**: SKILL.md, references/audit-checklist.md, references/b2b-cong-nghiep-song-ngu.md, references/diem-cham.md, references/nen-tang.md, references/quan-tri-va-chuyen-doi.md, references/ung-dung-linh-hoat.md, references/yeu-to-bo-tro.md, references/yeu-to-dac-thu.md
- **logo-design-vn**: SKILL.md, references/ban-giao.md, references/chu-viet.md, references/kiem-thu.md, references/lay-logo-that.md, references/mau-chat-lieu.md, references/phong-cach.md, references/phong-van-brief.md
- **brand-guideline-vn**: SKILL.md, references/khung-guideline.md, references/ung-dung-diem-cham.md, assets/guideline-template.md


---

## [tupn] SKILL.md

### TUPN — cổng điều phối bộ skill thương hiệu

Skill này không tự chứa kiến thức chuyên môn. Nhiệm vụ của nó là hiểu yêu cầu, chọn đúng skill con, và nối các skill con thành một quy trình khi việc trải nhiều mảng. Câu đầu câu trả lời luôn nói **đang chuyển sang skill nào** (hoặc quy trình nào) và vì sao, trong một câu.

#### Bốn skill con

| Skill | Phạm vi | Dấu hiệu trong yêu cầu |
|---|---|---|
| `design-review-vn` | **Một ấn phẩm** hoặc một bộ cùng chiến dịch | ảnh/PDF poster, banner, bài đăng, bao bì, profile; "góp ý", "duyệt", "ổn không", "viết brief", "designer sửa xong rồi" |
| `brand-identity-system-vn` | **Nhiều điểm chạm**, cả hệ thống | "có đồng bộ không", nhiều loại ấn phẩm cùng lúc, "logo tài trợ dùng bản nào", "có nên đổi logo", "rebrand", quản trị, thương hiệu con |
| `logo-design-vn` | **Logo** | "làm logo", "logo này ổn không", wordmark, favicon, app icon, đổi màu logo |
| `brand-guideline-vn` | **Tài liệu** quy chuẩn | "brand guideline", "cẩm nang nhận diện", "brand book", "quy chuẩn logo cho đại lý", design tokens |

#### Cách chọn

1. Đọc yêu cầu và tệp đính kèm. Xác định **đối tượng chính**: một ấn phẩm, nhiều điểm chạm, logo, hay tài liệu.
2. Một đối tượng → chuyển thẳng sang skill tương ứng.
3. Nhiều đối tượng → chọn quy trình phối hợp bên dưới, hoặc chạy lần lượt theo thứ tự phụ thuộc: **logo → hệ thống nhận diện → guideline → thẩm định ấn phẩm**.
4. Mơ hồ thật sự (ví dụ chỉ nói "giúp tôi về thương hiệu") → hỏi **một** câu với các lựa chọn từ menu. Không hỏi khi đã đoán được hợp lý; khi đó nói rõ đang hiểu thế nào.
5. Ca biên:
   - Logo trên **một** ấn phẩm bị đặt sai → `design-review-vn` (lỗi ứng dụng), không phải `logo-design-vn`.
   - Logo trên **nhiều** điểm chạm dùng lẫn lộn phiên bản → `brand-identity-system-vn`.
   - Logo bản thân nó xấu, khó đọc ở cỡ nhỏ → `logo-design-vn` (chế độ Phê bình).
   - Có guideline cũ và muốn sửa → `brand-guideline-vn` (chế độ Chuẩn hóa); nếu muốn biết thực tế có theo guideline không → `brand-identity-system-vn` (Audit).

#### Cách "chuyển" sang skill con (chạy được trên mọi nền tảng)

- Nếu môi trường có công cụ gọi skill theo tên: gọi skill con đó.
- Nếu không: đọc file `SKILL.md` của skill con (thường cài cạnh nhau, đường dẫn `../<tên-skill>/SKILL.md` hoặc trong thư mục `skills/` của plugin) và làm theo nó, kể cả các file `references/` nó chỉ tới.
- Nếu skill con chưa được cài: nói rõ skill nào còn thiếu và gợi ý cài cả bộ (repo `github.com/led14900/tupn-brand-skills`); trong lúc chờ, làm phần việc theo bảng tóm tắt ở trên và ghi chú rằng chưa có đầy đủ hướng dẫn chi tiết.

#### Quy trình phối hợp

##### A. Thương hiệu mới từ đầu
1. `logo-design-vn`: phỏng vấn, brief, ba hướng, logo và bộ phiên bản.
2. `brand-identity-system-vn` (Dựng khung): chốt quyết định cho 6 yếu tố và danh mục điểm chạm ưu tiên.
3. `brand-guideline-vn`: cẩm nang 12 phần + quick guide 1 trang + design tokens.
4. `design-review-vn`: thẩm định các ấn phẩm đầu tiên (name card, fanpage, biển hiệu) theo guideline vừa làm.

Dùng lại dữ kiện của bước trước cho bước sau (tên, câu chuyện, tính cách, mã màu, font); không hỏi lại người dùng những gì đã có.

##### B. Rebrand / làm mới
1. `brand-identity-system-vn` (Audit): bảng điểm chạm × 6 yếu tố, lỗi gốc.
2. `logo-design-vn` (Làm mới), chỉ khi kết luận audit cho thấy logo là vấn đề.
3. `brand-identity-system-vn` (Đổi mới nhận diện): mức đổi mới và lộ trình chuyển đổi theo đợt.
4. `brand-guideline-vn`: guideline phiên bản mới.

##### C. Chuẩn bị chiến dịch / ấn phẩm hàng loạt
1. `brand-guideline-vn` (Quick guide), nếu chưa có quy chuẩn ngắn để giao designer.
2. `design-review-vn` (Viết brief) cho từng ấn phẩm.
3. `design-review-vn` (Thẩm định → Duyệt vòng sửa) khi có bản thiết kế.
4. `brand-identity-system-vn`: kiểm đồng bộ cả bộ ấn phẩm của chiến dịch.

##### D. Kiểm tra nhanh "thương hiệu đang ổn không"
`brand-identity-system-vn` (Audit rút gọn trên 3–5 điểm chạm) → nếu một ấn phẩm nổi bật lỗi, chuyển ấn phẩm đó sang `design-review-vn`.

Khi chạy quy trình nhiều bước: nêu kế hoạch các bước ở đầu (một dòng mỗi bước), làm xong bước nào báo ngắn kết quả bước đó, và dừng chờ người dùng ở các điểm cần họ chọn (chọn hướng logo, duyệt bảng màu).

#### Menu khi gọi /tupn không kèm yêu cầu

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

#### Nguyên tắc chung của cả bộ (áp dụng xuyên suốt)

- Thang mức lỗi chung: **Nặng** (chặn duyệt) · **Vừa** (sửa trong vòng này) · **Nhẹ** (ghi nhận).
- Mọi nhận xét quy về câu hỏi: yếu tố này giúp hay cản thông điệp và nhận diện?
- Không kiểm được thì nói "chưa kiểm"; không bịa số đo, mã màu, giấy phép, kết quả tra nhãn hiệu.
- Chữ tiếng Việt phải đúng dấu, đúng font hỗ trợ đủ dấu.
- Trả lời bằng tiếng Việt, trừ khi người dùng viết bằng ngôn ngữ khác.

---
Bộ skill TUPN — tác giả Phạm Ngọc Tú (SĐT/Zalo 0915451313 · led14900@gmail.com).


---

## [design-review-vn] SKILL.md

### Thẩm định thiết kế truyền thông

Người làm marketing thường cảm thấy một thiết kế "chưa ổn" nhưng không gọi được tên lỗi, nên feedback thành "làm cho nó sang hơn", "to logo lên". Skill này biến cảm giác đó thành chẩn đoán có cấu trúc: lỗi nằm ở yếu tố nào, vì sao nó làm hỏng thông điệp, và sửa thế nào. Thuộc bộ skill Thiết kế & Nhận diện thương hiệu TUPN: kiến thức thẩm mỹ ứng dụng được đúc thành quy trình cho agent.

Nguyên tắc gốc: một ấn phẩm tốt là ấn phẩm **truyền tải đúng thông điệp mong muốn**. Đẹp là điều kiện cần, không phải mục tiêu cuối. Mọi nhận xét phải quy về câu hỏi: yếu tố này giúp hay cản thông điệp?

#### Chọn chế độ

Nói chế độ đang dùng ở câu đầu câu trả lời.

| Chế độ | Khi nào | Làm gì |
|---|---|---|
| **Thẩm định** (mặc định) | có ảnh/PDF/link thiết kế | đi đủ quy trình bên dưới, xuất báo cáo |
| **Feedback cho designer** | "viết góp ý gửi designer/agency" | thẩm định rồi viết lại thành danh sách sửa ngắn, lịch sự, đo được |
| **Viết brief** | chưa có thiết kế, cần giao việc | dùng khuôn trong `references/brief-va-phan-cap.md` |
| **Cắt gọt nội dung** | "nhiều chữ quá", "đưa gì vào poster" | phân cấp thông tin, chọn 4–6 cụm giữ lại, chuyển phần còn lại ra kênh khác |
| **Kiểm tra trước in/đăng** | sắp in hoặc sắp đăng | soát lỗi chặn (chính tả, dấu, số liệu, ngày giờ, liên hệ) + nhóm Hậu thiết kế (câu 16–20) + màu/kích thước |
| **So sánh phương án** | 2+ phương án | chấm từng phương án theo cùng bảng, chọn một, nói lý do bằng một câu, nêu thứ nên "mượn" từ phương án bị loại |
| **Duyệt vòng sửa** | designer đã sửa, gửi bản mới | đối chiếu danh sách vòng trước: Đã sửa / Sửa chưa tới / Chưa sửa / Phát sinh; không mở thêm góp ý chủ quan mới (xem `references/brief-va-phan-cap.md`) |

#### Quy trình thẩm định

##### 0. Lấy bối cảnh (hỏi tối đa 3 câu nếu thiếu, không có thì tự giả định và ghi rõ)

- Mục tiêu ấn phẩm: giới thiệu, kích thích mua, khuyến mãi, sự kiện, tuyển dụng…
- Khách hàng mục tiêu và kênh/bề mặt (in A4, standee, Facebook feed, story, màn hình LED, bao bì trên kệ…).
- Có brand guideline không (logo, màu, font quy chuẩn)? Có brief gốc không?
- Thông tin quan trọng nhất người xem phải nhớ là gì?

Thiếu bối cảnh mà người dùng không trả lời: suy ra mục tiêu và kênh từ chính ấn phẩm, ghi dòng "Giả định:" ở đầu báo cáo.

##### Đầu vào không phải một ảnh rõ nét

Cách xử lý chi tiết ở `references/tinh-huong-dau-vao.md`. Tóm tắt:

| Đầu vào | Làm gì |
|---|---|
| Chỉ có mô tả bằng lời | thẩm định phần suy ra được (thứ bậc thông tin, lượng chữ, lựa chọn font/màu theo mô tả); nói rõ chưa nhìn thấy thiết kế; xin ảnh |
| Ảnh nhỏ, mờ, chụp lệch | chấm phân cấp, bố cục, màu; không kết luận về chữ nhỏ, chất lượng ảnh, căn gióng tinh; ghi vào "Chưa kiểm được" |
| PDF/tài liệu nhiều trang (profile, brochure, hồ sơ năng lực, slide) | chấm nhịp cả tập trước (bìa, lưới, hệ tiêu đề, độ lặp lại), rồi soi kỹ bìa + 2–3 trang tiêu biểu + trang yếu nhất; ghi số trang cho mỗi nhận xét |
| Ảnh chụp website, landing page | thêm kiểm màn hình đầu tiên, nút kêu gọi hành động, bản di động; không phán về tốc độ hay tương tác |
| Carousel, bộ bài đăng | chấm ảnh đầu (có giữ người lướt không), mạch chuyện giữa các ảnh, ảnh cuối (lời kêu gọi), độ đồng bộ cả bộ |
| Storyboard, khung hình video/TVC | chấm 3 giây đầu, chữ trên hình, vùng an toàn của nền tảng, lúc và cách thương hiệu xuất hiện; không phán về nhịp dựng, âm thanh nếu chưa xem video |
| Tài liệu song ngữ Việt–Anh | thêm kiểm thứ bậc hai ngôn ngữ và dấu tiếng Việt (`references/chu-viet-de-doc.md`) |

##### 1. Ấn tượng 5 giây

Trước khi phân tích, trả lời ba câu như một người qua đường:
1. Năm giây đầu cảm thấy gì? (cảm xúc, ngành hàng, phân khúc)
2. Thiết kế đã truyền được bao nhiêu phần thông điệp mong muốn?
3. Nếu chưa đủ, vấn đề nằm ở đâu?

Ghi thứ tự mắt đi: thấy gì thứ nhất, thứ hai, thứ ba. So với thứ tự mà marketer muốn. Đây là phép thử nhanh nhất cho phân cấp thông tin. (Với người thật: nhắm mắt rồi mở ra nhìn 3 lần; hoặc đưa 3 người nhìn 3 giây và hỏi "thấy gì đầu tiên, tiếp theo, tiếp theo nữa".)

##### 2. Đi qua 9 nhóm yếu tố

Chi tiết từng nhóm, dấu hiệu lỗi và cách sửa trong `references/9-bi-kip.md`. Bộ câu hỏi đầy đủ trong `references/20-cau-hoi.md`.

| # | Nhóm | Câu hỏi cốt lõi |
|---|---|---|
| 1 | Phân cấp & dẫn dắt | Có đúng một điểm chính? Mắt đi theo thứ tự mong muốn? Có quá tải nội dung? |
| 2 | Khoảng trống | Khoảng trống có mục đích? Nội dung được phân vùng? Khoảng cách chữ, dòng dễ đọc? |
| 3 | Căn gióng | Các cụm có chung trục căn? Có cụm "lạc" không liên kết với gì? |
| 4 | Tính cách font | Font hợp ngành hàng và tính cách thương hiệu? |
| 5 | Phối font | Tối đa 2–3 font? Tiêu đề nổi bật, nội dung dễ đọc, không tranh chấp? |
| 6 | Màu sắc | Có một màu chủ đạo? Đúng màu nhận diện? Tương phản chữ/nền đủ? |
| 7 | Hình ảnh | Đúng tinh thần thông điệp? Đủ chất lượng (độ phân giải, ánh sáng, bố cục)? Ứng dụng hợp lý? |
| 8 | Nhận diện & đồng bộ | Đúng guideline (logo, màu, font, họa tiết)? Đồng bộ với các ấn phẩm cùng chiến dịch? |
| 9 | Tính ứng dụng | Thi công/in được? Hiển thị tốt trên điện thoại? Chất liệu, kích thước, chi phí hợp lý? |

Ấn phẩm có chữ tiếng Việt (gần như luôn có): soát thêm theo `references/chu-viet-de-doc.md` — dấu bị cắt hoặc chạm dòng trên, chữ lệch font ở ký tự có dấu, in hoa có dấu chồng quá chật, sai chính tả và dấu thanh, định dạng số tiền, ngày giờ, số điện thoại. Lỗi chính tả, sai số liệu, sai ngày giờ, sai liên hệ luôn là lỗi **Nặng** dù thiết kế đẹp.

##### 3. Hậu thiết kế

Trùng ý tưởng với sản phẩm khác trên thị trường? Khó thi công? Rủi ro sai màu khi in (sai lệch màu in tính bằng ΔE, không tính bằng %; ngưỡng chốt với nhà in, xem câu 18 trong `references/20-cau-hoi.md`)? Đã tối ưu chi phí? Đã đáp ứng hết brief?

##### 4. Chấm điểm, xếp mức và kết luận

Chấm 1–5 cho 9 nhóm, mỗi nhóm một câu lý do (1 = hỏng thông điệp, 3 = dùng được nhưng yếu, 5 = làm rất tốt). Nhóm không áp dụng thì ghi "–", không ép điểm. Điểm 5 ở mọi nhóm là đáng ngờ: xem lại mình đã bỏ qua gì.

Xếp mỗi lỗi vào một mức (dùng chung cả bộ skill):

| Mức | Nghĩa | Xử lý |
|---|---|---|
| **Nặng** | cản thông điệp hoặc gây rủi ro: người xem không thấy/không đọc được thông tin chính ở kích thước thật; sai chính tả, số liệu, ngày giờ, liên hệ; sai logo hoặc màu nhận diện; gây hiểu nhầm về sản phẩm; không in/thi công được | chặn duyệt, phải sửa |
| **Vừa** | thông điệp vẫn tới nhưng yếu hoặc kém chuyên nghiệp: phân cấp chưa rõ, căn gióng lệch, font tranh chấp, khoảng trống chật | sửa trong vòng này |
| **Nhẹ** | tinh chỉnh, khẩu vị | ghi nhận, designer tự quyết |

Chọn **tối đa ba lỗi cần sửa trước** theo mức ảnh hưởng tới thông điệp (không theo thứ tự xuất hiện); lỗi còn lại gom ngắn vào "Lỗi khác". Kết luận bằng một trong ba: **Duyệt** — **Duyệt sau khi sửa lỗi Nặng** — **Chưa duyệt, cần phương án lại** (khi hỏng từ ý tưởng hoặc thứ bậc thông tin, sửa lẻ không cứu được).

#### Mẫu báo cáo

```
**Chế độ:** Thẩm định — <loại ấn phẩm, kênh>
**Giả định:** <nếu phải tự suy mục tiêu, khách, kênh>
**Kết luận:** <Duyệt / Duyệt sau khi sửa lỗi Nặng / Chưa duyệt> — <một câu lý do>
**Ấn tượng 5 giây:** <cảm nhận> — mắt đi: <1> → <2> → <3> (mong muốn: <…>)

| Nhóm | Điểm | Nhận xét |
|---|---|---|
| Phân cấp & dẫn dắt | 3/5 | … |
| … (đủ 9 nhóm) | | |

**Cần sửa trước (tối đa 3)**
1. [Nặng] <lỗi, vị trí> — <hậu quả với người xem> — sửa: <hành động cụ thể, đo được>
2. [Vừa] …
3. …

**Lỗi khác:** <gạch đầu dòng ngắn, kèm mức>
**Giữ lại:** <điểm đang làm tốt, để designer không sửa mất>
**Câu hỏi cho designer/marketer:** <nếu còn thiếu dữ kiện>
**Chưa kiểm được:** <ví dụ: màu in thực tế, hiển thị trên máy thật, chữ nhỏ do ảnh mờ>
```

Người dùng chỉ hỏi nhanh ("ổn không?") thì trả lời gọn: kết luận, ấn tượng 5 giây, ba lỗi cần sửa, điểm giữ lại — bỏ bảng, và nói có thể chấm đủ 9 nhóm nếu cần. Một báo cáo mẫu điền đủ ở Ví dụ 7 trong `references/vi-du-tham-dinh.md`.

#### Cách viết một góp ý tốt

- Gọi tên yếu tố và vị trí: "cụm ngày giờ ở góc phải dưới", không "chỗ kia".
- Nói hậu quả với người xem: "khách lướt 3 giây sẽ không thấy mức giảm 50%".
- Đưa hướng sửa đo được: "tăng tiêu đề lên gấp 2–3 lần cụm phụ", "đổi chữ trắng trên vàng sang nâu đậm", "căn trái toàn bộ cụm thông tin theo mép logo".
- Không ra lệnh thẩm mỹ mơ hồ ("sang hơn", "trẻ hơn") mà không kèm yếu tố cụ thể (font có chân nhọn, bớt màu, thêm khoảng trống…).
- Tôn trọng ý đồ của designer: hỏi trước khi kết luận một lựa chọn lạ là lỗi.
- Ưu tiên ít mà đúng: 3 sửa quan trọng hơn 15 lời chê.
- Gom mọi góp ý vào **một lượt** mỗi vòng; góp ý nhỏ giọt và đổi ý giữa chừng là nguồn mâu thuẫn chính với designer. Góp ý trái brief gốc thì gọi đúng tên là "đổi yêu cầu", không phải "lỗi".

#### Giới hạn phải nói thật

- Chỉ nhìn ảnh màn hình thì không kết luận được màu in, chất liệu, độ sắc nét bản in. Nói rõ.
- Không đọc được chữ trong ảnh (quá nhỏ, mờ) thì nói không đọc được, không đoán nội dung rồi nhận xét chính tả.
- Tương phản chữ/nền ước lượng bằng mắt là ước lượng; có mã màu và công cụ thì đo (chữ thường cần khoảng 4,5:1, chữ lớn 3:1).
- Không tự nhận đã "đối chiếu guideline" nếu người dùng chưa đưa guideline; khi đó chỉ nhận xét tính nhất quán nội tại.
- Ý nghĩa màu sắc phụ thuộc văn hóa và trải nghiệm cá nhân; bảng ý nghĩa màu là gợi ý, không phải luật.
- Các con số thống kê trong tài liệu tham khảo là số liệu tham khảo do TUPN tổng hợp; trước khi đưa vào báo cáo cho khách, kiểm chứng lại và ghi nguồn gốc, đừng trình bày như sự thật đã kiểm chứng.

#### Tài liệu kèm theo

| Việc | Đọc |
|---|---|
| Bộ 20 câu hỏi kiểm định, diễn giải từng câu | `references/20-cau-hoi.md` |
| Kiến thức chi tiết 9 bí kíp: phân cấp, khoảng trống, căn gióng, font, màu, ảnh, đồng bộ, ứng dụng | `references/9-bi-kip.md` |
| Khuôn brief, cắt gọt thông tin, cách test phân cấp, mẫu feedback, quy trình các vòng sửa | `references/brief-va-phan-cap.md` |
| Xử lý từng loại đầu vào: mô tả lời, ảnh mờ, tài liệu nhiều trang, web, carousel, video, B2B/công nghiệp, song ngữ | `references/tinh-huong-dau-vao.md` |
| Chữ tiếng Việt dễ đọc: dấu, giãn dòng, in hoa, chính tả, số liệu, song ngữ | `references/chu-viet-de-doc.md` |
| In ấn, giấy, màu in, thiết kế online, bao bì, kích thước phổ biến | `references/ung-dung-in-an-online.md` |
| Ví dụ thẩm định mẫu (lỗi điển hình, cách sửa, một báo cáo điền đủ) | `references/vi-du-tham-dinh.md` |

---
Thuộc bộ TUPN. Việc trải nhiều mảng (ví dụ logo + guideline + kiểm ấn phẩm, hoặc làm thương hiệu trọn gói) thì dùng skill điều phối `tupn` (gõ `/tupn`).

Bộ skill TUPN — tác giả Phạm Ngọc Tú (SĐT/Zalo 0915451313 · led14900@gmail.com).


---

## [design-review-vn] references/20-cau-hoi.md

### 20 câu hỏi kiểm định thiết kế truyền thông

Khung câu hỏi dùng để quy trình hóa việc duyệt ấn phẩm. Bộ câu hỏi do TUPN tổng hợp. Câu hỏi chia 5 chặng: cảm nhận tổng thể → bố cục & thông tin → chữ, màu, ảnh → đồng bộ → hậu thiết kế.

#### Chặng A — Cảm nhận đầu tiên

1. **Năm giây đầu tiên gợi cảm giác gì?** Ghi cảm xúc, ngành hàng, phân khúc mà người lạ đoán ra.
2. **Đã truyền được bao nhiêu phần thông điệp và cảm giác mong muốn?** Ước lượng phần trăm, so với mục tiêu.
3. **Nếu chưa đủ, vấn đề ở đâu?** Ghi giả thuyết, rồi kiểm chứng bằng các câu dưới.

#### Chặng B — Bố cục và thông tin

4. **Mắt nhìn vào đâu trước?** Mọi thứ không thể cùng nổi bật. Phải có một điểm chính đủ thu hút để người xem muốn đọc tiếp và cầm ấn phẩm lâu hơn.
5. **Ấn phẩm có dẫn người xem đi đúng hướng?** Nhiều thông tin và hình mà không có lối dẫn thì người xem rối, bỏ lỡ thông tin chính hoặc không nhớ điều thương hiệu muốn nhấn mạnh.
6. **Thông tin đã phân cấp rõ chưa?** Đâu là chính, đâu là phụ, cái nào cần thấy trước. Càng nhiều chữ càng phải phân cấp chặt.
7. **Nội dung có quá tải không?** Đủ thông tin để đạt mục đích chưa, sắp xếp hợp lý chưa? Diện tích càng nhỏ càng phải chọn lọc; cụm thông tin dài, dàn trải là dấu hiệu cần cắt.
8. **Các thành phần đã gọn gàng, chỉn chu chưa?** Ngoài ấn tượng và phá cách, sự chỉn chu tạo cảm giác tin cậy.

#### Chặng C — Chữ, màu, hình

9. **Font có hợp tính cách thương hiệu?** Mỗi font có cá tính; font cùng cá tính với thông điệp sẽ cộng hưởng với người xem.
10. **Các font có tranh chấp nhau không?** Mỗi font có mặt phải có lý do; hỏi "vì sao là hai font này mà không phải hai font khác".
11. **Màu sắc có thể hiện tính cách sản phẩm/thương hiệu?** Màu khó đánh giá nhất vì gắn với cảm xúc và trải nghiệm; cần soi kỹ màu có chuyển đúng thông điệp và cảm xúc không.
12. **Hình ảnh có truyền đúng thông điệp?** Hình là yếu tố trực quan và dễ tạo cảm xúc nhất; hình sai ý dễ gây hiểu lầm.
13. **Hình ảnh có đảm bảo chất lượng?** Thông điệp ảnh, kỹ thuật chụp, kích thước/độ phân giải. Ngành nhạy cảm (đồ ăn, đồ uống, thực phẩm, thời trang) càng dễ phản tác dụng khi ảnh kém.

#### Chặng D — Tổng thể và đồng bộ

14. **Ngôn ngữ thiết kế đã đồng bộ chưa?** Một ấn phẩm nhiều "ngôn ngữ" giống quyển sách viết bằng nhiều thứ tiếng: cảm xúc người xem bị ngắt quãng.
15. **Mọi thứ có theo nhận diện thương hiệu?** Đồng bộ giúp khách nhớ thương hiệu, gắn với hình ảnh chuyên nghiệp, không nhầm với doanh nghiệp khác.

#### Chặng E — Hậu thiết kế (tính khả thi)

16. **Có trùng ý tưởng với sản phẩm khác trên thị trường?** Giai đoạn "tham khảo" vừa để tìm ý mới vừa để kiểm tra trùng lặp.
17. **Có khó thi công/triển khai không?** Đẹp trên màn hình chưa đủ; phải sống được ở thành phẩm. Ấn phẩm digital phải hiển thị tốt và phối hợp được với hoạt động online khác.
18. **In xong có sai màu không?** Thành phẩm không bao giờ giống hệt màn hình; sai lệch đo bằng ΔE so với mẫu chuẩn đã ký, không ước bằng %. Mốc hay dùng: màu nhận diện ΔE khoảng 2–3, màu nền CMYK theo ISO 12647-2 tối đa khoảng 5; ngưỡng cuối chốt với nhà in trước khi chạy máy. Chỉ có ảnh màn hình thì không kết luận.
19. **Đã tối ưu chi phí chưa?** Hình ảnh, màu, kích thước, chất liệu, gia công đều tác động tới chi phí.
20. **Đã đáp ứng hết yêu cầu đặt ra?** Đối chiếu lại brief: đạt bao nhiêu phần trăm kỳ vọng, có gì bị bỏ sót. Brief rõ ngay từ đầu giúp duyệt có cơ sở và giảm mâu thuẫn.

#### Cách dùng nhanh

- Duyệt nhanh một bài đăng: câu 1, 4, 6, 7, 10, 11, 15.
- Duyệt bản in: thêm 13, 17, 18, 19.
- Duyệt bao bì: thêm phần bao bì trong `ung-dung-in-an-online.md`.
- Luôn kết thúc bằng câu 20.


---

## [design-review-vn] references/9-bi-kip.md

### 9 bí kíp thẩm định thiết kế

Chín bí kíp do TUPN tổng hợp. Mỗi bí kíp gồm: vì sao quan trọng, dấu hiệu lỗi, cách sửa, câu chốt để kiểm.

#### Mục lục
1. Phân cấp và dẫn dắt thị giác
2. Khoảng trống (nhịp nghỉ thị giác)
3. Căn gióng
4. Tính cách của chữ
5. Phối hợp font
6. Màu sắc thương hiệu
7. Hình ảnh
8. Nhận diện và đồng bộ ("Hãy nhớ tới tôi")
9. Tính ứng dụng

---

#### 1. Phân cấp và dẫn dắt thị giác

**Vì sao:** Người xem thường chỉ có khoảng 3 giây cho một ấn phẩm (lướt newsfeed, đi ngang biển quảng cáo). Khi mở một trang mới, họ tự hỏi ngay: đây có phải thứ mình tìm, nó ở đâu, tìm thế nào. Hệ thống phân cấp cho phép lướt và bắt ý chính; trang không phân cấp buộc người xem đọc từng chữ.

**Phân cấp là gì:** sắp xếp thông tin theo mức quan trọng so với mục đích ấn phẩm, rồi dùng thị giác (tỉ lệ, vị trí, màu, độ đậm, khoảng trống) để báo yếu tố nào cần chú ý trước. Cùng một bộ thông tin, đổi thứ bậc sẽ đổi thông điệp: nhấn "Grand Opening" khác nhấn "-50% toàn bộ sản phẩm" khác nhấn tên thương hiệu.

**Cách làm:**
- Marketer tự xếp hạng thông tin trước khi giao designer (marketer hiểu mục tiêu rõ nhất; đừng để designer tự cắt gọt). Ví dụ thứ tự: (1) tên chương trình, (2) ưu đãi, (3) thời gian, (4) thương hiệu + liên hệ.
- Giải pháp mạnh và phổ biến nhất là **tỉ lệ**: cụm chính lớn gấp 2–3 lần cụm phụ. Các nguyên tắc tương phản, lặp lại, liên kết đều hỗ trợ phân cấp.
- Không đòi "thiết kế đơn giản" nhưng nhồi nhiều thông tin.

**Dấu hiệu lỗi:** nhiều cụm cùng cỡ; mắt nhảy lung tung; thông tin chính nằm ở vùng yếu; người xem kể lại sai thứ tự.

**Kiểm:** nhắm mắt – mở mắt nhìn 3 lần; hoặc 3 người, mỗi người nhìn 3 giây, kể "thấy gì đầu tiên, tiếp theo, tiếp theo nữa". Khi thứ tự họ kể trùng thứ tự mong muốn, phân cấp đạt.

> Chốt: Bố cục phân cấp rõ, hệ thống phân cấp hoạt động đúng và dẫn người xem theo luồng thông tin định hướng.

#### 2. Khoảng trống (nhịp nghỉ thị giác)

**Vì sao:** Như âm nhạc cần nốt lặng, thiết kế cần khoảng trống để mắt nghỉ và để các yếu tố không lẫn vào nhau. Thiết kế tốt không phải tận dụng từng milimét vuông mà là chuyển tải được thông điệp trọng tâm. Khoảng trống hay là điểm tranh cãi giữa marketer (thấy lãng phí) và designer (thấy cần thiết).

**Hai loại:**
- *Khoảng trống chủ động*: designer cố ý để nhấn mạnh, tạo cấu trúc, tạo chỗ nghỉ rồi dẫn mắt sang yếu tố khác.
- *Khoảng trống bị động*: tự hình thành giữa các từ, các dòng, quanh biểu tượng.

**Quy luật:** khoảng rộng thì *ngăn cách*, khoảng hẹp thì *kết nối*. Kiểm soát khoảng cách là kiểm soát nhóm thông tin. Với tài liệu dài (profile, catalogue), xen kẽ khoảng trống giữa chữ và hình giúp người đọc theo được đến cuối.

**Dấu hiệu lỗi:** chữ sát mép; các cụm dính nhau nên đọc nhầm nhóm; khoảng trống lớn vô chủ đích (ví dụ mảng màu trống ở mặt sau name card); khoảng cách dòng quá chặt (với chữ Việt: dấu dòng dưới chạm chân chữ dòng trên — xem `chu-viet-de-doc.md`).

> Chốt: Đủ khoảng trống để chia tách bố cục, nội dung được phân vùng rõ, khoảng cách chữ và dòng cho trải nghiệm đọc thuận tiện.

#### 3. Căn gióng

**Vì sao:** Đường gióng (thuộc hệ thống lưới) tạo liên kết ngầm giữa các yếu tố ở vị trí khác nhau, cho cảm giác bình tĩnh, ổn định, chuyên nghiệp. Sự chỉn chu chi tiết tạo niềm tin.

**Cách làm:** các cụm chọn một kiểu căn (trái hoặc phải) và tự gióng với nhau trong bố cục lớn; cụm khác biệt (ví dụ căn giữa) vẫn phải bám vào một trục chung.

**Dấu hiệu lỗi:** cụm căn trái, cụm căn phải, cụm căn giữa trong cùng tương quan vị trí; website hay hotline "lạc" không gióng với gì; mép ảnh, mép chữ lệch vài pixel.

**Lưu ý:** "vui nhộn" (ví dụ đồ chơi trẻ em) không có nghĩa là bỏ căn gióng; có thể tạo vui bằng font bo tròn, màu tương phản, hình ảnh, mà vẫn gọn gàng.

> Chốt: Mọi yếu tố được sắp xếp có chủ đích, tạo tính ổn định và cảm giác dễ chịu, chuyên nghiệp.

#### 4. Tính cách của chữ

Bốn nhóm font cơ bản (không chân, có chân, viết tay, trang trí — riêng nhóm có chân chia thành chân nhọn và chân vuông) và cảm giác thường gợi ra:

| Nhóm | Cảm giác | Hợp với | Lưu ý |
|---|---|---|---|
| Không chân (sans) | trẻ trung, năng động, hiện đại, gọn | công nghệ, đồ ăn nhanh, cà phê mang đi, xây dựng (bản dày) | dễ đọc trên màn hình độ phân giải thấp |
| Có chân nhọn (serif) | tinh tế, sang trọng, cổ điển | mỹ phẩm cao cấp, thời trang, tạp chí, hàng hiệu | in ấn tốt |
| Có chân vuông (slab) | chững chạc, chắc chắn, bền vững | tài chính, công nghiệp, thương hiệu cần tin cậy | dễ nặng |
| Viết tay | thân thiện, cá nhân, hơi hoài cổ, nữ tính | thời trang, mỹ phẩm, nghệ thuật, thủ công | chỉ làm điểm nhấn |
| Trang trí | gây chú ý, cảm xúc mạnh | tiêu đề, logo, poster sự kiện/phim | không dùng cho nội dung dài |

Thêm các sắc thái theo tạo hình:
- Nét **dày** → vững chắc, tin tưởng (nhưng dễ nặng nề); nét **mảnh** → nhẹ nhàng.
- **Bo tròn góc** → gần gũi, dễ thương, an toàn: trẻ em, gia đình, đồ ăn.
- **Sắc nhọn, gai góc** → nguy hiểm, bí ẩn, cảnh báo: phim kinh dị, phép thuật.
- Thực tế ngành: bất động sản/xây dựng hay dùng không chân dày; sản phẩm cho nữ hay dùng font mảnh chân nhọn; fast-food dùng không chân (nhanh, trẻ).

Font viết tay/trang trí đặt thành đoạn dài sẽ quấn nét vào nhau, rối mắt, mất chi tiết ở cỡ nhỏ.

> Chốt: Font phải phù hợp ngành hàng, thể hiện tính cách thương hiệu và thông điệp truyền tải.

#### 5. Phối hợp font

**Cách làm:**
1. Phân cấp thông tin trước.
2. Chọn một font thể hiện đặc tính nổi bật nhất cho cụm chính (tiêu đề, tên thương hiệu).
3. Từ font thứ hai trở đi, dùng font đơn giản (có chân hoặc không chân), tạo chính phụ bằng tỉ lệ.
4. Một ấn phẩm thường dùng tối đa 3 font; một font vẫn đủ đa dạng nhờ tương phản cỡ, hoa/thường, đậm/mảnh. Màu và hình cũng gánh phần đa dạng.

**Tiêu đề vs nội dung:** tiêu đề ngắn, nổi bật bằng tỉ lệ/hiệu ứng, mang tinh thần sản phẩm; nội dung rõ ràng, mạch lạc, không nhấn nhá quá nhiều.

**Tranh chấp khác:** chữ bị chìm vì nền, mảng màu, họa tiết quá mạnh cũng là tranh chấp.

> Chốt: Font tiêu đề rõ và nổi bật, font nội dung dễ theo dõi, các font không đối lập về tính chất và đường nét.

#### 6. Màu sắc thương hiệu

**Cảm nhận màu là chủ quan:** cùng màu đỏ, người nghĩ tình yêu, người nghĩ chiến tranh; môi trường sống và trải nghiệm chi phối. Nhưng có những quy ước ngành hình thành theo thời gian.

**Màu ngành phổ biến (Việt Nam):** cà phê → nâu (cam, đen); rau sạch, nông nghiệp → xanh lá; đồ ăn nhanh → đỏ, vàng; giáo dục, xuất bản → xanh dương; ngân hàng → đỏ và xanh dương (khoảng 70% ngân hàng VN — số liệu tham khảo do TUPN tổng hợp).

**Ba cách chọn màu thương hiệu:**
1. *Theo màu phổ biến của ngành*: dễ, nhanh, nhưng khó tạo dấu ấn.
2. *Theo nguyên liệu sản phẩm*: nâu hạt cà phê, xanh rau lá.
3. *Theo tính cách thương hiệu và khách hàng*: mở nhất, giúp khác biệt (ví dụ một ngân hàng chọn vàng cam + tím giữa rừng đỏ/xanh; quán cà phê dùng xanh dương công sở hoặc chỉ trắng đen). Tốt nhất là kết hợp cách 3 với 1 hoặc 2.

**Trong một ấn phẩm:** có một **màu chủ đạo** (chiếm nhiều nhất, thể hiện đặc tính hoặc là màu nhận diện) + các **màu phụ trợ**; không có chính phụ thì tranh chấp. Màu nhận diện xuất hiện theo đúng guideline.

**Tương phản:** hai màu tối chồng nhau (chữ đen trên nâu đậm) làm chữ chìm; hai màu sáng (cam trên xanh lá non, trắng trên vàng) làm điểm nhấn mất tác dụng. Điểm nhấn phải tương phản với nền.

**Ý nghĩa màu (gợi ý, không phải luật):**

| Màu | Tích cực | Tiêu cực |
|---|---|---|
| Xanh đậm (navy) | hòa bình, chắc chắn, đáng tin, tinh khiết, chiều sâu | lạnh lẽo, u buồn |
| Xanh dương nhạt | yên bình, nhẹ nhàng, thông cảm | lạnh, đố kỵ |
| Xanh lá | môi trường, phát triển, hy vọng, tươi mát | ganh ghét, keo kiệt |
| Vàng | ấm áp, năng lượng, vui tươi, hấp dẫn | khó chịu, nóng giận |
| Hồng | ngọt ngào, nữ tính, quyến rũ | yếu đuối |
| Đỏ | tình yêu, đam mê, sức mạnh, nhiệt huyết | nguy hiểm, tức giận, cảnh báo |
| Nâu | thận trọng, vững chắc, lâu dài | bảo thủ |
| Cam | dũng cảm, tự tin, thân thiện, thành công | lười biếng, chậm chạp |
| Tím | quý tộc, sang trọng, huyền bí, sáng tạo | buồn rầu, vô vọng |
| Đen | hiện đại, mạnh mẽ, sang trọng, quyền lực | tối tăm, nguy hiểm |
| Trắng | tinh khiết, tươi mát, sạch sẽ | trống rỗng, cô đơn |
| Xám | thông minh, đáng tin | mờ nhạt, buồn |

Văn hóa: đỏ ở VN/Trung Quốc là may mắn; ở Nam Phi gợi tang tóc; ở Ấn Độ là quyền lực; ở Thái Lan gắn với ngày Chủ nhật.

> Chốt: Màu nhận diện xuất hiện đúng guideline, các màu phối hợp phân chia hợp lý, thống nhất với định hướng thương hiệu.

#### 7. Hình ảnh

**Vì sao:** Trong bốn yếu tố thẩm mỹ cơ bản (bố cục, chữ, màu, hình), hình là công cụ truyền thông điệp hiệu quả nhất. Hình nhất quán với định vị (ví dụ dầu gội "suôn mượt" luôn dùng tóc dài óng ả; dầu gội "sạch gàu" nhấn vào gàu bị đánh bay) tạo chiến dịch đồng nhất.

**Ba lớp kiểm:**
1. *Đúng tinh thần*: phải định hình tinh thần thương hiệu trước khi chọn ảnh; phong cách ảnh riêng là cách tạo khác biệt (ví dụ thời trang chuyển từ nền trơn sang street, mix đồ, concept).
2. *Chất lượng*: hai nguyên nhân ảnh kém — (a) chụp kém: góc, sắp đặt, ánh sáng, đạo cụ; (b) file kém: kích thước/độ phân giải nhỏ gây vỡ, mờ. Ảnh đại diện thương hiệu phải được đầu tư (food stylist có thể mất hàng giờ cho một shot).
3. *Tính ứng dụng*: biết trước ảnh dùng cho ấn phẩm nào, cắt ghép ra sao, khổ ngang hay dọc, chừa chỗ cho chữ — nếu không sẽ phải chụp lại. Chụp ảnh diễn ra *sau* khi thống nhất concept.

**Gợi ý brief ảnh:** đen trắng hay màu? chụp vật hay người? bao nhiêu chủ thể? tư thế? bối cảnh? phong cách (vintage, hiện đại, thanh lịch)? tông màu (ấm tạo thân thiện)?

> Chốt: Hình thể hiện đúng cảm xúc và thông điệp, phối hợp ăn ý với tổng thể, đủ chất lượng và tính ứng dụng.

#### 8. Nhận diện và đồng bộ

**Vì sao:** Mỗi ngày người thành thị tiếp nhận hàng nghìn thông điệp marketing; khách cần tiếp xúc nhiều lần (con số hay được dẫn là trung bình 17 lần — số liệu tham khảo do TUPN tổng hợp) mới mua. Mỗi lần gặp mà thông điệp và hình ảnh khác nhau, khách nhầm với đối thủ hoặc tưởng thương hiệu mới. Thứ quen thuộc tạo tin cậy.

**Đồng bộ ở 5 lớp:**
- *Thông điệp*: một thông điệp chính xuyên suốt mọi kênh và ấn phẩm; ngôn ngữ quy chuẩn.
- *Màu*: đúng sắc độ trên mọi phương tiện; có mã CMYK (in), RGB (màn hình), HEX (web), lý tưởng có Pantone.
- *Font*: quy định font tiêu đề và font nội dung.
- *Hình ảnh*: không cần giống hệt nhưng cùng "look & feel" — concept (đen trắng/tươi sáng), cách chụp (chân dung/nghiêng), chủ thể (trẻ em/người già/động vật); ảnh chụp hay minh họa thì giữ một phong cách cho cả in và online.
- *Họa tiết*: lặp lại vị trí, nét, màu họa tiết giữa các trang và tài liệu; họa tiết thường lấy từ logo.

Nhận diện áp dụng cả với chiến dịch ngắn hạn, không chỉ bộ văn phòng hay website.

> Chốt: Các yếu tố theo đúng quy định nhận diện; ngay trong một chiến dịch, nội dung, màu, hình, chữ đều thống nhất.

#### 9. Tính ứng dụng

Một sản phẩm hoàn thiện hội tụ ba yếu tố: **thông điệp – thẩm mỹ – ứng dụng**. Chi tiết in ấn, giấy, online, bao bì, kích thước ở `ung-dung-in-an-online.md`.

Tóm tắt:
- *Offline*: quản màu chặt; giữ bản in đẹp cũ làm mẫu so; chọn nhà in tin cậy, duyệt màu tại xưởng. Kích thước, hình dáng, chất liệu cũng nói về tính cách (name card nhỏ in giấy tái chế cho thương hiệu môi trường; voucher cỡ name card để bỏ ví).
- *Online*: thiết kế đơn giản thắng (một hình mạnh + một câu chữ); kiểm hiển thị trên điện thoại màn hình nhỏ trước khi đăng; đúng kích thước, tỉ lệ từng vị trí hiển thị.
- *Bao bì*: mặt chính chỉ cần tên nhãn hiệu, tên/loại sản phẩm, hình nổi bật; mặt phụ gọn gàng, căn gióng; tuyệt đối không để khách hiểu nhầm loại sản phẩm; dòng sản phẩm giữ bố cục, font, họa tiết, phong cách ảnh, chỉ đổi màu/hình hương vị.

> Chốt: Trước khi duyệt, cân nhắc chất liệu, thi công, in ấn, chi phí, mức độ nổi bật và tính hiển thị.


---

## [design-review-vn] references/brief-va-phan-cap.md

### Brief thiết kế và phân cấp thông tin

#### Khuôn brief gửi designer/agency

```
1. Ấn phẩm:        <loại, kích thước/tỉ lệ, số mặt, kênh hiển thị/in>
2. Mục tiêu:        <giới thiệu / bán hàng / khuyến mãi / sự kiện…> — hành động mong muốn
3. Khách hàng:      <ai, ở đâu, xem trong bối cảnh nào (lướt điện thoại, đi đường…)>
4. Thông điệp chính: <1 câu duy nhất người xem phải nhớ>
5. Thứ bậc thông tin:
   1° <cụm quan trọng nhất>
   2° <…>
   3° <…>
   4° Logo + liên hệ
6. Cảm xúc / tính cách: <3 tính từ cụ thể, ví dụ: ấm áp – tin cậy – gia đình>
7. Nhận diện bắt buộc: <logo bản nào, màu mã gì, font gì (đủ dấu tiếng Việt), họa tiết; link guideline>
8. Hình ảnh:        <có sẵn hay cần chụp/vẽ; concept; ảnh sẽ được cắt ghép ra sao>
9. Tham khảo:       <ví dụ thích/không thích, kèm lý do>
10. Ràng buộc:      <ngân sách in, chất liệu, deadline, yêu cầu pháp lý (ví dụ dòng "không phải là thuốc")>
11. Tiêu chí duyệt: <mắt phải thấy 1° trước; đọc được trên điện thoại; đúng guideline…>
12. Quy trình:      <ai duyệt cuối; số vòng sửa (thường 2–3); hạn mỗi vòng; file bàn giao cần có>
```

Bổ sung theo loại việc (thêm vào mục 1, 5, 8 khi cần):
- **Bộ nhiều kích thước:** liệt kê từng kích thước/tỉ lệ và bản nào là bản gốc; bản nhỏ được bỏ thông tin nào.
- **Tài liệu nhiều trang:** số trang dự kiến, dàn ý từng trang, nội dung chữ đã chốt (đừng để designer dàn trang trên chữ nháp).
- **Song ngữ:** ngôn ngữ chính, vị trí ngôn ngữ phụ, ai chịu trách nhiệm bản dịch.
- **Video/carousel:** thời lượng hoặc số ảnh, ý của 3 giây đầu/ảnh đầu, lời kêu gọi ở cuối, có phụ đề không.
- **B2B/công nghiệp:** số liệu bắt buộc và ngày cập nhật, bản đồ/mặt bằng dùng bản nào, danh sách logo đối tác và thứ bậc.

Marketer là người hiểu mục tiêu rõ nhất, nên tự quyết thứ bậc thông tin. Đừng giao "thiết kế đơn giản" cùng một bài PR dài.

#### Cắt gọt thông tin cho ấn phẩm

Thông tin thường được cân nhắc cho poster:
- Doanh nghiệp: logo, tên, liên hệ
- Tên chương trình
- Slogan chương trình
- Thông tin khuyến mãi (nếu có)
- Thời gian, địa điểm
- Nội dung chương trình

Quy tắc: giữ 4–6 cụm ngắn; phần chi tiết chuyển sang mặt sau tờ rơi, caption, website, fanpage. Thông điệp thú vị + ưu đãi hấp dẫn sẽ kéo người xem tìm hiểu tiếp. Bắt buộc thêm thông tin thì viết lại cho thật ngắn trước khi đưa vào thiết kế.

**Ví dụ chuyển đổi**

Đoạn gốc (từ bài PR): "Dành tặng 50 voucher trị giá 500.000đ cho 20 bạn đăng ký sớm nhất. Chương trình diễn ra từ ngày 20.3 đến 20.4. Mọi chi tiết xin liên hệ số điện thoại… hoặc truy cập website…"

Đưa vào thiết kế:
- Logo doanh nghiệp
- 50 Voucher 500.000đ ← cụm chính
- 20 bạn đăng ký sớm nhất
- 20.3 – 20.4
- Hotline: …
- www.…

(Lưu ý khi cắt gọt: kiểm tra mâu thuẫn số liệu trong bài gốc, như "50 voucher cho 20 bạn", và hỏi lại marketer thay vì tự sửa.)

#### Cách test phân cấp (không cần chuyên môn)

1. **Tự trải nghiệm:** nhắm mắt, mở mắt nhìn thiết kế; lặp khoảng 3 lần. Ghi điều đập vào mắt đầu tiên, yếu tố nào hấp dẫn.
2. **Hỏi người khác:** đưa cho 3 người, mỗi người nhìn 3 giây, hỏi: "Thấy gì đầu tiên? Tiếp theo? Tiếp theo nữa?"
3. Thứ tự họ kể khớp thứ tự trong brief → đạt. Chưa khớp → điều chỉnh tỉ lệ, màu, vị trí, khoảng trống của cụm sai thứ bậc.

Agent không có người thật để hỏi thì mô phỏng bước 1 trên ảnh thu nhỏ (khoảng 25–30% kích thước) và nói rõ đây là ước lượng.

#### Quy trình các vòng sửa

Mục tiêu: chốt được thiết kế trong 2–3 vòng, không sửa vô tận.

**Vòng 1 — góp ý tổng:**
1. Thẩm định đủ quy trình; gom mọi góp ý của mọi người liên quan vào **một** danh sách, một người gửi.
2. Đánh số từng góp ý, ghi mức (Nặng / Vừa / Nhẹ). Việc lớn (ý tưởng, thứ bậc thông tin, bố cục) phải nêu hết ở vòng này.
3. Ghi rõ phần "Giữ nguyên".

**Vòng 2 trở đi — duyệt bản sửa:** lập bảng đối chiếu theo số góp ý của vòng trước.

| # | Góp ý vòng trước | Mức | Trạng thái | Ghi chú |
|---|---|---|---|---|
| 1 | Tăng cụm "-50%" gấp 2–3 lần cụm ngày giờ | Nặng | Đã sửa | |
| 2 | Chữ trắng trên vàng khó đọc | Nặng | Sửa chưa tới | đã đổi nâu nhạt, vẫn chìm khi thu nhỏ → dùng màu ink |
| 3 | Căn trái cụm website | Vừa | Chưa sửa | |
| – | (mới) logo bị đẩy sát mép sau khi tăng tiêu đề | Vừa | Phát sinh | do sửa mục 1 |

Quy tắc:
- Chỉ thêm góp ý mới khi là lỗi **phát sinh do bản sửa** hoặc lỗi **Nặng bị sót** (chính tả, số liệu). Ý thích mới nảy ra để dành, không đưa vào.
- Đổi nội dung, đổi mục tiêu, thêm thông tin sau vòng 1 là **đổi brief**: nói thẳng như vậy và chấp nhận thêm thời gian, đừng gọi là "lỗi của designer".
- Kiểm lại phần "Giữ nguyên" có bị sửa mất không.
- Hết lỗi Nặng và Vừa thì duyệt; lỗi Nhẹ không phải lý do mở thêm vòng.
- Quá ba vòng vẫn chưa ổn: dừng sửa lẻ, quay lại brief — thường là brief chưa rõ hoặc người duyệt chưa thống nhất.

**Vòng cuối trước khi in/đăng:** soát chính tả, số liệu, ngày giờ, liên hệ, mã QR, logo đúng bản, kích thước và hệ màu file (xem `chu-viet-de-doc.md` mục 7 và `ung-dung-in-an-online.md`).

Agent không nhớ vòng trước (phiên mới): xin người dùng dán lại danh sách góp ý cũ hoặc bản thiết kế cũ; không có thì nói rõ đang thẩm định như bản mới.

#### Viết feedback cho designer (mẫu)

```
Chào <tên>, cảm ơn bạn đã gửi phương án. Mình góp ý 3 điểm theo thứ tự ưu tiên:

1. [Cần sửa] Phân cấp: hiện mắt dừng ở hình trước, rồi mới đến "-50%". Mục tiêu là khách thấy mức giảm trước.
   → Bạn tăng cụm "-50%" lên khoảng gấp 2–3 cụm ngày giờ và đặt ở vùng trên/giữa.
2. [Cần sửa] Màu: chữ trắng trên nền vàng khó đọc khi thu nhỏ.
   → Đổi sang <màu nhận diện đậm> hoặc thêm mảng nền tối sau chữ.
3. [Nên sửa] Căn gióng: cụm website đang lơ lửng.
   → Căn theo mép trái của khối thông tin.

Giữ nguyên: font tiêu đề và tông ảnh ấm rất hợp tinh thần gia đình.
Mình cần bản cập nhật trước <giờ/ngày>. Cảm ơn bạn!
```

Khi viết cho designer, đổi nhãn mức cho dễ nghe: Nặng → "Cần sửa", Vừa → "Nên sửa", Nhẹ → "Tùy bạn cân nhắc". Viết cho agency hoặc đối tác bên ngoài thì giữ giọng trang trọng hơn, đánh số góp ý, kèm ảnh chụp có khoanh vị trí nếu được. Viết bằng tiếng Anh cho designer nước ngoài: giữ nguyên cấu trúc, chép chính xác các chữ tiếng Việt cần sửa (không bỏ dấu).


---

## [design-review-vn] references/chu-viet-de-doc.md

### Chữ tiếng Việt dễ đọc: dấu, giãn dòng, chính tả, số liệu

`9-bi-kip.md` nói về font, khoảng cách chữ và dòng ở mức chung. File này bổ sung các điểm kiểm riêng cho **chữ Việt có dấu** theo thực hành dàn chữ phổ biến. Dùng khi soát nhóm 2 (khoảng trống), 4–5 (font) và 9 (ứng dụng).

Vì sao cần: tiếng Việt có dấu phụ (ă â ê ô ơ ư đ) và dấu thanh, nhiều chữ mang **hai tầng dấu** (ấ, ễ, ộ). Chữ cao hơn và thấp hơn chữ Latin không dấu, nên thiết kế làm theo mẫu tiếng Anh hay bị chật, cắt dấu, hoặc lệch font.

#### 1. Dấu bị cắt, bị chạm

Dấu hiệu:
- Dấu của dòng dưới chạm chân chữ dòng trên (g, y, p, q hoặc dấu nặng) — nhất là tiêu đề nhiều dòng in hoa.
- Dấu bị cắt ở mép trên khung chữ, mép ảnh, mép nút bấm, hoặc bị mặt nạ/bo góc xén mất.
- Dấu nặng (ạ, ệ, ọ…) bị cắt ở mép dưới hoặc dính vào đường gạch chân.
- Chữ in hoa có dấu chồng (Ấ, Ễ, Ổ, Ẵ) cao vượt các chữ khác, đụng yếu tố phía trên.

Cách sửa (gợi ý, điều chỉnh theo font):
- Giãn dòng cho chữ Việt rộng hơn mặc định của tiếng Anh: chữ nội dung khoảng 130–150% cỡ chữ khi in và 150–160% trên màn hình; tiêu đề in hoa nhiều dòng khoảng 120–130% trở lên. Mốc tối thiểu là **không dòng nào chạm dấu dòng nào**.
- Thêm đệm trên và dưới cho khung chứa chữ (nút, nhãn, băng tiêu đề); căn giữa theo thân chữ, không theo hộp bao có dấu.
- Không ép chiều cao dòng cố định nhỏ hơn chiều cao thật của chữ có dấu.

#### 2. Chữ lệch font ở ký tự có dấu

Dấu hiệu: trong cùng một từ, vài chữ có dấu trông khác kiểu (đậm nhạt khác, rộng hẹp khác, dấu to bất thường, có chân trong khi chữ khác không chân), hoặc hiện ô vuông, dấu hỏi.

Nguyên nhân: font không có đủ chữ Việt nên phần mềm lấy chữ thiếu từ font khác; hoặc văn bản gõ bằng bảng mã cũ (TCVN3, VNI) mở bằng font Unicode.

Xử lý: đây là lỗi **Nặng** ở ấn phẩm quy chuẩn (trông cẩu thả, mất tin cậy). Yêu cầu đổi sang font đủ chữ Việt hoặc chuyển văn bản về Unicode. Font trang trí, font viết tay tải miễn phí là nơi hay thiếu nhất.

#### 3. Dấu khó phân biệt ở cỡ nhỏ

- Hỏi và ngã, sắc và huyền, ô và ơ, u và ư phải phân biệt được ở cỡ nhỏ nhất dùng thật. Font quá mảnh, quá nén hoặc quá cách điệu làm dấu thành chấm mờ.
- Chữ đặt trên nền ảnh rối: dấu là thứ mất trước. Cần lớp phủ hoặc vùng nền yên.
- Chữ chạy trên đường cong, chữ xoay, chữ bóp méo: dấu biến dạng nặng hơn thân chữ.
- Hiệu ứng viền, bóng đổ, 3D bít dấu ở cỡ nhỏ.

#### 4. In hoa, giãn chữ, căn đều

- Đoạn dài viết toàn IN HOA có dấu khó đọc và tốn chiều cao; in hoa chỉ hợp tiêu đề ngắn.
- Giãn chữ (tracking) rộng cho tiêu đề in hoa thì được; kéo quá rộng làm dấu như rời khỏi chữ.
- Bóp chữ quá chặt làm dấu của hai chữ kề nhau đè lên nhau (ví dụ "ễn", "ời").
- Căn đều hai bên trong cột hẹp tạo các "sông trắng"; tiếng Việt toàn từ ngắn nên căn trái thường đều mắt hơn.
- Tiếng Việt **không ngắt từ bằng gạch nối** cuối dòng: mỗi âm tiết là một đơn vị. Thấy "nghi-ệp" là lỗi.

#### 5. Ngắt dòng theo nghĩa

- Không tách cụm từ ghép, tên riêng, con số với đơn vị qua hai dòng: "Khu công / nghiệp", "Hà / Nội", "500 / ha", "20 / tháng 3" đều gây vấp.
- Tiêu đề nhiều dòng: ngắt ở ranh giới cụm ý, dòng trên không quá ngắn so với dòng dưới; tránh để một từ đứng một mình ở dòng cuối.
- Ngắt dòng sai có thể đổi nghĩa hoặc tạo cụm phản cảm: đọc to từng dòng riêng để kiểm.

#### 6. Cỡ chữ và tương phản tối thiểu (gợi ý)

| Bối cảnh | Gợi ý |
|---|---|
| Nội dung in đọc cầm tay (tờ rơi, brochure) | khoảng 9–11 pt; chú thích không dưới khoảng 7 pt |
| Bài đăng, banner xem trên điện thoại | chữ nhỏ nhất vẫn đọc được khi ảnh thu về bề ngang màn hình điện thoại; thu nhỏ ảnh để kiểm |
| Website, ứng dụng | nội dung khoảng 16 px trở lên |
| Slide trình chiếu | nội dung khoảng 18–24 pt trở lên, kiểm từ hàng ghế cuối |
| Standee, băng rôn, biển | chữ chính đọc được từ khoảng cách xem thật; ít chữ, tương phản cao |

Tương phản chữ/nền: chữ thường khoảng 4,5:1 trở lên, chữ lớn 3:1 (chuẩn WCAG, đo được bằng công cụ khi có mã màu). Chữ mảnh cần tương phản cao hơn chữ đậm. Các con số trên là mốc tham khảo; font khác nhau cho độ lớn nhìn thấy khác nhau ở cùng cỡ.

#### 7. Chính tả, dấu câu, số liệu — soát trước khi duyệt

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

#### 8. Song ngữ

- Ngôn ngữ chính và phụ phân biệt bằng một quy tắc nhất quán (cỡ, độ đậm, màu hoặc nghiêng).
- Giãn dòng đặt theo tiếng Việt (ngôn ngữ cần chỗ hơn), rồi áp cho cả hai.
- Bản tiếng Anh của tên riêng Việt: giữ dấu hay bỏ dấu là quyết định của thương hiệu — kiểm tính nhất quán, đừng tự ý sửa.
- Chi tiết bố cục song ngữ: mục 8 trong `tinh-huong-dau-vao.md`.

#### Checklist 60 giây

- [ ] Không dấu nào bị cắt hoặc chạm dòng khác
- [ ] Không chữ nào lệch font, không ô vuông
- [ ] Hỏi/ngã, ô/ơ, u/ư phân biệt được ở cỡ dùng thật
- [ ] Không ngắt dòng giữa cụm từ, tên riêng, số và đơn vị
- [ ] Chữ nhỏ nhất đọc được trên thiết bị hoặc khoảng cách xem thật
- [ ] Chính tả, tên riêng, số tiền, ngày giờ, liên hệ đã so với brief


---

## [design-review-vn] references/tinh-huong-dau-vao.md

### Xử lý từng loại đầu vào khi thẩm định

Khung 20 câu hỏi và 9 bí kíp được viết cho ấn phẩm một trang nhìn rõ. Thực tế agent nhận đủ loại đầu vào. File này nói cách áp khung cho từng loại và **điều gì không được kết luận**.

Nguyên tắc chung: chấm phần nhìn được, gọi tên phần không nhìn được trong mục "Chưa kiểm được", và xin đúng thứ còn thiếu (một câu, cụ thể).

#### 1. Chỉ có mô tả bằng lời

Người dùng viết "poster nền đỏ, chữ vàng, logo góc phải, nhiều chữ lắm…" mà không gửi hình.
- Làm được: xếp lại thứ bậc thông tin, cắt gọt nội dung, cảnh báo rủi ro suy ra từ mô tả (đỏ + vàng dễ rực và lẫn màu ngành; quá 6 cụm chữ; ba font trở lên).
- Không làm được: chấm điểm 9 nhóm, nhận xét căn gióng, khoảng trống, chất lượng ảnh.
- Trả lời: nêu 3–5 điểm cần kiểm khi nhìn bản thật, viết dưới dạng câu hỏi để người dùng tự soát, và xin ảnh.

#### 2. Ảnh nhỏ, mờ, chụp lệch, chụp màn hình có giao diện bao quanh

- Coi như phép thử "nhìn từ xa": phân cấp, điểm nhìn chính, cân bằng màu, mật độ chữ vẫn chấm được — thậm chí chính xác hơn.
- Không kết luận: chữ nhỏ có đọc được không, ảnh có vỡ không, lệch vài pixel, chính tả ở dòng không đọc nổi.
- Ảnh chụp bản in bằng điện thoại: màu trong ảnh không phải màu in. Không nhận xét sắc độ màu nhận diện.
- Chụp màn hình có khung ứng dụng (thanh công cụ, lề xám): chỉ xét vùng thiết kế; nói rõ mình đã bỏ qua phần khung.

#### 3. Tài liệu nhiều trang (profile, hồ sơ năng lực, brochure, catalogue, slide)

Đi hai lượt.

**Lượt 1 — cả tập (lật nhanh):**
- Bìa có nói được "ai, làm gì, cho ai" trong 5 giây không.
- Có một lưới và một hệ tiêu đề lặp lại không (vị trí tiêu đề, số trang, logo, lề).
- Nhịp: có xen trang thoáng (ảnh lớn, số liệu lớn, trích dẫn) giữa các trang dày chữ không; chuỗi quá ba trang đặc chữ liền nhau là dấu hiệu mệt.
- Mạch nội dung: giới thiệu → năng lực/sản phẩm → bằng chứng (dự án, khách hàng, số liệu) → liên hệ. Thiếu trang liên hệ hoặc lời kêu gọi ở cuối là lỗi hay gặp.
- Đồng bộ: cùng phong cách ảnh, cùng kiểu icon, cùng kiểu biểu đồ, cùng cách viết hoa tiêu đề.

**Lượt 2 — soi kỹ:** bìa, mục lục (nếu có), 2–3 trang tiêu biểu cho từng kiểu bố cục, và trang yếu nhất. Chấm 9 nhóm cho từng trang soi kỹ hoặc gộp một bảng, mỗi nhận xét kèm **số trang**.

Với slide: thêm kiểm "một slide một ý", chữ đủ lớn cho người ngồi hàng cuối, tiêu đề là câu kết luận chứ không phải nhãn chủ đề.

Tài liệu dài hơn khoảng 30 trang: nói rõ đã soi kỹ trang nào, lướt trang nào. Không viết như thể đã soát từng trang.

#### 4. Ảnh chụp website, landing page

- Màn hình đầu tiên (trước khi cuộn): có tên thương hiệu, một câu nói rõ bán gì cho ai, một nút hành động chính nổi nhất không.
- Mỗi màn hình cuộn một ý; phân cấp tiêu đề nhất quán; khoảng trống giữa các khối đủ để tách ý.
- Một màu dành riêng cho hành động chính (nút), không dùng tràn lan cho trang trí.
- Bản di động: chữ nội dung đọc được không phải phóng, nút đủ lớn để bấm ngón tay, không có bảng hay ảnh chữ bị thu nhỏ.
- Không kết luận từ ảnh tĩnh: tốc độ tải, hiệu ứng, trạng thái rê chuột, biểu mẫu có hoạt động không, khả năng tìm thấy trên công cụ tìm kiếm.

#### 5. Carousel và bộ bài đăng mạng xã hội

- Ảnh 1 quyết định có ai lướt tiếp: một ý, chữ lớn, có lý do để vuốt.
- Mỗi ảnh một ý; có dấu hiệu dẫn tiếp (mũi tên, số thứ tự, hình tràn sang ảnh sau).
- Ảnh cuối: lời kêu gọi hành động và nhận diện.
- Cả bộ dùng chung lưới, font, màu, vị trí logo — nhưng không ảnh nào giống hệt ảnh nào.
- Chữ quan trọng nằm trong vùng không bị nền tảng cắt hoặc che (ảnh xem trước bị cắt vuông, nút và chú thích đè ở mép dưới). Thông số thay đổi thường xuyên: có công cụ tìm kiếm thì tra lại, không thì nhắc người dùng tự kiểm.
- Phần lớn người xem bằng điện thoại: thu ảnh về bề ngang cỡ màn hình điện thoại rồi mới đánh giá chữ.

#### 6. Storyboard, khung hình video, TVC

- 3 giây đầu có giữ được người xem và có tín hiệu thương hiệu không (màu, sản phẩm, âm thanh — không nhất thiết logo).
- Chữ trên hình: ít, lớn, đứng đủ lâu để đọc; tương phản với nền chuyển động; không nằm sát mép hoặc vùng bị giao diện nền tảng che.
- Video xem không tiếng là phổ biến trên mạng xã hội: thông điệp chính có hiện bằng chữ hoặc phụ đề không.
- Khung cuối: logo đúng phiên bản, lời kêu gọi, thông tin liên hệ.
- Nhận diện xuyên suốt qua màu trang phục, tông màu phim, đạo cụ (logo lướt vài giây không đủ ghi nhớ).
- Không kết luận khi chỉ có khung hình: nhịp dựng, chuyển cảnh, âm nhạc, lồng tiếng.

#### 7. Ấn phẩm B2B, công nghiệp, bất động sản công nghiệp

Người xem là nhà đầu tư, giám đốc nhà máy, bộ phận mua hàng, đối tác môi giới — đọc để **ra quyết định và trình cấp trên**, không đọc để giải trí. Điều chỉnh trọng số:
- **Bằng chứng trước cảm xúc:** số liệu (diện tích, vị trí, khoảng cách tới cảng/cao tốc/sân bay, hạ tầng điện nước, pháp lý, tiến độ) phải dễ tìm, đúng đơn vị, có nguồn hoặc ngày cập nhật. Số liệu mâu thuẫn giữa các trang là lỗi Nặng.
- **Bản đồ, mặt bằng, sơ đồ:** có chú giải, hướng bắc, tỉ lệ hoặc khoảng cách; màu trên bản đồ không đánh nhau với màu nhận diện; chữ trên bản đồ đọc được khi in A4.
- **Ảnh phối cảnh (render):** ghi chú "hình ảnh minh họa" khi không phải ảnh thực tế; phong cách render đồng nhất; tránh ảnh stock bắt tay, bánh răng, quả địa cầu.
- **Nhiều logo:** chủ đầu tư, đơn vị phát triển, đơn vị tư vấn/môi giới — có thứ bậc rõ ai là chính, logo đối tác đúng bản và đủ vùng an toàn.
- **Song ngữ** (xem mục 8) gần như bắt buộc.
- **Dùng lại được:** tài liệu sẽ bị in đen trắng, photo, gửi qua email, chiếu lên màn hình họp — kiểm bản in thang xám còn đọc được và dung lượng file hợp lý.
- Tính cách thường cần: tin cậy, minh bạch, quy mô, bền vững. "Sang trọng" kiểu bất động sản nhà ở (vàng kim, chữ uốn lượn) thường lạc giọng.

#### 8. Tài liệu song ngữ Việt–Anh (hoặc thêm Trung, Hàn, Nhật)

- Chọn **một ngôn ngữ chính** cho mỗi ấn phẩm; ngôn ngữ phụ phân biệt bằng một cách nhất quán (cỡ nhỏ hơn, độ đậm nhẹ hơn, màu phụ, hoặc nghiêng) — không dùng hai cách một lúc.
- Vị trí tương đối giữa hai ngôn ngữ giữ nguyên qua mọi trang (Việt trên – Anh dưới, hoặc cột trái – cột phải).
- Tiếng Việt cần giãn dòng rộng hơn tiếng Anh vì dấu; cùng một khung, bản Việt và bản Anh dài ngắn khác nhau — bố cục phải chịu được cả hai.
- Font phải đủ chữ cho mọi ngôn ngữ dùng; chữ Trung, Hàn, Nhật cần font riêng và người đọc được kiểm.
- Tên riêng, địa danh, đơn vị đo, cách viết số (1.000 và 1,000) thống nhất theo từng ngôn ngữ.
- Quá nhiều chữ vì nhân đôi: cân nhắc tách hai bản riêng thay vì chồng hai thứ tiếng trên một trang.

#### 9. Nhiều phương án, hoặc nhiều kích thước của cùng một thiết kế

- Nhiều phương án: dùng chế độ So sánh; chấm cùng một bảng, cùng tiêu chí; chọn một.
- Một thiết kế nhiều kích thước (vuông, dọc, ngang, banner mảnh): kiểm thứ bậc thông tin còn giữ ở bản nhỏ nhất và bản hẹp nhất; logo và thông tin chính không bị co tới mức mất đọc; bản nhỏ được phép bỏ bớt thông tin phụ.

#### 10. Người dùng là designer tự xin góp ý

Giữ nguyên khung nhưng nói bằng thuật ngữ nghề (lưới, leading, tracking, phân cấp), đưa thông số cụ thể hơn, và vẫn hỏi brief: không có mục tiêu thì mọi góp ý chỉ là khẩu vị.


---

## [design-review-vn] references/ung-dung-in-an-online.md

### Tính ứng dụng: in ấn, online, bao bì

#### In ấn (offline)

**Vì sao sai màu:** màn hình mỗi máy hiển thị khác nhau (ngả xanh, ngả vàng, rực); mực, máy in, giấy, điều kiện in, tay nghề xử lý file của nhà in khác nhau. Ngay cả khi dùng đúng thông số vẫn có sai số.

**Ba việc để giảm rủi ro:**
1. Quản lý mã màu nhận diện chính xác trên mọi file thiết kế (CMYK cho in, RGB cho màn hình, HEX cho web; nếu có thì Pantone).
2. Lưu lại các bản in cũ chất lượng tốt làm mẫu so; gửi mẫu cho agency hoặc nhà in để chỉnh.
3. Chọn nhà in tin cậy, có quy trình: in thử → duyệt màu tại xưởng (có mặt người phụ trách thiết kế) → ký duyệt → in hàng loạt. Không đến được thì gửi mẫu chuẩn cho nhà in.

**Không dùng hệ màu sai nền tảng:** file in để RGB hoặc file web để CMYK đều lệch màu. Màu đặc biệt (quá rực, quá lạ) càng phải in thử trước khi in số lượng.

**Font khi gửi in:** gửi kèm font hoặc chuyển chữ thành outline (đường viền) để nhà in không thay font. Gửi tài liệu văn phòng cho người khác thì xuất PDF.

**Kích thước, hình dáng, chất liệu cũng là thông điệp:**
- Kích thước quyết định lượng thông tin và giá thành, nhưng kích thước lạ hoặc gia công đặc biệt làm ấn phẩm nổi bật (ví dụ name card hẹp ~3,5×9 cm giấy tái chế cho doanh nghiệp môi trường, thay vì chuẩn 5,5×9 cm).
- Tiện lợi: voucher, thẻ thành viên nên cỡ name card để bỏ ví; thay vì dùng khổ to để thể hiện giá trị, dùng giấy và gia công tốt.
- Chất liệu nâng tầm thiết kế giản dị. Gợi ý:
  - Hiện đại, công nghệ → giấy bóng (Couche), phản chiếu ánh sáng.
  - Truyền thống, gần gũi → giấy thô (Offset), giấy sần/nhám.
  - Vintage, retro → giấy tái chế, giấy Kraft.
  - Giấy thô, tái chế, Kraft in màu kém tươi hơn Couche: thiết kế nhiều màu sặc sỡ phải cân nhắc.

**Logo trên chất liệu đặc biệt (gỗ, kính, kim loại, vải):** khắc chìm/nổi cần logo đủ lớn và vùng an toàn đủ rộng; logo càng chi tiết càng phải lớn. Chọn bản âm, dương hoặc đơn sắc theo chất liệu (khắc gỗ nên đơn sắc để tôn đường nét và chất mộc).

#### Online

- **Đơn giản thắng:** môi trường lướt nhanh; một hình ấn tượng + một câu copy khó quên là đủ cho poster online. Ấn phẩm online không cần đủ thông tin, chỉ cần là khởi đầu đủ hấp dẫn để khách tìm hiểu tiếp.
- **Hiển thị đa thiết bị:** kiểm tra ít nhất trên máy tính và điện thoại màn hình nhỏ trước khi đăng. Bài học thực tế: infographic đăng 20h30 (giờ mọi người lướt bằng điện thoại) bị phàn nàn vì chữ quá nhỏ không đọc được.
- **Màu trên màn hình:** kiểm tra màu hiển thị không lệch quá xa màu nhận diện.
- **Đúng kích thước, tỉ lệ, độ phân giải** từng vị trí; nói rõ cho designer.

#### Bao bì

Số liệu tham khảo do TUPN tổng hợp (nên kiểm chứng trước khi trích dẫn cho khách): khoảng 60% người tiêu dùng quyết định mua tại điểm bán mà không chuẩn bị trước và khoảng 70% chọn sản phẩm vì bao bì.

1. **Phân cấp nhiều mặt:** bao bì có nhiều mặt nên thông tin phân bổ theo không gian. Mặt chính: tên nhãn hiệu + loại sản phẩm + một hình nổi bật + vài thông tin đặc tính ngắn. Mặt phụ: thành phần, định lượng, hướng dẫn… cần gọn, căn gióng chặt.
2. **Điều cấm kỵ:** để khách hiểu nhầm loại sản phẩm (ví dụ nước rửa bát trông như nước ép trái cây).
3. **Đồng bộ dòng sản phẩm:** giữ bố cục, font, họa tiết, phong cách hình; chỉ đổi màu hoặc hình theo hương vị. Khách cầm sản phẩm mới vẫn thấy quen và giữ niềm tin.
4. **Trên kệ:** màu đặc trưng, hình nổi bật, họa tiết nhận diện giúp khách nhận ra từ xa; bao bì mờ nhạt là cơ hội cho đối thủ.

#### Trước khi gửi in — soát file (bổ sung thực hành phổ biến)

- Hệ màu CMYK; ảnh đủ độ phân giải ở kích thước in thật (in cầm tay thường cần khoảng 300 dpi; khổ lớn xem từ xa thấp hơn được — hỏi nhà in).
- Có vùng tràn lề (bleed, thường 2–3 mm mỗi cạnh — theo yêu cầu nhà in) và chữ, logo cách mép cắt một khoảng an toàn.
- Chữ đã outline hoặc kèm font; chữ đen nhỏ in bằng một màu đen (K), không pha bốn màu.
- Màu nhận diện đúng mã; có mẫu in chuẩn để so.
- Đã soát chính tả, số liệu, ngày giờ, liên hệ, mã QR trên bản xuất cuối (không phải bản thiết kế trước đó).

Agent chỉ có ảnh xem trước thì không kiểm được các mục kỹ thuật này: đưa checklist cho người dùng tự hỏi designer hoặc nhà in.

#### Kích thước phổ biến (mốc tham khảo — luôn kiểm tra lại thông số hiện hành của từng nền tảng)

| Ấn phẩm | Kích thước |
|---|---|
| Ảnh bìa Facebook (fanpage) | hiển thị khoảng 851 × 315 px trên máy tính, 640 × 360 px trên điện thoại: hai tỉ lệ khác nhau nên chữ, logo đặt ở vùng giữa |
| Tờ rơi (A5) | 14,8 × 21 cm |
| Brochure gấp 3 (mở ra) | 30 × 20 cm |
| Poster A0 / A1 / A2 | 84,1 × 118,9 / 59,4 × 84,1 / 42 × 59,4 cm |
| Standee | 60 × 160, 80 × 180, 80 × 200 cm |
| Name card tiêu chuẩn | 5,5 × 9 cm |

Thông số mạng xã hội thay đổi thường xuyên; nếu có công cụ tìm kiếm, tra lại trước khi đưa cho designer.


---

## [design-review-vn] references/vi-du-tham-dinh.md

### Ví dụ thẩm định mẫu

Các tình huống dưới đây là bài tập mẫu của bộ skill TUPN (thương hiệu giả định), dùng để làm mẫu cách lập luận. Dùng chúng làm chuẩn cho độ cụ thể của nhận xét.

#### Ví dụ 1 — Bộ ấn phẩm của thương hiệu đồ chơi trẻ em A

**Guideline có sẵn:** logo chữ B bo tròn màu vàng mù tạt; font tiêu đề không chân bo tròn, đậm, in hoa; font nội dung không chân trung tính; logo chỉ được đặt trên 4 nền quy chuẩn (vàng, tím, cam, đen).

**Name card — lỗi tìm thấy**
1. Mảng vàng lớn ở mặt sau không có ý đồ → lãng phí diện tích.
2. Logo, tên, chức danh đặt quá sát → chật, tranh chấp; cần thêm khoảng trống.
3. Tên nhân sự dùng sai font quy chuẩn.
4. Mảng màu cắt chéo tạo cảm giác cứng, không hợp tinh thần trẻ em (cần gần gũi, dễ thương).

**Poster khai trương — lỗi**
1. Logo đen đặt trên nền ảnh → sai quy chuẩn nền của logo.
2. Ảnh bên trong tranh chấp với khung bao ngoài; khung ảnh quá hẹp.
3. Cụm thông tin không căn gióng → lệch.
4. Website không liên kết với thành phần nào → lạc lõng.

**Poster khuyến mãi — lỗi**
1. Logo trắng trên nền ảnh → sai quy chuẩn.
2. Mảng vàng cắt chéo cứng nhắc (lặp lại lỗi tinh thần).
3. "30%" và website màu trắng trên nền vàng → hai màu sáng, chữ chìm khi thu nhỏ.

**Bài học:** soi guideline trước (logo/nền, font), rồi bố cục (khoảng trống, căn gióng), rồi tinh thần (phong cách có hợp đối tượng không), rồi tương phản màu.

#### Ví dụ 2 — Chọn bảng màu cho thương hiệu rau củ sơ chế đóng hộp

**Bối cảnh:** rau củ organic, sơ chế và đóng hộp theo công nghệ Anh; khách hàng nam thành thị thu nhập cao; muốn thể hiện: thiên nhiên, tốt cho sức khỏe, hiện đại, tiện dụng.

**Lập luận chọn màu:** kết hợp *màu theo nguyên liệu* và *màu theo tính cách*:
- Từ khóa "rau củ quả" → xanh lá, cam, đỏ, tím.
- "Anh Quốc" → đỏ đô, xanh navy (màu quốc kỳ).
- "Nam tính" → các tông tối, đậm (navy, nâu, than).
- "Tốt cho sức khỏe" → tông sáng, mát (kem, xanh non, xanh trời).
- Cân bằng: thương hiệu sạch, tự nhiên nên tông tối chỉ dùng tỉ lệ vừa phải (nền hoặc điểm), không phủ toàn bộ.

**Thẩm định 4 poster theo bảng màu đã chọn:** poster lỗi là poster có chữ đen "Grand Opening" trên nền nâu đậm (hai màu tối → chìm) và điểm nhấn "Gift given" màu cam trên nền xanh lá non (hai màu sáng → không nổi). Sửa: đổi chữ chính sang màu sáng tương phản, đặt điểm nhấn trên nền tối.

#### Ví dụ 3 — Chọn font tiêu đề cho poster phim

- Phim tâm lý kinh dị về vũ công ba lê: font không chân, nét dày, vuốt nhọn ở đầu và chân chữ → gợi giằng xé, kịch tính. Font viết tay mềm hoặc serif cổ điển sẽ sai tinh thần.
- Phim phiêu lưu, hành trình của hai đứa trẻ: font viết tay bo tròn → thoải mái, tự do.

**Bài học:** đọc nội dung/tinh thần trước, rồi mới chọn nhóm font; tạo hình (nhọn/tròn, dày/mảnh) quan trọng như nhóm font.

#### Ví dụ 4 — Chọn hình cho poster máy giặt, concept "gia đình, ấm áp, yêu thương"

Câu hỏi gợi ý hình dung trước khi xem ảnh: đen trắng hay màu? người hay vật? mấy người? tư thế? bối cảnh? phong cách?

Lựa chọn hợp lý: ảnh người mẹ và con (người dùng chính là phụ nữ), tập trung vào cảm xúc nhân vật hơn không gian/đồ vật, phủ tông ấm. Thông điệp: niềm vui và sự tiện lợi khi chăm con nhờ sản phẩm.

#### Ví dụ 5 — Kiểm đồng bộ qua 3 ấn phẩm (poster, standee, banner online)

Điểm đồng bộ cần tìm và đánh dấu:
- Logo: cùng một phiên bản, luôn góc trên trái.
- Chữ: font tiêu đề có chân mang tính nhận diện + font nội dung không chân.
- Hình: ảnh chính đen trắng; ảnh phụ theo cùng bố cục; luôn có một ảnh đơn sắc màu nhận diện.
- Họa tiết: đường line màu vàng đất tách từ logo; đường line cùng màu ngăn tiêu đề và nội dung.

#### Ví dụ 6 — Chọn ảnh đại diện và ảnh bìa fanpage cho khách sạn B theo guideline

Guideline: logo chữ + biểu tượng, đặt trên cùng chính giữa; font tiêu đề có chân kiểu chữ khắc cổ điển, font nội dung không chân của hệ thống; màu nhận diện đỏ rượu (#7B2D3B, RGB 123/45/59, kèm mã CMYK đã in thử); họa tiết đường line lấy từ biểu tượng logo; ảnh luôn có điểm nhấn đỏ.

Loại trừ phương án:
- Ảnh đại diện chỉ có chữ → mất biểu tượng, giảm nhận diện; ảnh có logo nhưng sai font → loại.
- Cover thiếu họa tiết, sai font, hoặc logo không ở chính giữa trên → loại.
- Ảnh có nơ xanh không tiệp màu nhận diện, chữ sai font, logo sai vị trí, thiếu họa tiết → loại.

**Bài học:** nhiều phương án đều "đẹp", nhưng chỉ phương án đúng quy chuẩn mới được duyệt. Thẩm định = đẹp × đúng.

#### Ví dụ 7 — Báo cáo mẫu điền đủ: bìa brochure song ngữ của một khu công nghiệp

Ví dụ này dùng một thương hiệu giả định để làm mẫu cho độ dài, giọng và độ cụ thể của một báo cáo hoàn chỉnh, và cho cách đổi trọng số khi người xem là khách B2B.

**Đầu vào:** ảnh xem trước bìa brochure A4 dọc của "KCN Mẫu" gửi nhà đầu tư nước ngoài; có brief một dòng "giới thiệu dự án, mời khảo sát"; có mã màu nhận diện (xanh navy, cam nhấn), chưa có guideline.

```
**Chế độ:** Thẩm định — bìa brochure A4 in, song ngữ Việt–Anh, gửi nhà đầu tư
**Giả định:** người đọc chính là nhà đầu tư nước ngoài nên tiếng Anh là ngôn ngữ chính; chưa có guideline nên chỉ xét nhất quán nội tại.
**Kết luận:** Duyệt sau khi sửa lỗi Nặng — ý tưởng và ảnh dùng được, nhưng thông tin quyết định (vị trí, quy mô) đang chìm và có lỗi dấu tiếng Việt.
**Ấn tượng 5 giây:** quy mô lớn, hiện đại nhưng chưa biết ở đâu, bao nhiêu héc-ta — mắt đi: ảnh flycam → logo chủ đầu tư → tên dự án (mong muốn: tên dự án → vị trí và quy mô → lời mời khảo sát).

| Nhóm | Điểm | Nhận xét |
|---|---|---|
| Phân cấp & dẫn dắt | 2/5 | Tên dự án nhỏ hơn logo chủ đầu tư; dòng vị trí và diện tích cùng cỡ với địa chỉ website. |
| Khoảng trống | 3/5 | Nửa trên thoáng; chân trang dồn bốn logo, hotline, website, mã QR sát nhau. |
| Căn gióng | 3/5 | Khối tiếng Việt căn trái, khối tiếng Anh căn giữa — hai trục trên một bìa. |
| Tính cách font | 4/5 | Không chân, nét dày vừa: hợp tính tin cậy, quy mô. |
| Phối font | 3/5 | Tiêu đề tiếng Việt có chữ "Ệ", "Ẫ" lệch kiểu so với phần còn lại: font tiêu đề thiếu chữ Việt. |
| Màu sắc | 4/5 | Navy chủ đạo, cam nhấn đúng vai; chữ cam trên ảnh trời sáng hơi chìm. |
| Hình ảnh | 4/5 | Ảnh flycam thật, đủ nét; thiếu ghi chú nếu có phần phối cảnh ghép. |
| Nhận diện & đồng bộ | 3/5 | Logo dự án và logo chủ đầu tư chưa có thứ bậc; chưa có guideline để đối chiếu. |
| Tính ứng dụng | 3/5 | Chữ thông tin ước chừng dưới 8 pt, khó đọc khi in đen trắng hoặc photo. |

**Cần sửa trước (tối đa 3)**
1. [Nặng] Chữ "Ệ", "Ẫ" trong tiêu đề tiếng Việt lệch kiểu — trông cẩu thả ngay trên bìa gửi nhà đầu tư — sửa: đổi font tiêu đề sang font đủ chữ Việt cùng tính cách, kiểm lại toàn bộ chữ có dấu.
2. [Nặng] Vị trí và quy mô (thông tin nhà đầu tư cần đầu tiên) đang cùng cấp với website — sửa: gom thành một dòng số liệu ngay dưới tên dự án ("… ha · cách cảng … km · cách cao tốc … km"), cỡ khoảng một nửa tên dự án, đậm.
3. [Vừa] Hai trục căn và hai ngôn ngữ ngang cấp — sửa: tiếng Anh làm chính, tiếng Việt cỡ nhỏ hơn một bậc đặt ngay dưới, cùng căn trái theo mép logo dự án.

**Lỗi khác:** [Vừa] chân trang chật — tách logo đối tác thành một hàng riêng, cùng chiều cao quang học, có vùng an toàn. [Vừa] tên dự án nên lớn hơn logo chủ đầu tư. [Nhẹ] chữ cam trên trời sáng — thêm dải phủ tối nhẹ hoặc chuyển chữ xuống vùng ảnh tối.
**Giữ lại:** ảnh flycam và mảng navy phía dưới tạo cảm giác quy mô, đáng tin — đừng thay bằng ảnh stock.
**Câu hỏi cho marketer:** số liệu diện tích và khoảng cách đã là bản cập nhật mới nhất chưa? Bốn logo ở chân trang đã được các bên đồng ý cho dùng chưa? Ảnh là ảnh thực tế hay có ghép phối cảnh?
**Chưa kiểm được:** màu in thực tế; cỡ chữ chính xác (ảnh xem trước); mã QR có quét được không; chính tả phần chữ nhỏ ở chân trang (không đọc rõ).
```

**Bài học:** với khách B2B, thông tin để ra quyết định (ở đâu, lớn cỡ nào, liên hệ ai) phải thắng hình ảnh; lỗi dấu tiếng Việt và số liệu là lỗi Nặng dù bố cục đẹp; phần không nhìn rõ thì ghi vào "Chưa kiểm được" thay vì đoán.


---

## [brand-identity-system-vn] SKILL.md

### Hệ thống nhận diện thương hiệu

Thương hiệu là thứ vô hình được thể hiện bằng những thứ nhìn thấy được. Hệ thống nhận diện (HTND) là tập hợp các yếu tố nhìn thấy và cảm thấy được chuẩn hóa để khách nhận ra và phân biệt thương hiệu. Mỗi lần khách nhìn thấy thương hiệu ở một điểm chạm là một cơ hội để được nhớ — hoặc bị nhớ sai. Skill này giúp agent: rà soát một HTND đang có, dựng khung quy chuẩn cho HTND mới, và trả lời các tình huống ứng dụng linh hoạt. Thuộc bộ skill Thiết kế & Nhận diện thương hiệu TUPN; phần thực hành logo Việt có tham khảo vnlogos (MIT).

#### Mô hình cốt lõi

- **Tảng băng:** phần nổi là các điểm chạm (thấy, cảm được); phần chìm là chiến lược, tính cách, sứ mệnh. Phần nổi không đứng được nếu không nối với phần chìm. Yêu cầu quan trọng nhất là **đồng nhất**.
- **Lý tính + cảm tính:** lợi ích lý tính (ngon, rẻ, "không sợ nóng") là đường nhanh nhất đến khách ở thị trường đang phát triển; lợi ích cảm tính (sang trọng, tin cậy, hạnh phúc) giữ quan hệ lâu dài.
- **Cơ chế nhớ:** yếu tố nhận diện vào trí nhớ tạm thời qua ấn tượng đầu (đẹp, bắt mắt); chỉ chuyển sâu hơn khi **lặp lại nhất quán** và khách bắt đầu cảm một nét tính cách cụ thể (tin cậy, vui nhộn, sành điệu…).
- **6 yếu tố:**
  - *Đặc thù* (ít thay đổi, nhận diện cao, dùng lâu dài): **Logo, Màu sắc, Yếu tố đồ họa/họa tiết**.
  - *Bổ trợ* (linh hoạt theo thông điệp, vẫn có quy chuẩn): **Hình ảnh, Chữ, Bố cục**.
- Ngoài thị giác, nhận diện còn gồm âm thanh, nội thất, linh vật, phong thái nhân viên — bất cứ thứ gì lặp lại đều đặn trước mắt khách.

#### Chọn chế độ

Nói chế độ ở câu đầu.

| Chế độ | Khi nào | Đầu ra |
|---|---|---|
| **Audit** (mặc định khi có ấn phẩm) | gửi nhiều ấn phẩm/điểm chạm, hỏi có đồng bộ không | bảng kiểm 6 yếu tố × điểm chạm, lỗi xếp mức, kế hoạch sửa |
| **Dựng khung** | thương hiệu mới hoặc chưa có quy chuẩn | bảng quyết định cần chốt cho 6 yếu tố + danh mục điểm chạm ưu tiên |
| **Tư vấn tình huống** | "logo đặt đâu", "tài trợ sự kiện dùng logo bản nào", "Tết có đổi logo không" | câu trả lời ngắn có lý do, dẫn quy tắc |
| **Kế hoạch quản trị** | cần quy trình cho đội nội bộ/đối tác | vai trò, quy trình duyệt, kho tài sản, lịch rà soát |
| **Đổi mới nhận diện** | "có nên đổi logo", "rebrand", "chuyển sang bộ nhận diện mới" | đánh giá có nên đổi và đổi tới mức nào + lộ trình chuyển đổi theo đợt |

Người dùng chỉ gửi **một** ấn phẩm và hỏi đẹp/xấu: đó là việc của design-review-vn; ở đây chỉ trả lời câu hỏi về đồng bộ, quy chuẩn và quản trị.

#### Quy trình Audit

1. **Thu thập:** guideline (nếu có), logo các phiên bản, mã màu, font, và mẫu thật ở càng nhiều điểm chạm càng tốt (danh mục trong `references/diem-cham.md`; doanh nghiệp B2B, công nghiệp, dự án xem thêm `references/b2b-cong-nghiep-song-ngu.md`). Hỏi gộp một lượt những gì thiếu; không được trả lời thì làm với cái đang có.
   - Không có guideline: suy ra "quy chuẩn ngầm" từ cách dùng lặp lại nhiều nhất trong các mẫu, ghi rõ là suy ra và nêu độ chắc chắn.
   - Dưới ba mẫu hoặc chỉ một nhóm điểm chạm: vẫn làm, nhưng gọi là "rà soát sơ bộ" và liệt kê điểm chạm cần xin thêm.
   - Chỉ có ảnh chụp màn hình/ảnh điện thoại: không kết luận về sắc độ màu in, chất liệu, kích thước thật — ghi vào "Chưa kiểm được".
2. **Lập bảng** điểm chạm × 6 yếu tố. Mỗi ô: Đúng / Lệch nhẹ / Sai / – (không áp dụng) / ? (không đủ dữ kiện). Mỗi ô khác "Đúng" kèm vài chữ lý do.
3. **Soi từng yếu tố** theo checklist trong `references/audit-checklist.md` (tóm tắt bên dưới).
4. **Xếp mức lỗi** (thang dùng chung cả bộ skill):
   - **Nặng** — vi phạm yếu tố đặc thù (méo logo, sai phiên bản theo nền, sai màu chính, logo dưới cỡ tối thiểu) hoặc sai lệch khiến khách có thể tưởng là thương hiệu khác; chữ Việt lệch font trên ấn phẩm quy chuẩn.
   - **Vừa** — lệch yếu tố bổ trợ ở ấn phẩm quy chuẩn (văn phòng phẩm, website, profile): sai font, bố cục mỗi nơi một kiểu, ảnh khác tinh thần.
   - **Nhẹ** — sai khác nhỏ, ít người nhận ra; sửa khi tái bản.
   - *Linh hoạt có chủ đích* ở ấn phẩm chiến dịch không phải lỗi nếu còn ít nhất một tín hiệu nhận diện mạnh.
5. **Tìm nguyên nhân gốc:** lỗi lặp ở nhiều điểm chạm thường do thiếu quy chuẩn, thiếu file gốc, thiếu người duyệt, hoặc đối tác tự làm — sửa gốc trước khi sửa từng ấn phẩm.
6. **Báo cáo** theo mẫu bên dưới; kế hoạch sửa xếp theo: lỗi Nặng ở điểm chạm nhiều người thấy nhất và rẻ nhất để sửa (số, file mẫu) → điểm chạm tốn kém (biển hiệu, bao bì: sửa khi tái sản xuất) → bổ sung quy chuẩn còn thiếu.

##### Checklist rút gọn

- **Logo:** toàn vẹn (đúng tỉ lệ, không co kéo; trên kích thước tối thiểu; giữ vùng an toàn) — nhất quán (đúng phiên bản theo nền; vị trí quy chuẩn) — thi công (âm/dương/đơn sắc hợp chất liệu) — bảo hộ (đã đăng ký nhãn hiệu? theo dõi nhái? gia hạn 10 năm/lần).
- **Màu:** đúng màu chính ở mọi điểm chạm — đúng thông số theo hệ màu (CMYK in, RGB/HEX màn hình) — tỉ lệ chính/phụ/nhấn (~60/30/10) — màu phụ trợ dùng có kế hoạch — không trùng lẫn đối thủ — hợp văn hóa thị trường.
- **Họa tiết:** đúng vị trí, kích thước, tần suất — hài hòa, không lấn át — hỗ trợ điều hướng thay vì gây nhiễu.
- **Hình ảnh:** đúng thông điệp — nhất quán phong cách (minh họa: cách thể hiện, hiệu ứng, màu; ảnh chụp: chủ đề/tinh thần, bố cục, màu ảnh) — "nháy" màu thương hiệu trong ảnh.
- **Chữ:** đúng typeface chính tại điểm chạm quy chuẩn — đúng vai (tiêu đề/khẩu hiệu/nội dung) — đúng quy cách (cỡ, giãn dòng, giãn chữ, căn) — có font thay thế cho nền tảng không hỗ trợ — chữ Việt đủ dấu, không lệch font, dấu không bị cắt.
- **Bố cục:** phân cấp rõ — vị trí và kích thước logo, tiêu đề, họa tiết nhất quán trong bộ ấn phẩm — template cho ấn phẩm quy chuẩn, bố cục cơ bản linh hoạt cho ấn phẩm chiến dịch.

#### Mẫu báo cáo Audit

```
**Chế độ:** Audit — <thương hiệu>, <số> điểm chạm
**Nguồn quy chuẩn:** <guideline v… / suy ra từ mẫu>

| Điểm chạm | Logo | Màu | Họa tiết | Hình | Chữ | Bố cục |
|---|---|---|---|---|---|---|
| Name card | Đúng | Lệch nhẹ (…) | … | – | Sai (…) | … |

**Nhận định chung:** <một câu: nhìn có ra một thương hiệu không, yếu nhất ở yếu tố nào>
**Lỗi Nặng:** …
**Lỗi Vừa:** …
**Lỗi Nhẹ:** …
**Linh hoạt chấp nhận được:** …
**Nguyên nhân gốc:** <thiếu quy chuẩn gì / thiếu file gì / quy trình duyệt hổng ở đâu>
**Quy chuẩn còn thiếu cần bổ sung:** …
**Kế hoạch sửa:** | Việc | Mức | Phụ trách | Hạn | — xếp theo ưu tiên
**Chưa kiểm được:** <màu in thật, điểm chạm chưa có mẫu, tình trạng nhãn hiệu…>
```

#### Quy trình Dựng khung

Dùng khi thương hiệu mới hoặc chưa có quy chuẩn. Mục tiêu là một **bảng quyết định** để chủ thương hiệu chốt, không phải bản thiết kế.

1. **Phần chìm trước:** định vị một câu, khách hàng, 3–5 tính từ tính cách (kèm "là / không là"), lợi ích lý tính và cảm tính. Thiếu thì hỏi; không có thì đề xuất giả định và ghi rõ.
2. **Chọn mức quy chuẩn:** tối thiểu là logo, màu, chữ; thêm họa tiết, hình ảnh, bố cục theo nhu cầu và số lượng ấn phẩm (`references/ung-dung-linh-hoat.md`).
3. **Lập bảng quyết định** cho từng yếu tố: cần chốt gì — phương án đề xuất — lý do nối với tính cách — ai quyết.
4. **Chọn điểm chạm ưu tiên** theo nơi khách gặp thương hiệu nhiều nhất (`references/diem-cham.md`), chia đợt 1 (bắt buộc khi ra mắt) và đợt 2.
5. **Chỉ bước tiếp theo:** vẽ logo → logo-design-vn; viết tài liệu quy chuẩn → brand-guideline-vn.

```
**Chế độ:** Dựng khung — <thương hiệu>
**Phần chìm:** định vị … | khách … | tính cách: … (là/không là)
| Yếu tố | Cần chốt | Đề xuất | Lý do | Trạng thái |
|---|---|---|---|---|
| Logo | dạng logo, các phiên bản, cỡ tối thiểu | … | … | cần quyết |
| Màu | màu chính, bổ trợ, tỉ lệ, mã theo hệ | … | … | |
| Chữ | typeface chính, font thay thế (đủ dấu Việt) | … | … | |
| Họa tiết / Hình ảnh / Bố cục | có quy chuẩn không, mức nào | … | … | |
**Điểm chạm đợt 1:** … **Đợt 2:** …
**Giả định đã dùng:** … **Bước tiếp theo:** …
```

#### Kế hoạch quản trị và Đổi mới nhận diện

Chi tiết, mẫu bảng và checklist ở `references/quan-tri-va-chuyen-doi.md`. Tóm tắt:
- **Quản trị:** một đầu mối chịu trách nhiệm; kho file gốc duy nhất; quy trình duyệt trước in/đăng theo mức rủi ro của ấn phẩm; bộ mẫu dùng sẵn cho người không phải designer; phổ biến quy chuẩn cho nội bộ và đối tác; rà soát định kỳ.
- **Đổi mới:** trước hết xác định vấn đề thật (lỗi thời, tái định vị, mở rộng/đổi tên, sáp nhập); chọn mức nhẹ nhất giải quyết được vấn đề (làm tươi → tiến hóa → thay mới); giữ lại tài sản khách đã nhớ; kiểm kê điểm chạm rồi chuyển theo đợt, có thời gian song hành và ngày khai tử bản cũ.

#### Ứng dụng linh hoạt (tóm tắt — chi tiết ở `references/ung-dung-linh-hoat.md`)

- **Văn phòng phẩm** là nơi áp dụng đầy đủ và chặt nhất (nhấn vào thông tin, chuyên nghiệp, niềm tin).
- **Chỉ dùng logo** khi: tổ chức phi lợi nhuận mỗi chiến dịch một màu/font; tài trợ (chọn bản âm/dương/đơn sắc theo nền của chương trình để nổi giữa nhiều logo); thương hiệu mẹ đa nhánh ký tên trên sản phẩm con.
- **Logo rút gọn** (bỏ chữ, giữ biểu tượng) chỉ khi biểu tượng đã quen thuộc qua thời gian dài.
- **Không cần logo** khi các yếu tố khác đủ mạnh (màu, đường cong, họa tiết, font) hoặc sản phẩm trên ảnh đã mang logo; họa tiết tách từ logo + font nhận diện vẫn đủ để nhận ra.
- **Kết hợp linh hoạt:** tối thiểu quy chuẩn logo, màu, chữ; tài chính ngân hàng nên tuân thủ chặt; TVC có thể nhắc thương hiệu bằng trang phục màu nhận diện hoặc tông màu phim; viral nên lồng thương hiệu qua hình ảnh sản phẩm thay vì logo.
- **Thay áo ngắn hạn** (Tết, Giáng sinh, sinh nhật thương hiệu): thêm biểu tượng, texture, màu lễ hội kết hợp màu/họa tiết nhận diện — giữ dấu ấn cốt lõi.
- **Đồng thương hiệu, nhiều logo trên một ấn phẩm:** xác định ai là chính; các logo ngang hàng cân theo kích thước quang học, cách nhau ít nhất một vùng an toàn; dùng bản đơn sắc khi dải logo quá nhiều màu.
- **Đổi logo thật sự** chỉ khi: lỗi thời (khác với kinh điển), mở rộng/đổi tên dòng sản phẩm, sáp nhập (giữ yếu tố quen thuộc của bên cũ). Cần lộ trình chuyển đổi để khách quen dần (`references/quan-tri-va-chuyen-doi.md`).

#### Nguyên tắc khi tư vấn

- Luôn trả lời "nên/không nên" kèm lý do quy về nhận diện và thông điệp.
- Phân biệt ấn phẩm **quy chuẩn** (tuân thủ chặt) với ấn phẩm **chiến dịch** (linh hoạt có kiểm soát).
- Không ép áp dụng mọi yếu tố mọi lúc: nhồi nhét làm hạn chế sáng tạo.
- Mọi quyết định về logo phải dựa trên vấn đề thực tế thương hiệu gặp phải.
- Khi nói về đăng ký nhãn hiệu: thông tin tham khảo, không phải tư vấn pháp lý; gợi ý tra cứu tại Cục Sở hữu trí tuệ (ipvietnam.gov.vn) và luật sư.

#### Tài liệu kèm theo

| Việc | Đọc |
|---|---|
| Nền tảng: thương hiệu, lý tính/cảm tính, cơ chế nhớ, quản trị theo loại doanh nghiệp | `references/nen-tang.md` |
| Yếu tố đặc thù: logo, màu, họa tiết — kiến thức và bí kíp quản trị | `references/yeu-to-dac-thu.md` |
| Yếu tố bổ trợ: hình ảnh, chữ, bố cục — kiến thức và bí kíp quản trị | `references/yeu-to-bo-tro.md` |
| Ứng dụng linh hoạt các yếu tố | `references/ung-dung-linh-hoat.md` |
| Danh mục điểm chạm | `references/diem-cham.md` |
| Checklist audit chi tiết + bài tập mẫu | `references/audit-checklist.md` |
| Kế hoạch quản trị (vai trò, quy trình duyệt, kho tài sản) và lộ trình đổi mới nhận diện | `references/quan-tri-va-chuyen-doi.md` |
| Thương hiệu B2B, công nghiệp, dự án; tài liệu song ngữ; nhiều logo đối tác | `references/b2b-cong-nghiep-song-ngu.md` |

---
Thuộc bộ TUPN. Việc trải nhiều mảng (ví dụ logo + guideline + kiểm ấn phẩm, hoặc làm thương hiệu trọn gói) thì dùng skill điều phối `tupn` (gõ `/tupn`).

Bộ skill TUPN — tác giả Phạm Ngọc Tú (SĐT/Zalo 0915451313 · led14900@gmail.com).


---

## [brand-identity-system-vn] references/audit-checklist.md

### Checklist audit hệ thống nhận diện

Mỗi dòng không đạt ghi kèm: điểm chạm nào, mức (Nặng / Vừa / Nhẹ — định nghĩa trong SKILL.md), và bằng chứng (mô tả vị trí hoặc số trang). Dòng không đủ dữ kiện để kiểm ghi "?" và đưa vào mục "Chưa kiểm được", không đánh dấu đạt.

#### 0. Hồ sơ đầu vào
- [ ] Guideline (phiên bản, năm) — hoặc ghi "không có, suy ra từ mẫu"
- [ ] File logo gốc dạng vector và các phiên bản
- [ ] Mã màu chính/bổ trợ theo từng hệ màu
- [ ] Font chính, phụ, thay thế; giấy phép font
- [ ] Mẫu thật ở tối thiểu 5 điểm chạm thuộc ít nhất 3 nhóm (văn phòng, in, số, không gian, bao bì)
- [ ] Định vị, tính cách thương hiệu (3–5 tính từ), khách hàng mục tiêu

#### 1. Logo
- [ ] Tỉ lệ giữ nguyên, không co kéo
- [ ] Không nhỏ hơn kích thước tối thiểu (từng bố cục, in/số)
- [ ] Vùng an toàn không bị xâm phạm
- [ ] Đúng phiên bản theo nền (màu/đơn sắc/âm bản); tương phản đủ trên nền ảnh
- [ ] Vị trí nhất quán trong cùng loại ấn phẩm
- [ ] Không thêm hiệu ứng (bóng, viền, xoay), không đổi màu ngoài bảng, không tách ghép lại
- [ ] Favicon/app icon dùng bản đơn giản hóa
- [ ] Thi công trên chất liệu đặc biệt đúng bản âm/dương/đơn sắc
- [ ] Tình trạng bảo hộ nhãn hiệu (đã đăng ký? thời hạn?) — ghi "chưa kiểm" nếu không có dữ liệu

#### 2. Màu sắc
- [ ] Màu chính xuất hiện ở mọi điểm chạm
- [ ] Mã màu đúng hệ (in CMYK, màn hình RGB/HEX)
- [ ] Bản in thực tế không lệch quá mức chấp nhận (so với mẫu chuẩn)
- [ ] Tỉ lệ chính/phụ/nhấn hợp lý; màu chính dùng cho thông tin quan trọng
- [ ] Màu phụ trợ dùng có kế hoạch, không tràn lan
- [ ] Không lẫn với đối thủ trực tiếp (đặt cạnh nhau để so)
- [ ] Hợp văn hóa thị trường mục tiêu

#### 3. Họa tiết/đồ họa
- [ ] Có nguồn gốc từ logo hoặc tương đồng logo
- [ ] Đúng vị trí, kích thước, tần suất
- [ ] Không lấn át, không gây nhiễu đọc
- [ ] Dùng để phân vùng/điều hướng

#### 4. Hình ảnh
- [ ] Đúng thông điệp từng ấn phẩm
- [ ] Minh họa: cùng cách thể hiện, hiệu ứng, bảng màu
- [ ] Ảnh chụp: cùng tinh thần, bố cục, tông màu; bộ ảnh cùng điều kiện chụp
- [ ] Có "nháy" màu thương hiệu
- [ ] Chất lượng (độ phân giải, ánh sáng) đủ cho kích thước dùng

#### 5. Chữ
- [ ] Typeface chính ở ấn phẩm quy chuẩn
- [ ] Đúng vai tiêu đề/khẩu hiệu/nội dung
- [ ] Quy cách cỡ chữ theo tỉ lệ, giãn dòng, giãn chữ, căn lề nhất quán
- [ ] Có và dùng đúng font thay thế cho PowerPoint, email, web
- [ ] Hỗ trợ đầy đủ dấu tiếng Việt (không có chữ bị lệch font, không ô vuông)
- [ ] Dấu không bị cắt hoặc chạm dòng khác ở tiêu đề in hoa, nút bấm, biển hiệu; giãn dòng đủ cho chữ có dấu chồng
- [ ] Tài liệu song ngữ: thứ bậc hai ngôn ngữ nhất quán; tên thương hiệu viết thống nhất ở từng ngôn ngữ

#### 6. Bố cục
- [ ] Phân cấp rõ, có điểm neo chính
- [ ] Logo, tiêu đề, họa tiết nhất quán vị trí trong bộ ấn phẩm
- [ ] Có template cho ấn phẩm quy chuẩn
- [ ] Ấn phẩm chiến dịch phá template có chủ đích và còn tín hiệu nhận diện

#### 7. Quản trị
- [ ] Có người/bộ phận chịu trách nhiệm duyệt nhận diện
- [ ] Nhân sự nội bộ và đối tác được phổ biến guideline
- [ ] Có quy trình duyệt trước in/đăng
- [ ] Có lịch đánh giá định kỳ (ví dụ 6–12 tháng) hiệu quả nhận diện
- [ ] Có một kho file gốc duy nhất (logo vector, mã màu, font kèm giấy phép, mẫu dùng sẵn); file cũ đã tách riêng
- [ ] Ấn phẩm do chi nhánh, đại lý, đối tác tự làm có qua duyệt

Doanh nghiệp B2B, công nghiệp, dự án: dùng thêm checklist trong `b2b-cong-nghiep-song-ngu.md`.

#### Bài tập mẫu để tự kiểm tra

**Bài 1 — Tìm điểm đồng bộ:** cho 3 ấn phẩm (poster, standee, banner online) của trường đại học C (giả định). Đáp án mong đợi: logo cùng phiên bản, luôn góc trên trái; font tiêu đề serif nhận diện, font nội dung sans; ảnh chính đen trắng; ảnh phụ theo bố cục cố định, có một ảnh đơn sắc màu nhận diện; đường line vàng đất tách từ logo; đường line cùng màu ngăn tiêu đề và nội dung.

**Bài 2 — Dựng fanpage theo guideline của khách sạn B:** logo chữ + biểu tượng đặt trên cùng chính giữa; font có chân cổ điển cho tiêu đề, font không chân hệ thống cho nội dung; đỏ rượu #7B2D3B; họa tiết đường line từ biểu tượng; ảnh luôn có điểm nhấn đỏ. Loại các phương án thiếu biểu tượng, sai font, sai vị trí logo, thiếu họa tiết, có chi tiết màu không tiệp (nơ xanh).

**Bài 3 — Tự audit thương hiệu của mình:** liệt kê yếu tố nhận diện đang có (logo, màu, font, họa tiết, hình ảnh, bố cục), thẩm định từng điểm chạm đang dùng, rồi lập kế hoạch quản trị sơ bộ: vấn đề → việc cần làm → người phụ trách → thời hạn.

#### Mẫu kế hoạch quản trị sơ bộ

| Vấn đề phát hiện | Mức | Việc cần làm | Phụ trách | Hạn |
|---|---|---|---|---|
| Logo bị kéo giãn trên biển hiệu chi nhánh | Nặng | thay biển, gửi file đúng tỉ lệ + kích thước tối thiểu | Marketing + chi nhánh | |
| 3 sắc đỏ khác nhau trên in ấn | Nặng | chốt mã CMYK/Pantone, in thử, lưu mẫu chuẩn | Thiết kế + nhà in | |
| Tiêu đề tiếng Việt lệch font trên website | Nặng | đổi sang font đủ chữ Việt, khai báo font dự phòng | Web | |
| Slide nội bộ dùng font hệ thống lung tung | Vừa | phát hành template + font thay thế | Brand | |
| Chưa có quy định ảnh | Vừa | viết quy chuẩn ảnh (tinh thần, bố cục, màu) | Brand + nhiếp ảnh | |
| Chữ ký email mỗi người một kiểu | Nhẹ | phát mẫu chữ ký, hướng dẫn cài | Brand + hành chính | |


---

## [brand-identity-system-vn] references/b2b-cong-nghiep-song-ngu.md

### Nhận diện cho thương hiệu B2B, công nghiệp, dự án — và tài liệu song ngữ

Các file khác trong skill lấy ví dụ chủ yếu từ hàng tiêu dùng. File này dành cho doanh nghiệp bán cho doanh nghiệp: khu/cụm công nghiệp, bất động sản công nghiệp, xây dựng, sản xuất, logistics, phần mềm doanh nghiệp, dịch vụ tư vấn. Sáu yếu tố nhận diện và nguyên tắc quy chuẩn/linh hoạt giữ nguyên; khác ở điểm chạm, người xem và trọng số.

#### Khác gì so với hàng tiêu dùng

- **Người xem** là người ra quyết định và người thẩm định (nhà đầu tư, ban giám đốc, mua hàng, pháp chế, đối tác môi giới). Họ đọc kỹ, so sánh, chuyển tiếp nội bộ, in ra để họp.
- **Chu kỳ dài, nhiều lần chạm:** email → hồ sơ năng lực → buổi thuyết trình → khảo sát thực địa → hợp đồng. Mỗi bước lệch nhận diện một chút là mất điểm tin cậy. Đây là nơi quy tắc "văn phòng phẩm áp dụng chặt nhất" của sách phát huy rõ nhất.
- **Lợi ích lý tính đi trước** (vị trí, hạ tầng, pháp lý, năng lực, giá), cảm tính là **tin cậy, minh bạch, quy mô, bền vững**.
- **Tài liệu sống lâu** (hồ sơ năng lực, brochure dự án dùng cả năm): sai một lần, sai rất lâu.
- **Nhiều bên cùng xuất hiện:** chủ đầu tư, đơn vị phát triển, tư vấn, môi giới, chính quyền địa phương.

#### Danh mục điểm chạm bổ sung

| Nhóm | Điểm chạm | Lưu ý nhận diện |
|---|---|---|
| Hồ sơ bán hàng | hồ sơ năng lực, brochure dự án, tờ thông tin một trang, bảng giá/chính sách, bộ tài liệu cho môi giới | cùng lưới, cùng hệ tiêu đề; số liệu có ngày cập nhật; bản PDF nhẹ để gửi email |
| Trình bày | mẫu slide thuyết trình, slide gọi vốn/xúc tiến đầu tư, video giới thiệu, video flycam | mẫu slide là điểm chạm dùng nhiều nhất — đầu tư trước |
| Bản đồ và số liệu | bản đồ vị trí, mặt bằng quy hoạch, sơ đồ hạ tầng, biểu đồ, bảng thông số | bảng màu bản đồ và biểu đồ lấy từ màu nhận diện + màu trung tính; một kiểu icon; có chú giải |
| Hình ảnh | ảnh thực địa, ảnh flycam, ảnh nhà xưởng, ảnh phối cảnh (render), ảnh đội ngũ | quy định tông màu, góc, thời điểm chụp; phối cảnh ghi "hình ảnh minh họa"; phân biệt rõ ảnh thật và phối cảnh |
| Văn bản | giấy tiêu đề, thư ngỏ, thư mời, mẫu hợp đồng, biên bản, báo giá, hóa đơn, chữ ký email | văn bản pháp lý dùng **font thay thế** phổ biến theo quy chuẩn; logo đúng vị trí; không trang trí |
| Thực địa | biển cổng, biển chỉ dẫn nội khu, biển lô đất, hàng rào công trường, nhà điều hành, phòng trưng bày, sa bàn | logo bản đơn sắc/âm bản theo chất liệu; chữ đọc được từ xe đang chạy; song ngữ |
| Con người | đồng phục, mũ và áo bảo hộ, thẻ, danh thiếp song ngữ, xe | màu an toàn lao động (vàng, cam phản quang) là quy định an toàn, không phải màu nhận diện — đừng ép đổi |
| Số | website song ngữ, trang mạng nghề nghiệp, trang tài khoản chính thức trên ứng dụng nhắn tin, bản tin email, hồ sơ trên các sàn và danh bạ ngành | ảnh đại diện, ảnh bìa, mô tả thống nhất giữa các kênh |
| Sự kiện | gian hàng hội chợ, hội nghị xúc tiến đầu tư, phông sân khấu, quà tặng đối tác | phông nền nhiều logo: xem mục "Nhiều logo" |

#### Checklist audit bổ sung cho B2B

- [ ] Hồ sơ năng lực, slide, brochure, website kể **cùng một câu định vị** và cùng bộ số liệu
- [ ] Số liệu (diện tích, công suất, khoảng cách, tiến độ, pháp lý) khớp nhau giữa các tài liệu và có ngày cập nhật
- [ ] Bản đồ, biểu đồ, bảng dùng một bảng màu và một kiểu trình bày
- [ ] Ảnh phối cảnh có ghi chú; phong cách render nhất quán
- [ ] Mẫu slide, mẫu văn bản, chữ ký email được dùng thực tế (xin vài file nhân viên vừa gửi khách để kiểm)
- [ ] Văn bản pháp lý dùng đúng font thay thế, logo không bị kéo méo khi chèn vào trình soạn thảo
- [ ] Tài liệu vẫn đọc được khi in đen trắng hoặc photo (logo có bản đơn sắc, biểu đồ không chỉ phân biệt bằng màu)
- [ ] Tài liệu do đối tác môi giới, đại lý tự làm có theo quy chuẩn không
- [ ] Biển tại thực địa khớp với hình ảnh trong tài liệu (khách đến nơi thấy đúng thứ đã xem)
- [ ] Bản song ngữ nhất quán thuật ngữ, tên riêng, đơn vị đo

#### Nhiều logo trên một ấn phẩm (chủ đầu tư, đơn vị phát triển, đối tác)

- Xác định **một thương hiệu chủ** của ấn phẩm (thường là dự án hoặc đơn vị phát hành). Thương hiệu chủ lớn nhất, đứng riêng.
- Các bên còn lại xếp theo vai có nhãn chữ nhỏ ("Chủ đầu tư", "Đơn vị phát triển", "Đơn vị tư vấn / phân phối") — người đọc B2B cần biết ai là ai.
- Logo ngang cấp: cân theo kích thước quang học, cách nhau ít nhất một vùng an toàn của logo lớn hơn, cùng đường gióng.
- Dải nhiều logo nhiều màu trên nền màu: dùng bản đơn sắc hoặc đặt trên dải nền trắng.
- Chỉ dùng logo đối tác khi đã được đồng ý và dùng đúng file chính thức, đúng quy chuẩn của họ.
- Thương hiệu dự án thuộc một chủ đầu tư: quy định sẵn chữ ký thương hiệu mẹ (vị trí, cỡ, phiên bản), theo quy tắc thương hiệu mẹ – con trong `ung-dung-linh-hoat.md`.

#### Tài liệu và nhận diện song ngữ

- **Tên thương hiệu:** chốt cách viết ở từng ngôn ngữ (có dấu / không dấu, tên dịch hay tên giữ nguyên, tên viết tắt) và dùng thống nhất. Tên pháp nhân đầy đủ chỉ dùng ở văn bản, không thay tên thương mại trong logo.
- **Thứ bậc ngôn ngữ:** mỗi ấn phẩm một ngôn ngữ chính theo người đọc; ngôn ngữ phụ phân biệt bằng một quy tắc (cỡ, độ đậm, màu hoặc nghiêng), vị trí cố định.
- **Font:** typeface chính phải đủ chữ Việt; thêm tiếng Trung, Hàn, Nhật thì chọn font đi kèm cho từng hệ chữ, cùng độ đậm và tỉ lệ nhìn thấy, ghi vào quy chuẩn.
- **Bố cục:** thiết kế khung chịu được độ dài khác nhau giữa các ngôn ngữ; giãn dòng đặt theo tiếng Việt.
- **Thuật ngữ:** có bảng thuật ngữ song ngữ dùng chung (tên loại hình, hạng mục hạ tầng, chức danh, đơn vị đo, cách viết số và tiền tệ).
- **Tách hay gộp:** tài liệu dài nên tách bản theo ngôn ngữ; biển hiệu, danh thiếp, slide ngắn có thể gộp.
- Bản dịch cần người đọc được ngôn ngữ đó kiểm; agent ghi rõ phần nào mình không kiểm được.

#### Ưu tiên khi nguồn lực ít

1. Logo đủ phiên bản (ngang, đơn sắc, âm bản) + mã màu + font và font thay thế.
2. Mẫu slide, mẫu văn bản, chữ ký email — vì dùng hằng ngày.
3. Hồ sơ năng lực hoặc brochure chính, bản PDF song ngữ.
4. Website và trang mạng chính.
5. Biển tại thực địa.


---

## [brand-identity-system-vn] references/diem-cham.md

### Danh mục điểm chạm của hệ thống nhận diện

Danh mục do TUPN tổng hợp. Dùng để lập bảng audit hoặc chọn hạng mục ưu tiên khi dựng HTND mới.

#### Lõi quy chuẩn
- Logo (các phiên bản: đầy đủ, ngang, dọc, biểu tượng, đơn sắc, âm bản)
- Thông số màu (chính, bổ trợ; CMYK, RGB, HEX, Pantone)
- Font chữ (chính, phụ, thay thế)
- Họa tiết ứng dụng
- Ứng dụng logo (vị trí, nền cho phép, sai cách dùng)
- Guideline quy chuẩn

#### Văn phòng
- Danh thiếp, thẻ nhân viên, đồng phục, tem nhãn
- Giấy tiêu đề (letterhead), phong bì, giấy viết thư, thư mời, thiệp chúc mừng
- Bìa hồ sơ, sổ công tác, kẹp tài liệu
- Mẫu văn bản, mẫu thuyết trình, chữ ký email

#### Ấn phẩm truyền thông in
- Catalogue, brochure, tờ rơi/tờ gấp, hồ sơ năng lực
- Băng rôn, biển quảng cáo, biển hiệu đại lý, standee, poster
- Template quảng cáo báo chí (trang đứng, trang ngang)
- Phiếu bảo hành, thông tin khuyến mãi

#### Sản phẩm và bao bì
- Bao bì sản phẩm, hộp và thùng đựng, tem nhãn dán trên sản phẩm
- Băng dính niêm phong, túi đựng, giấy gói

#### Vật phẩm thương mại
- Áo thun, mũ/nón, dù, móc chìa khóa, cặp sách, túi, bút, đồng hồ, hình nộm/linh vật

#### Không gian
- Hệ thống biển hiệu công ty, văn phòng, cửa hàng
- Quầy lễ tân, không gian nội thất, showroom
- Xe con, xe tải, phương tiện giao hàng

#### Số
- Website, landing page, ứng dụng di động
- Trang mạng xã hội (fanpage: ảnh đại diện, ảnh bìa, bài đăng, story)
- Blog, newsletter, email campaign, banner email
- Quảng cáo điện tử (display, social ads), video quảng cáo, bìa đĩa/thumbnail

#### Phi thị giác (ghi nhận nếu có)
- Âm thanh, nhạc hiệu
- Mùi hương
- Phong thái, kịch bản giao tiếp của nhân viên
- Linh vật

#### Doanh nghiệp B2B, công nghiệp, dự án
Hồ sơ năng lực, mẫu slide, bản đồ và mặt bằng, mẫu văn bản pháp lý, biển cổng và biển chỉ dẫn, gian hàng xúc tiến đầu tư, tài liệu song ngữ… xem danh mục và lưu ý riêng trong `b2b-cong-nghiep-song-ngu.md`.

#### Ưu tiên cho doanh nghiệp nhỏ
Website hoặc fanpage + kênh mạng xã hội chính + bao bì/biển hiệu + danh thiếp. Làm ít nhưng chỉn chu từng chi tiết (đến cả băng dính niêm phong) thắng làm nhiều mà lệch.


---

## [brand-identity-system-vn] references/nen-tang.md

### Nền tảng: thương hiệu và hệ thống nhận diện

Phần nền tảng của bộ skill TUPN: thương hiệu là gì, vì sao cần hệ thống nhận diện và quản trị nó thế nào.

#### Thương hiệu là gì

- Gốc từ "brandr" (đốt cháy): dấu sắt nung đóng lên gia súc để xác nhận chủ sở hữu. Vì phải nhận ra nhanh, dấu ấn cần **đơn giản, đặc biệt, dễ nhận biết** — vẫn là tiêu chí của mọi yếu tố nhận diện hiện đại.
- Thương hiệu trả lời câu hỏi "Bạn là ai?". Cùng một sản phẩm dầu gội, cái khiến một nhãn nổi bật trên kệ là nét tính cách (quyến rũ, nữ tính giản dị…), không phải chức năng làm sạch.
- Khách tìm thương hiệu có nhiều nét tính cách quen thuộc mà họ yêu mến hoặc muốn trở thành — như tìm bạn đồng hành.
- "Thương hiệu là điều người ta nói về bạn khi bạn vắng mặt." Thương hiệu chỉ tồn tại khi được người tiêu dùng chấp nhận.
- Xây dựng thương hiệu là điều hướng giữa điều bạn muốn khách nghĩ và điều khách tự định nghĩa về bạn.

#### Lý tính và cảm tính

| | Lý tính | Cảm tính |
|---|---|---|
| Nguồn | lợi ích trực tiếp của sản phẩm (giá, chất lượng, công năng) | tính cách, cảm xúc, giá trị biểu tượng |
| Ví dụ | mì "rất ngon mà không sợ nóng" chiếm thị phần nhanh; hàng không giá rẻ đánh vào giá | cà phê bán cảm giác chăm chút, đam mê; gà rán bán cảm giác an toàn, ngon miệng |
| Vai trò | đường tiếp cận nhanh nhất ở thị trường đang phát triển | chìa khóa giữ quan hệ lâu dài |

HTND mang cả hai: lý tính (chất lượng tốt, mẫu mã đẹp) và cảm tính (chuyên nghiệp, có cá tính, đẳng cấp) — tạo mong muốn sở hữu và rút ngắn quyết định mua.

#### Định nghĩa hệ thống nhận diện

Tổng hợp các yếu tố **nhìn thấy và cảm thấy** được xây dựng để chuẩn hóa, đồng nhất hình ảnh thương hiệu (thiết kế, màu, bố cục, font, họa tiết…) giúp người tiêu dùng nhận ra và phân biệt. Linh hồn của HTND là **chuẩn mực** về hình ảnh, màu, kích thước… được giữ trên mọi chất liệu và mục đích.

#### Cơ chế não bộ ghi nhớ

1. **Trí nhớ tạm thời:** con người tiếp nhận lượng thông tin khổng lồ mỗi ngày (một nghiên cứu của UC San Diego thường được dẫn: ~105.000 từ, ~34GB thông tin — số liệu tham khảo do TUPN tổng hợp). Hình ảnh, màu sắc nổi bật, khác biệt là cách lọt vào trí nhớ tạm. Ấn tượng giai đoạn này mơ hồ: đẹp, bắt mắt.
2. **Trí nhớ sâu hơn:** khi HTND xuất hiện **lặp lại** và kích thích sự chú ý, khách tập trung vào một nét tính cách cụ thể. Lúc này thương hiệu có vị trí trong tâm trí và bắt đầu tác động tới quyết định mua.

Hệ quả thực hành: nhất quán quan trọng hơn sáng tạo từng ấn phẩm; mỗi lần đổi màu, đổi logo tùy hứng là xóa bớt dấu đã ghi.

#### Quản trị HTND theo loại doanh nghiệp

**Tập đoàn đa quốc gia:** cần *kế thừa* (tận dụng sức mạnh thương hiệu tổng) và *linh hoạt* (thích ứng văn hóa địa phương). Ví dụ: rượu ngoại thêm đỏ/vàng khi vào châu Á; nước hoa bỏ hình con chó trên bao bì ở thị trường coi chó là điềm xấu; chiến dịch toàn cầu "Dirt is good" khi vào Việt Nam thêm giá trị gia đình dịp Tết; nước ngọt dùng hình ảnh bữa cơm gia đình, chúc Tết.

**Tập đoàn đa nhánh (umbrella brand):** thương hiệu con có tiêu chuẩn riêng nhưng tương đồng thương hiệu mẹ (ví dụ chuyển phát có các nhánh Express, Ground, Freight… cùng hệ nhận diện). Lợi: thành công của nhánh nâng thương hiệu mẹ. Rủi ro: nhánh thất bại kéo mẹ xuống; hai bộ nhận diện gây nhiễu nếu quản trị lỏng.

**Doanh nghiệp nhỏ:** HTND có khi chỉ gồm website, kênh mạng xã hội chính, bao bì — đơn giản nhưng không được kém chuyên nghiệp. Ví dụ ô mai phố cổ Hà Nội: nhãn nâu vàng trầm, chữ cổ điển cách điệu, hình nhà phố cổ, cả băng dính niêm phong in logo, cửa hàng bài trí như showroom phủ màu thương hiệu, website/fanpage nhất quán — nhờ vậy nổi bật giữa cả phố bán cùng mặt hàng.

#### Ba trụ cột quản trị hiệu quả

1. **Sở hữu HTND chuẩn mực bám định vị dài hạn:** cụ thể, đơn giản, dễ nhớ, khác biệt, tin cậy, linh động mà nhất quán. Muốn quản trị tối ưu thì trước hết phải tạo ra nó tối ưu.
2. **Nắm kiến thức HTND, tư duy ngôn ngữ hình ảnh và hiểu thị trường:** mỗi điểm chạm là một lời trò chuyện.
3. **Quản trị quy trình sử dụng đồng nhất và linh hoạt:** HTND tốt dùng được hàng chục năm; người quản trị phải hướng dẫn toàn bộ nhân sự nội bộ và đối tác nắm quy chuẩn, đồng thời sẵn sàng tùy biến có kiểm soát.

Thực tế hay gặp: doanh nghiệp có bộ nhận diện từ cơ bản (logo, slogan, kích thước chuẩn, bộ màu, vùng an toàn) đến mở rộng (văn phòng phẩm, vật phẩm, bảng biển) nhưng **không ứng dụng được** — lỗi thường nằm ở quản trị, không ở thiết kế.


---

## [brand-identity-system-vn] references/quan-tri-va-chuyen-doi.md

### Kế hoạch quản trị và lộ trình đổi mới nhận diện

Nguyên tắc nối tiếp ba trụ cột quản trị trong `nen-tang.md` và các bí kíp quản trị từng yếu tố. Quy trình, vai trò, mẫu bảng và lộ trình theo đợt là thực hành quản trị phổ biến — điều chỉnh theo quy mô doanh nghiệp.

#### Mục lục
1. Kế hoạch quản trị nhận diện
2. Đổi mới nhận diện: có nên đổi, đổi tới đâu
3. Lộ trình chuyển đổi theo đợt
4. Mẫu đầu ra

---

#### 1. Kế hoạch quản trị nhận diện

Lỗi "có bộ nhận diện mà không ứng dụng được" thường nằm ở quản trị chứ không ở thiết kế; người quản trị phải hướng dẫn cả nội bộ lẫn đối tác nắm quy chuẩn và sẵn sàng tùy biến có kiểm soát. Một kế hoạch quản trị trả lời sáu câu hỏi:

##### 1.1 Ai chịu trách nhiệm
- **Một đầu mối** (người hoặc nhóm) có quyền nói "được / không được" về nhận diện. Doanh nghiệp nhỏ: chủ doanh nghiệp hoặc người phụ trách marketing. Doanh nghiệp nhiều chi nhánh, nhiều nhánh con: đầu mối trung tâm + người phụ trách tại từng đơn vị.
- Ghi tên, kênh liên hệ, thời gian phản hồi cam kết. Không có đầu mối thì mọi quy chuẩn đều thành tùy chọn.

##### 1.2 Quy chuẩn nằm ở đâu
- Guideline (bản đầy đủ + bản tóm tắt một trang cho đối tác, nhà in, nhân viên mới).
- **Một kho file gốc duy nhất**: logo các phiên bản (vector và ảnh), bảng màu, font kèm giấy phép, họa tiết, ảnh đã duyệt, mẫu dùng sẵn. Đặt tên file không dấu, có phiên bản và ngày. File cũ chuyển vào thư mục lưu trữ, không để lẫn.
- Quyền truy cập: ai được tải, ai được sửa. Đối tác nhận gói riêng đã lọc, không nhận cả kho.

##### 1.3 Ai được làm gì mà không cần duyệt
Chia ấn phẩm theo mức rủi ro để người duyệt không thành nút cổ chai:

| Nhóm | Ví dụ | Cách duyệt |
|---|---|---|
| Dùng mẫu có sẵn, chỉ thay nội dung | slide, văn bản, bài đăng theo khung, chữ ký email | không cần duyệt nhận diện; tự soát theo checklist |
| Ấn phẩm mới trong khuôn quy chuẩn | tờ rơi, banner, standee, bài quảng cáo | đầu mối duyệt trước khi in/đăng |
| Ấn phẩm tốn kém hoặc tồn tại lâu | biển hiệu, bao bì, đồng phục, xe, website, hồ sơ năng lực | duyệt hai bước: thiết kế, rồi mẫu thử/in thử |
| Phá quy chuẩn có chủ đích | chiến dịch sáng tạo, thay áo lễ hội, đồng thương hiệu | đầu mối duyệt + ghi lý do, thời hạn áp dụng |

##### 1.4 Quy trình duyệt
Brief → thiết kế → tự soát theo checklist → duyệt nhận diện → in thử hoặc kiểm trên thiết bị thật → ký duyệt → sản xuất → lưu mẫu chuẩn. Với in ấn, nên duyệt màu tại xưởng và giữ bản in đẹp làm mẫu so cho lần sau.

Checklist tự soát tối thiểu (dán vào cuối mỗi brief):
- [ ] Logo đúng phiên bản theo nền, đúng tỉ lệ, đủ vùng an toàn, không dưới cỡ tối thiểu
- [ ] Màu đúng mã theo hệ (in CMYK, màn hình RGB/HEX)
- [ ] Font đúng quy chuẩn hoặc font thay thế đã quy định; chữ Việt không lệch font
- [ ] Họa tiết, ảnh đúng quy chuẩn (nếu có)
- [ ] Chính tả, số liệu, liên hệ đã soát
- [ ] Đã xem trên điện thoại hoặc bản in thử

##### 1.5 Phổ biến cho ai, bằng cách nào
- Nội bộ: giới thiệu khi nhận việc; bộ mẫu cài sẵn (slide, văn bản, chữ ký email, ảnh nền họp trực tuyến); một trang "nên / không nên" bằng hình.
- Đối tác (agency, nhà in, đại lý, đơn vị môi giới, nhà thầu biển bảng): gửi bản tóm tắt + gói file đúng nhu cầu; yêu cầu gửi mẫu duyệt trước khi sản xuất; đưa điều khoản tuân thủ nhận diện vào hợp đồng nếu được.
- Chi nhánh, đại lý tự làm ấn phẩm: cấp mẫu khóa sẵn vùng logo và màu, chỉ mở vùng nội dung.

##### 1.6 Rà soát khi nào, đo bằng gì
- Rà soát định kỳ (ví dụ 6–12 tháng) bằng quy trình Audit của skill này; rà soát thêm sau mỗi đợt mở chi nhánh, ra sản phẩm mới, đổi đối tác thi công.
- Luôn quan sát, đánh giá tác động của logo và màu tới cảm nhận về thương hiệu để điều chỉnh khi cần.
- Chỉ số gợi ý (chọn vài cái đo được): số lỗi Nặng mỗi kỳ audit; tỉ lệ ấn phẩm qua duyệt trước khi phát hành; tỉ lệ nhân viên dùng mẫu chuẩn; phản hồi của khách về việc nhận ra thương hiệu (hỏi trực tiếp, khảo sát nhỏ). Agent không có dữ liệu thì chỉ đề xuất chỉ số, không tự điền con số.
- Bảo hộ: theo dõi tình trạng đăng ký và hạn gia hạn nhãn hiệu (thông tin tham khảo; tra cứu tại Cục Sở hữu trí tuệ, hỏi luật sư).

#### 2. Đổi mới nhận diện: có nên đổi, đổi tới đâu

##### 2.1 Vấn đề thật là gì
Logo cần thời gian để ghi dấu, nên phải trung thành với nó; mọi quyết định về logo phải dựa trên vấn đề thương hiệu gặp trong thực tế. Các tình huống nên đổi:
- **Lỗi thời** — màu, font, hình đi ra khỏi phong cách và thói quen tiếp nhận hiện tại. Đừng nhầm với **kinh điển**: nét cổ điển chỉ nên giữ khi nó hỗ trợ thông điệp lâu đời, bền vững.
- **Tái định vị, sửa sai lầm xây dựng thương hiệu trước đó, hoặc thương hiệu lâu năm muốn làm mới.**
- **Mở rộng dòng sản phẩm, đổi tên công ty/sản phẩm** — logo cũ gây hiểu lầm hoặc bó hẹp sản phẩm tương lai.
- **Hợp nhất, sáp nhập** — tên mới thì logo mới nên có yếu tố quen của logo cũ; sáp nhập bình đẳng có thể lấy yếu tố từ cả hai.

Lý do **chưa đủ** để đổi: lãnh đạo mới không thích; "nhìn chán rồi" (người trong nhà chán trước khách rất lâu); đối thủ vừa đổi; muốn có việc để truyền thông. Khi lý do thuộc nhóm này, đề xuất sửa cách **ứng dụng** trước (audit, chuẩn hóa) — phần lớn cảm giác "cũ" đến từ ứng dụng lộn xộn chứ không từ logo.

##### 2.2 Chọn mức nhẹ nhất giải quyết được vấn đề

| Mức | Thay gì | Giữ gì | Hợp khi |
|---|---|---|---|
| **Chuẩn hóa** | không đổi thiết kế; vẽ lại file sạch, chốt mã màu, viết quy chuẩn | tất cả | logo ổn nhưng dùng lộn xộn, file gốc thất lạc |
| **Làm tươi** (refresh) | tinh chỉnh nét, tỉ lệ, khoảng chữ, sắc độ màu; thêm phiên bản thiếu (đơn sắc, favicon) | hình, màu, tên | logo hơi cũ, khó dùng ở cỡ nhỏ hoặc trên nền số |
| **Tiến hóa** | đổi font chữ, giản lược biểu tượng, mở rộng bảng màu, dựng hệ họa tiết và ảnh mới | ý tưởng cốt lõi và ít nhất một tài sản khách đã nhớ (màu hoặc hình) | tái định vị vừa phải, mở rộng ngành hàng |
| **Thay mới** | logo, màu, có thể cả tên | rất ít; cần cầu nối truyền thông | đổi tên, sáp nhập, định vị cũ gây hại |

Trước khi chọn, kiểm kê **tài sản nhận diện đáng giữ**: thứ gì khách đang dùng để nhận ra thương hiệu (màu, hình dáng, họa tiết, cách gọi tên)? Có thể hỏi nhanh vài khách quen hoặc nhân viên tuyến đầu. Bỏ một tài sản khách đã nhớ là xóa dấu đã ghi (theo cơ chế ghi nhớ trong `nen-tang.md`).

##### 2.3 Rủi ro cần nêu cho người quyết định
- Khách quen không nhận ra, tưởng thương hiệu khác hoặc hàng nhái — nhất là bao bì trên kệ và biển hiệu.
- Chi phí ẩn: biển bảng, bao bì tồn kho, đồng phục, xe, hồ sơ pháp lý, con dấu, tài liệu đã phát cho đối tác.
- Hai bộ nhận diện chạy song song quá lâu gây nhiễu.
- Nhãn hiệu: logo mới, tên mới thường cần đăng ký mới (thông tin tham khảo, hỏi luật sư trước khi công bố).
- Nội bộ không được báo trước sẽ tiếp tục dùng bản cũ.

#### 3. Lộ trình chuyển đổi theo đợt

1. **Kiểm kê điểm chạm** (dùng `diem-cham.md`): mỗi mục ghi số lượng, chi phí thay, thời gian thay, mức độ khách nhìn thấy, tồn kho bản cũ.
2. **Chuẩn bị trước ngày công bố:** guideline mới + bản tóm tắt; kho file mới; bộ mẫu dùng sẵn; thông điệp giải thích "vì sao đổi, cái gì không đổi"; tập huấn nội bộ và báo trước cho đối tác chính; (nếu có) nộp đơn nhãn hiệu.
3. **Xếp đợt:**

| Đợt | Gồm | Nguyên tắc |
|---|---|---|
| 0 — Nội bộ | thông báo, mẫu slide, văn bản, chữ ký email | nhân viên biết trước khách |
| 1 — Ngày công bố | website, mạng xã hội, ứng dụng, quảng cáo đang chạy, mẫu chứng từ điện tử | thay đồng loạt trong một ngày: rẻ và nhiều người thấy nhất |
| 2 — Trong vài tháng | văn phòng phẩm, hồ sơ năng lực, brochure, tài liệu bán hàng, đồng phục | in mới theo bản mới; bản cũ dùng hết hoặc hủy theo quyết định |
| 3 — Theo vòng đời | biển hiệu, bao bì, xe, nội thất, vật phẩm | thay khi tái sản xuất hoặc theo ngân sách; ưu tiên điểm khách thấy nhiều nhất |

4. **Thời gian song hành:** chấp nhận hai bản cùng tồn tại trong một khoảng có hạn; đặt **ngày khai tử** bản cũ cho từng nhóm điểm chạm. Bao bì và biển hiệu có thể cần giai đoạn cầu nối (ghi "diện mạo mới" hoặc giữ một yếu tố cũ) để khách quen dần: cần chiến lược giúp khách hiểu thông điệp mới và quen dần với diện mạo mới.
5. **Sau chuyển đổi:** audit lại sau 3–6 tháng để quét bản cũ còn sót (chữ ký email, tài liệu của đại lý, trang mạng xã hội phụ, bản đồ và danh bạ trực tuyến).

#### 4. Mẫu đầu ra

**Kế hoạch quản trị**
```
**Chế độ:** Kế hoạch quản trị — <thương hiệu>
**Đầu mối:** <ai, kênh, thời gian phản hồi>
**Kho quy chuẩn:** <ở đâu, gồm gì, ai có quyền>
| Nhóm ấn phẩm | Ai làm | Ai duyệt | Bước kiểm bắt buộc |
|---|---|---|---|
**Phổ biến:** nội bộ <cách>, đối tác <cách>
**Rà soát:** <chu kỳ>, chỉ số <…>
**Việc cần làm ngay (30 ngày):** 1… 2… 3…
**Giả định / còn thiếu:** …
```

**Đổi mới nhận diện**
```
**Chế độ:** Đổi mới nhận diện — <thương hiệu>
**Vấn đề thật:** <một câu> — thuộc tình huống: <lỗi thời / tái định vị / mở rộng, đổi tên / sáp nhập / chưa đủ lý do>
**Khuyến nghị mức đổi:** <chuẩn hóa / làm tươi / tiến hóa / thay mới> — vì …
**Giữ lại:** <tài sản khách đã nhớ> **Thay:** <…>
**Rủi ro chính:** …
| Đợt | Điểm chạm | Việc | Phụ trách | Hạn | Chi phí ước (nếu có dữ liệu) |
|---|---|---|---|---|---|
**Ngày khai tử bản cũ:** <theo nhóm>
**Cần quyết / cần dữ liệu thêm:** …
```

Không có số liệu chi phí, tồn kho, nghiên cứu khách hàng thì để trống có đánh dấu, không bịa. Quyết định đổi tên, đăng ký nhãn hiệu là việc của chủ thương hiệu và luật sư; agent chỉ nêu việc cần hỏi.


---

## [brand-identity-system-vn] references/ung-dung-linh-hoat.md

### Ứng dụng linh hoạt các yếu tố nhận diện

Tuân thủ quy tắc không có nghĩa là áp dụng cứng nhắc. Nhiều yếu tố hơn giúp kết nối nhanh hơn, nhưng nhồi nhét mọi yếu tố làm hạn chế sáng tạo.

#### Bảng quyết định nhanh

| Tình huống | Khuyến nghị | Lý do |
|---|---|---|
| Văn phòng phẩm (name card, letterhead, phong bì, bìa hồ sơ) | áp dụng đầy đủ, chặt nhất: logo, màu, họa tiết, bố cục | nhấn vào thông tin, thể hiện nghiêm túc, tạo niềm tin với khách, đối tác, nhà đầu tư |
| Tổ chức phi lợi nhuận, mỗi chiến dịch một thông điệp | chỉ giữ logo; logo dùng biến thể (âm bản…) trong vùng dành riêng | màu, font, hình phải phục vụ từng chiến dịch |
| Tài trợ sự kiện, cuộc thi | chọn bản logo (âm/dương/đơn sắc) theo màu nền của chương trình | để nổi giữa nhiều logo khác |
| Tập đoàn đa nhánh (hàng trăm thương hiệu con) | logo mẹ ký tên nhỏ trên mọi sản phẩm; nhận diện con đứng trước | gần như không thể đồng bộ toàn bộ bao bì; logo là sợi dây duy nhất |
| Thương hiệu mới | dùng logo đầy đủ (biểu tượng + chữ) | khách chưa biết bạn là ai |
| Thương hiệu đã rất quen | có thể rút gọn: bỏ chữ, giữ biểu tượng | biểu tượng đã đủ nhận ra sau thời gian dài nhất quán |
| Sản phẩm trên ảnh đã mang logo | không cần thêm logo ở góc poster | tránh lặp, tập trung vào sản phẩm |
| Quảng cáo sáng tạo (ví dụ nước hoa) | logo đặt ngay trên hình sản phẩm thay vì góc quy chuẩn | thông điệp nằm ở chính sản phẩm |
| Poster chỉ dùng họa tiết tách từ logo + font nhận diện | chấp nhận được với thương hiệu đã có họa tiết mạnh | người xem vẫn nhận ra |
| Thương hiệu thời trang có họa tiết đặc trưng | đôi khi chỉ cần họa tiết | họa tiết chính là nhận diện |
| TVC 30 giây, logo lướt qua | nhắc bằng trang phục màu nhận diện, tông màu phim | logo vài giây không đủ ghi nhớ |
| Viral video | lồng thương hiệu qua hình ảnh sản phẩm/kết quả (mái tóc, nụ cười…) thay vì logo | khách né nội dung quảng cáo lộ liễu |
| Ảnh thương hiệu | chọn "nước ảnh" hợp tông màu nhận diện | nhận diện qua màu ảnh |
| Tết, Giáng sinh, sinh nhật thương hiệu | thay áo ngắn hạn: thêm biểu tượng/texture lễ hội vào logo; phối màu lễ hội (đỏ Tết, xanh thông Noel, vàng ánh kim) với màu/họa tiết nhận diện | tạo không khí, vẫn giữ dấu ấn cốt lõi |
| Tài chính, ngân hàng | tuân thủ chặt quy tắc vị trí, kích thước logo, tỉ lệ màu, họa tiết | ngành cần chuẩn chỉnh, tin cậy |

#### Mức tối thiểu cần quy chuẩn

Không phải thương hiệu nào cũng cần đủ 6 yếu tố. Mức tối thiểu thường là **logo, màu sắc, chữ**. Đồ họa, hình ảnh, bố cục dùng hay không tùy mục đích. Nếu đã quy chuẩn thì phải tuân thủ.

#### "Logo hay không logo?"

Khi thương hiệu đủ mạnh, các tín hiệu khác (màu đỏ và đường lượn sóng của hãng nước ngọt, màu xanh của mạng xã hội, font của một tờ báo) có sức nhận diện ngang logo. Lúc đó sáng tạo được tự do hơn vì không còn phải gồng để nổi bật. Câu hỏi để thương hiệu tự đánh giá: "Không có logo, khách có nhận ra mình không?"

#### Khi được hỏi "có nên phá quy chuẩn ở ấn phẩm này?"

Trả lời theo ba bước:
1. Ấn phẩm là **quy chuẩn** hay **chiến dịch**? Quy chuẩn → giữ chặt.
2. Phá quy chuẩn có giúp **thông điệp** rõ hơn không? Không → giữ.
3. Sau khi phá, còn ít nhất **một tín hiệu nhận diện mạnh** (logo đúng phiên bản, màu chính, họa tiết, font) không? Không → bổ sung một tín hiệu.


---

## [brand-identity-system-vn] references/yeu-to-bo-tro.md

### Yếu tố nhận diện bổ trợ: Hình ảnh – Chữ – Bố cục

Các yếu tố này phục vụ truyền tải thông tin nên linh hoạt hơn, nhưng vẫn được quy chuẩn để phản ánh tính cách. Ở ấn phẩm quy chuẩn (văn phòng phẩm, website, profile, name card) phải dùng chuẩn và đồng bộ; ở ấn phẩm chiến dịch (tờ rơi, voucher, quảng cáo) được điều chỉnh ưu tiên thông điệp.

#### Mục lục
1. Hình ảnh
2. Chữ
3. Bố cục

---

#### 1. Hình ảnh

##### Hai loại hình chính
**Minh họa (illustration):** nổi bật, khác biệt, thân thiện, dễ tiếp cận; kể được chuyện ngắn và dài; nhờ nét và mảng đơn giản mà xuyên suốt được qua họa tiết, icon, chữ. Các nền tảng công nghệ hay dùng minh họa + màu nhận diện nhiều hơn ảnh chụp, kết hợp icon với UI. Dùng được làm nhận diện chính, cho chiến dịch ngắn hạn, bao bì (trà dùng tranh vẽ mộc mạc), biểu đồ, icon.

**Ảnh chụp (photography):** dễ hiểu hơn chữ, tạo kết nối cảm xúc, kể chuyện tin cậy về thế giới thật; thương hiệu lifestyle (thể thao, thời trang, đồ uống) dựa nhiều vào ảnh và video. Ảnh chuyên nghiệp tạo cái nhìn tin cậy.

##### Quản trị: nhất quán ≠ giống nhau
Phong cách nhất quán thể hiện ở điểm tương đồng giữa các ảnh. Ngay chiến dịch cũng cần mô tả cảm xúc và thông điệp mà ảnh phải mang (thương hiệu nước ngọt có quy chuẩn riêng cho bộ ảnh chiến dịch).

**Với minh họa — 3 yếu tố:**
- *Cách thể hiện:* ví dụ một hãng công nghệ tạo mọi minh họa từ hình học cơ bản (tròn, vuông, tam giác) → hiện đại, thân thiện; một hãng gọi điện dựng minh họa từ mảng và nét to lấy từ hình đám mây của logo.
- *Hiệu ứng:* bóng mềm (giống thật), 3D, phẳng; ví dụ chọn bóng đổ thẳng góc 45° để có tương phản mà không phức tạp.
- *Màu:* quy định cách dùng — đơn sắc (tăng giảm sáng tối một màu); xám + một màu; nhiều màu bão hòa phối nhau. Đề cao tương phản.

**Với ảnh chụp — 3 yếu tố:**
- *Chủ đề, tinh thần:* thông điệp về sản phẩm → ảnh sản phẩm; về cá tính, câu chuyện → ảnh lifestyle; về doanh nghiệp → ảnh nhân viên. Quy định đối tượng, câu chuyện, cảm xúc, có khi cả góc chụp và hành động.
  - *Ảnh người:* cần bối cảnh tổng thể; xác định thông điệp (tin cậy, chuyên môn, năng lực, thân thiện); ví dụ ảnh nhân viên tư thế giao tiếp cởi mở, hào hứng; chiến dịch cộng đồng về nụ cười dùng góc tự nhiên, nhân vật nhìn người xem, đa dạng quốc tịch, màu da, giới tính, tuổi.
  - *Ảnh sản phẩm:* khách không chạm được nên ảnh phải cho cảm nhận đặc tính; ví dụ quy chuẩn ảnh chai nước ngọt: góc thẳng, chữ logo làm tâm, màu nâu với vùng sáng cam/đỏ trầm/caramel khi ánh sáng xuyên chai, bọt ga, tuyết bám để gợi sảng khoái — mâu thuẫn nhưng được quy định chặt.
- *Bố cục ảnh:* tiền cảnh, chủ thể, hậu cảnh; độ sâu hay phẳng; tối giản, nhiều lớp hay đối xứng.
- *Màu ảnh:* tối giản trung tính → trang nhã, thư giãn; rực rỡ tương phản → kích thích; đen trắng → nghệ thuật, nguyên bản; nhiều màu hài hòa → sức sống. Độ bão hòa, độ sáng cũng kể chuyện. Một bộ ảnh nên chụp cùng điều kiện (bối cảnh, ánh sáng). Màu ảnh nên "nháy" màu thương hiệu (cốc, bút, sổ, trang phục…).

##### Bí kíp quản trị hình ảnh
Dùng minh họa để gần gũi, ảnh chụp để kết nối cảm xúc; có thể đổi bộ ảnh theo chiến dịch nhưng luôn chú ý thông điệp và nhất quán. Minh họa: nhất quán nét, hiệu ứng, màu. Ảnh chụp: nhất quán chủ đề/tinh thần, bố cục, màu.

#### 2. Chữ

##### Chữ khác các yếu tố khác
Hình và màu gây ấn tượng tức thì; chữ buộc người xem đọc — trải nghiệm đọc là lúc khách cảm nhận đặc tính chữ. Có khoảng 20.000 kiểu chữ tồn tại vì nhu cầu thể hiện cá tính.

##### Ba vai trò của chữ
- **Chữ biểu trưng (trong logo):** độc đáo, mang cá tính riêng, thường có điểm nhấn đặc biệt.
- **Chữ tiêu đề và khẩu hiệu:** vừa nhận diện vừa truyền tin; không bắt buộc cùng kiểu với logo, nhưng có thể dùng nếu vẫn dễ đọc.
- **Chữ nội dung:** rõ ràng, trung tính. Thường dùng cùng một typeface với tiêu đề: nội dung dùng chữ thường, tiêu đề/khẩu hiệu dùng in hoa hoặc đậm.

##### Bốn dạng kiểu chữ
| Dạng | Đặc tính | Ai hay dùng |
|---|---|---|
| Không chân | dễ đọc, hiện đại, năng động; phân biệt chữ cái tốt trên màn hình phân giải thấp | công nghệ, xây dựng (một hãng điện tử dùng toàn sans qua các thời kỳ, đồng nhất trên mọi thiết bị, bao bì, web) |
| Có chân | vững chắc, truyền thống, cổ điển, thanh lịch; in ấn tốt | thời trang, tạp chí |
| Viết tay | tự nhiên, thân thiện, hơi hoài cổ, thủ thỉ tâm tình | thủ công, tỉ mỉ; làm điểm nhấn hoặc thông điệp ngắn |
| Trang trí | gây chú ý, nhiều biến tấu, dùng điều độ | điểm nhấn chữ logo (nước ngọt dùng script Spencerian cho logo, nhưng nội dung dùng sans) |

Số liệu tham khảo do TUPN tổng hợp về kiểu chữ nhận diện của các thương hiệu thế giới: chữ không chân chiếm phần lớn nhất (~63%).

##### Quản trị chữ
- **Đồng bộ:** mỗi thương hiệu giới hạn 1–2 kiểu chữ; quy định một typeface chính (có sẵn, chỉnh từ có sẵn, hoặc thiết kế riêng) với quy định dùng (in hoa/đậm cho tiêu đề, thường/nghiêng cho nội dung). Thêm **font cơ bản thay thế** khi font nhận diện không dùng được (PowerPoint, email) hoặc cho văn bản chính thống (hợp đồng, biên bản, giấy phép).
- **Quy cách trình bày:** "kiểu chữ nói bạn là ai, cách trình bày nói bạn nói về mình thế nào".
  - *Cỡ chữ:* quy định theo **tỉ lệ** giữa tiêu đề, thân, phụ đề, ghi chú để co giãn theo khổ.
  - *Khoảng cách:* leading (dòng), tracking (cả cụm), kerning (cặp chữ); ví dụ quy chuẩn: chữ dưới 20pt giãn dòng 105%, tracking 0.
  - *Bố cục chữ:* tỉ lệ headline–title–body, khoảng cách giữa các phần, các cột.
  - Lỗi phổ biến: tỉ lệ chữ không cân, giãn dòng không đều, không theo quy định giãn chữ → mất cá tính và thiếu chuyên nghiệp.
- **Linh hoạt:** chiến dịch cần thông điệp khác biệt có thể dùng kiểu chữ đặc biệt (chữ như lửa cho tương ớt; chữ kéo dài như phô mai). Nền tảng không hỗ trợ → dùng **chữ thứ cấp** tương đồng nhưng phổ biến (ví dụ một thương hiệu in dùng font riêng; online dùng Arial Bold/Tahoma trên PC, Helvetica Bold/Lucida Grande trên Mac; quy định cỡ tiêu đề 20–30px, nội dung 12px, màu chữ #000000 và #666666).
- **Thực tế:** in ấn → gửi kèm font hoặc chuyển outline; văn bản số → đảm bảo người nhận có font hoặc xuất PDF.
- **Chữ tiếng Việt:** kiểm font hỗ trợ đủ dấu tiếng Việt trước khi chọn làm typeface chính và font thay thế — thiếu chữ sẽ bị thay bằng font khác, dấu lệch kiểu. Cách thử nhanh: gõ "Ấ Ễ Ộ Ở Ữ ẵ ỹ đ Đ" ở mọi độ đậm sẽ dùng. Chữ có dấu chồng cao hơn chữ Latin thường nên quy chuẩn giãn dòng phải đặt theo tiếng Việt (mức 105% trong ví dụ quy chuẩn ở trên là quy định riêng của một thương hiệu, không phải mốc chung; nội dung tiếng Việt thường cần khoảng 130–150%). Vùng an toàn logo và chiều cao nút, nhãn tính theo hộp bao cả dấu.

##### Bí kíp quản trị chữ
1. Xác định rõ kiểu chữ thương hiệu, duy trì tại điểm chạm quy chuẩn.
2. Tuân thủ quy chuẩn ứng dụng font cho từng loại nội dung.
3. Đảm bảo quy cách: cỡ, giãn dòng, giãn chữ, căn gióng.
4. Linh hoạt theo nền tảng; dùng chữ thứ cấp khi cần.

#### 3. Bố cục

##### Bản chất
Bố cục là sự sắp xếp logo, chữ, hình, họa tiết và cả khoảng trống quanh chúng; có thể củng cố hoặc cản trở việc trình bày thông tin. Khi tổng hòa các yếu tố được giữ nhất quán, cảm giác thị giác đó trở thành nhận diện.

##### Bố cục và nhận diện
- Vị trí, kích thước logo, tiêu đề, nội dung, đồ họa bổ trợ trong một bộ ấn phẩm nên theo quy tắc nhất định.
- **Lưới (grid)** xác định vị trí và cách xuất hiện các yếu tố, đảm bảo cân đối, trật tự, rõ cấu trúc.
- Lưới theo ngành: ngân hàng, tài chính cần rõ ràng, minh bạch → tránh lưới chéo; đơn vị sáng tạo không nên quá chuẩn chỉnh kẻo nhàm.
- Theo loại ấn phẩm: tài liệu lật trang, website cuộn dọc, poster/tờ rơi một trang — mỗi loại một yêu cầu.

##### Bố cục thể hiện nội dung
Dựa trên thói quen nhìn (trái → phải, trên → dưới, to → nhỏ, đậm → nhạt), sắp xếp tạo **hệ thống phân cấp** với các điểm neo chính phụ nhờ phối hợp và tương phản. Nếu mọi yếu tố ngang bằng, khách hoang mang và rời đi.

##### Quản trị bố cục
- **Logo:** vị trí và kích thước nhất quán; thường góc trên trái (dễ tìm khi lướt); có thể đặt dưới phải để nhắc thương hiệu ở cuối trải nghiệm nếu có ý đồ.
- **Chữ:** cân bằng với đồ họa và hình; phân cấp tiêu đề – nội dung – thông tin bổ sung (link, hotline, website) bằng cỡ và màu; luôn đảm bảo đọc được.
- **Hình, họa tiết:** hình có thể tràn trang hoặc đặt theo lưới; họa tiết dùng để điều hướng (mảng, đường nhấn, điểm dẫn) nhưng phải tiết chế.
- **Linh hoạt:** *template* (văn phòng phẩm, thuyết trình, thông cáo, sách giới thiệu) cho đồng bộ và nhanh nhưng kém sáng tạo → hợp thương hiệu ít nhu cầu thiết kế; *định hướng bố cục cơ bản* cho thương hiệu cần nhiều ấn phẩm đa dạng. Quảng cáo ưu tiên thông điệp có thể phá template, kể cả vị trí và cỡ logo.

##### Bí kíp quản trị bố cục
1. Xác định rõ phân cấp và tương quan các yếu tố.
2. Với bố cục có sẵn: rà vị trí, kích thước, cách xuất hiện của hình, họa tiết, đặc biệt logo và chữ.
3. Linh hoạt: bố cục có sẵn có thể phá bỏ khi thông điệp đòi hỏi.


---

## [brand-identity-system-vn] references/yeu-to-dac-thu.md

### Yếu tố nhận diện đặc thù: Logo – Màu sắc – Đồ họa/họa tiết

Các yếu tố này bất biến tương đối, dùng lâu dài: logo như gương mặt (nhìn là nhớ), màu mang cảm xúc, đồ họa có tính ứng dụng cao.

#### Mục lục
1. Logo
2. Màu sắc
3. Yếu tố đồ họa và họa tiết

---

#### 1. Logo

##### Bản chất
Logo là dấu hiệu nhận diện đặc thù và đơn giản, như chữ ký; là điểm chạm cơ bản đầu tiên mọi thương hiệu nên có. Logo "gợi nhiều hơn tả". Giá trị logo không nằm ở bản thiết kế mà hình thành qua quá trình xây dựng dài lâu.

##### Ba dạng logo
| Dạng | Mô tả | Lưu ý quản trị |
|---|---|---|
| Logo chữ | tên đầy đủ hoặc viết tắt, cách điệu bằng kiểu chữ riêng | kiểm đọc được ở cỡ nhỏ |
| Logo biểu tượng | chỉ có hình, không kèm tên | cần thời gian dài để khách nhận ra |
| Logo kết hợp | biểu tượng + chữ (tách rời hoặc lồng) | có nhiều bố cục (ngang, dọc); đến kích thước tối thiểu thì bỏ chữ, giữ biểu tượng |

**Tagline:** không đứng độc lập làm logo được; không phải lúc nào cũng xuất hiện vì cồng kềnh; bỏ đi ở kích thước tối thiểu; nên đi cùng logo trong ấn phẩm cho đối tượng bên ngoài (thẻ khách hàng, tài liệu quảng bá, thông cáo báo chí, agenda hội thảo, website, chữ ký email, banner, quà tặng).

##### Quy trình sáng tạo logo (7 bước tham khảo)
1. Xác định vấn đề (nhu cầu, mục tiêu chiến lược, phong cách)
2. Nghiên cứu (thị trường, đối thủ, khách hàng)
3. Lên ý tưởng chủ đạo
4. Phát triển mẫu (vẽ tay → vẽ máy → phương án màu)
5. Nhận phản hồi
6. Hoàn thiện, bàn giao
7. Hỗ trợ ứng dụng: chỉnh nhỏ, làm hướng dẫn và quy chuẩn sử dụng logo, hỗ trợ quản trị

##### Quản trị logo = chính xác + hiệu quả

**A. Toàn vẹn**
- *Kích thước:* file vector phóng to thoải mái nếu giữ tỉ lệ; kích thước tối đa ít khi quy định nhưng **tối thiểu** bắt buộc. Logo càng chi tiết, tối thiểu càng lớn. Quy định riêng cho: biểu tượng đơn, logo đầy đủ, bố cục ngang, bố cục dọc, in và số. Favicon 16×16 px chỉ hiện được một chi tiết tách từ logo hoặc logo cực đơn giản. Ví dụ một quy chuẩn: logo đầy đủ ngang tối thiểu 125 px; rút gọn 35 px; biểu tượng 16 px. Thuyết trình: kiểm người ngồi hàng cuối có đọc được không.
- *Vùng an toàn:* vùng quanh logo không yếu tố nào được xâm phạm; thường tính theo tỉ lệ chiều cao/rộng logo (ví dụ bằng chiều cao một bộ phận của logo) thay vì số cố định.
- *Tỉ lệ:* logo dựng trên tỉ lệ, hình học (tỉ lệ vàng, quy tắc 1/3…); không co kéo, bóp méo để nhét vào khoảng trống.

**B. Đồng bộ**
- *Vị trí:* logo có chỗ cố định trong bố cục để não quen; hiếm khi đặt chính giữa văn bản (tranh chấp nội dung, mất trang trọng); số hóa linh hoạt hơn theo giao diện.
- *Màu và nền:* logo có nhiều phiên bản cho nền đơn sắc, nền màu, nền ảnh. Không in được màu đầy đủ → bản đen trắng hoặc đơn sắc, quy định mức xám. Bộ màu phụ trợ cho logo phải ít và có kế hoạch. Nền ảnh: chú ý độ trong suốt (opacity) và tương phản; tương phản logo–nền phải đủ lớn.

**C. Thi công:** khắc chìm/nổi cần đủ lớn, vùng an toàn rộng; chọn âm bản/dương bản/đơn sắc theo chất liệu; khắc gỗ ưu tiên đơn sắc.

**D. Bảo hộ:** đăng ký nhãn hiệu là biện pháp mạnh nhất; sau đó (1) theo dõi đơn đăng ký mới dễ gây nhầm lẫn, (2) theo dõi thị trường, yêu cầu cơ quan chức năng xử lý vi phạm, (3) gia hạn — bảo hộ có thể vĩnh viễn nhưng phải gia hạn mỗi 10 năm, không gia hạn coi như từ bỏ. (Thông tin tham khảo, không thay tư vấn pháp lý.)

**E. Ra quyết định hợp thời:** trung thành với logo nhưng luôn đánh giá. Đổi logo khi: lỗi thời (khác với kinh điển: cổ điển chỉ hợp khi hỗ trợ thông điệp lâu đời); mở rộng/đổi tên dòng sản phẩm (ví dụ chuỗi cà phê, pizza bỏ chữ khỏi logo khi mở rộng); sáp nhập (giữ yếu tố quen thuộc, hoặc ghép yếu tố từ cả hai nếu bình đẳng). Mọi quyết định dựa trên vấn đề thực tế.

##### Bí kíp quản trị logo
1. Luôn đảm bảo logo toàn vẹn, rõ ràng ở mọi điểm chạm: soát kích thước tối thiểu, vùng an toàn, tỉ lệ.
2. Duy trì nhất quán: vị trí quy chuẩn, phiên bản đúng nền.
3. Lưu ý thi công: âm/dương/đơn sắc theo chất liệu.
4. Bảo vệ logo: bảo hộ nhãn hiệu, theo dõi xâm phạm.
5. Luôn quan sát, đánh giá: điều chỉnh khi logo không còn truyền đúng ý niệm.

#### 2. Màu sắc

##### Vai trò
Màu là giao tiếp phi ngôn ngữ, đơn giản và dễ tạo cảm xúc hơn logo. Số liệu tham khảo do TUPN tổng hợp (nên kiểm chứng trước khi trích dẫn cho khách): màu tăng nhận diện thương hiệu tới 80% (Loyola University Maryland); 84,7% người được hỏi cho màu là lý do đầu tiên mua; ~90% đánh giá ban đầu về sản phẩm dựa trên màu; quảng cáo màu tăng lượng người đọc tới 40%. Trong các thương hiệu hàng đầu thế giới: xanh dương nhiều nhất (~33%), đỏ (~29%); khoảng 95% chỉ dùng 1–2 màu nhận diện.

Màu thương hiệu có thể là một màu, một cặp, hay một dải nhiều màu (ví dụ một hãng công nghệ dùng bốn màu theo thứ tự "phá luật" để nói sự năng động). Đi ngược quy ước ngành (rau sạch không dùng xanh) vẫn được, nhưng tốn thời gian thuyết phục thị trường hơn.

##### Kiến thức quản trị màu
- **Màu chính và màu bổ trợ:** quy định rõ *khi nào* dùng (bao bì, ấn phẩm, thương hiệu nhánh, văn phòng) và *dùng thế nào* (màu nào cho chữ, cho nền; nền này thì chữ màu gì). Màu chính luôn nổi bật nhất và dùng cho thông tin quan trọng. Ví dụ: chuỗi đồ ăn nhanh đỏ + vàng là chính; xanh lá cho đồ tươi, xanh dương cho đồ uống lạnh.
- **Hệ màu:** CMYK cho in; RGB cho màn hình; HEX cho web. Biết thông số giúp duyệt chủ động.
- **Tỉ lệ màu:** màu chủ đạo ~60% (chi phối không gian), màu cấp hai ~30%, màu nhấn ~10% (tương phản với chủ đạo về sắc độ, quang độ, cường độ, nóng/lạnh; dùng tế nhị). Màu nhấn chỉ nổi khi đặt trên nền tương phản cao.

##### Quản trị màu nhận diện
- **Khắc ghi bằng lặp lại:** liên kết màu–thương hiệu chỉ hình thành khi màu xuất hiện lặp lại nhất quán; mỗi lần một màu thì không ai nhớ.
- **Chính xác thông số:** sai số đến từ mắt người, màn hình không cân chỉnh, và in ấn (giấy, máy, mực, điều kiện, tay nghề). Nguyên tắc: dùng đúng, nhưng không cứng nhắc — màu "đúng" đo trên thành phẩm, nên kiểm soát quy trình in và chỉnh thông số cho khớp bản thiết kế. Dùng đúng hệ màu cho nền tảng. Màu đặc biệt → in thử trước.
- **Tranh chấp với đối thủ:** màu đứng riêng không bảo hộ được; cùng ngành hay trùng màu. Cách khác biệt: chỉnh thông số thành màu riêng (ví dụ cùng xanh dương nhưng C70 M15 Y0 K0 khác C70 M15 Y30 K0); thêm màu thứ cấp; hoặc dựa vào yếu tố khác (logo, họa tiết, phong cách ảnh).
- **Thích ứng bối cảnh:** lắng nghe thị trường (khách có cảm đúng không, nhận diện màu bao nhiêu); thương hiệu già muốn trẻ hóa thì đổi màu là cách thuận tiện.
- **Lăng kính văn hóa:** đỏ: may mắn, tài lộc (VN, Trung Quốc); quyền lực (Ấn Độ); tang tóc (Nam Phi); màu ngày Chủ nhật (Thái Lan). Nghiên cứu văn hóa trước khi mở thị trường.

##### Bí kíp quản trị màu
1. Xác định rõ màu thương hiệu, duy trì ở các điểm chạm.
2. Luôn rà soát thông số màu.
3. Đảm bảo quy chuẩn kết hợp màu chính – bổ trợ.
4. Dùng hệ màu đúng nền tảng.
5. Quan sát, đánh giá tác động màu để điều chỉnh khi cần.

#### 3. Yếu tố đồ họa và họa tiết

##### Bản chất
Thành tố đồ họa cơ bản: nét, chấm, khối hình học; trong nhận diện gọi là họa tiết. Thường **cắt từ một phần logo** hoặc phát triển tương đồng logo. Họa tiết có thể "kéo" cả dòng sản phẩm về một hướng (bao bì mỹ phẩm trước/sau khi có mảng họa tiết từ logo).

##### Dạng và ứng dụng
- *Đường nét / mảng:* ví dụ đường nét đứt lấy từ logo vừa phân vùng nội dung vừa làm điểm nhấn; đường line có điểm nhấn hai đầu từ logo dùng xuyên suốt bộ văn phòng phẩm để phân vùng thông tin.
- *Pattern lặp lại:* nhận diện mạnh, làm điểm nhấn hoặc nền (bao bì sô-cô-la dùng pattern từ logo; mặt trong hộp, giấy gói quà, mặt sau name card).
- *Văn phòng phẩm:* cần trang nhã; họa tiết thay ảnh để tránh rườm rà.
- *Số:* họa tiết trên landing page/website giúp nhận diện mà không cần gắn logo khắp nơi.
- *Template bố cục + họa tiết:* nhanh, tiết kiệm, đồng nhất (ví dụ dải gradient chân trang + bố cục cố định của một ngân hàng) — chỉ nên dùng cho văn bản thông tin chính thống, không cho ấn phẩm cần sáng tạo.

##### Rủi ro
Lạm dụng họa tiết, tỉ lệ bất hợp lý, đặt sai chỗ → nhiễu thông tin, khó đọc. "Muốn mọi thứ nổi bật thì chẳng có gì nổi bật."

##### Hai câu hỏi quản trị
- Họa tiết đã đồng bộ với các yếu tố nhận diện khác chưa? (tính cách, định vị, màu, đường nét, cân đối)
- Họa tiết có cản trở tiếp nhận thông tin không?

##### Bí kíp quản trị họa tiết
1. Đúng quy chuẩn vị trí, kích thước, tần suất.
2. Hài hòa, không lấn át yếu tố chính.
3. Dùng để điều hướng, phân cấp thông tin rành mạch.


---

## [logo-design-vn] SKILL.md

### Thiết kế logo Việt

Một logo tốt kể **một câu chuyện cụ thể bằng một hình đơn giản**, và vẫn sống khi chỉ còn 16 px, một màu, khắc gỗ hay in trên túi kraft. Logo Việt hay hỏng ở hai chỗ: hình là "dấu Việt" dán lên (nón lá, hoa sen, rồng, tre) mà không có câu chuyện, và chữ có dấu bị lệch font hoặc sai chính tả. Skill này chữa cả hai, rồi đóng gói thành bộ file có quy chuẩn.

Nguồn: quy trình thiết kế logo Việt của dự án mã nguồn mở vnlogos (skill `vn-logo`, MIT, © Nguyễn Văn Rin, github.com/RinNguyens/vnlogos) — viết lại, rút gọn, bỏ phụ thuộc vào script riêng để chạy được trên mọi agent; kết hợp quy tắc quản trị logo của bộ skill TUPN.

#### Chọn chế độ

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

#### Quy trình

##### 0. Lấy dữ kiện
Tên chính xác (đúng dấu, hoa thường), ngành, nơi, khách, **câu chuyện thật**, nơi logo sẽ sống, cỡ nhỏ nhất, tài sản sẵn có, ràng buộc. Hỏi tối đa năm câu một lượt theo `references/phong-van-brief.md`; không được trả lời thì tự giả định, ghi rõ, đi tiếp.

Đầu vào hay gặp và cách xử lý:
- **Chỉ có mô tả bằng lời** (không ảnh, không file): vẫn làm được chế độ Thiết kế; chế độ Phê bình thì chỉ nhận xét ý tưởng và nói rõ chưa nhìn thấy logo.
- **Ảnh logo nhỏ, mờ, chụp màn hình:** phê bình được ý tưởng, bóng dáng, màu; không kết luận về mối nối, khoảng chữ, cỡ 16 px — ghi vào "chưa thử".
- **Ảnh do mô hình tạo ảnh sinh ra:** coi là bảng cảm hứng; rút ý tưởng rồi vẽ lại vector, không giao ảnh đó làm logo.
- **Tên pháp nhân dài, tên song ngữ, tên viết tắt** (hay gặp ở B2B, dự án, khu công nghiệp): chốt tên thương mại ngắn dùng trong logo trước khi vẽ — xem mục "Tên dài, song ngữ" trong `references/phong-van-brief.md`.
- **Logo của người khác:** chỉ phê bình để học hỏi; không vẽ lại, không "làm giống".

##### 1. Brief (ghi chú làm việc, không phải sản phẩm giao)
Theo khuôn trong `references/phong-van-brief.md`.

##### 2. Ngành và sáo mòn
Nếu có công cụ tìm kiếm: xem logo cùng ngành, liệt kê sáo mòn cần tránh. Không tìm được thì nói vậy và dùng bảng sáo mòn có sẵn. Hình dùng công trình, vật, hoa văn địa phương → tìm ít nhất ba ảnh thật, ghi dấu nhận diện và bẫy đọc nhầm (`references/phong-cach.md`).

##### 3. Ý tưởng → ba hướng → một
Viết 8–12 ý, mỗi ý một câu; gạch ý sáo mòn; gom thành **ba hướng khác nhau thật sự** (biểu tượng hình / chữ lồng hình hoặc không gian âm / wordmark thuần hoặc huy hiệu). Ba biến thể của một ý không phải ba hướng. Chọn một, nói lý do bằng một câu. Chọn lối tinh giản theo **cỡ nhỏ nhất** (không gian âm, ấn triện, nét cọ chết dưới 48 px → cần bản đơn giản cho favicon).

Chế độ Duyệt: dừng ở đây, đưa ba hướng (SVG nháp đen trắng nếu vẽ được, mỗi hướng một câu chuyện và một mockup nhỏ như favicon/biển hiệu), chờ chọn.

##### 4. Vẽ hai bản gốc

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

##### 5. Màu
Bốn vai: `paper` (nền), `ink` (nét chính, chữ), `brand` (màu nhận diện), `accent` (nhấn, tùy chọn) — mỗi vai có bản sáng và bản tối. Mỗi màu phải kể được **chất liệu** nó lấy từ đâu (`references/mau-chat-lieu.md`). Kiểm tương phản với `paper`: ink ≥ 4,5:1; brand ≥ 3:1; accent ≥ 3:1 nếu vẽ vào master.
```
python3 scripts/contrast.py "#F4ECDF" "#2B211B" "#8A4521" "#C98A2E"   # paper ink brand accent
# thêm --accent-in-master nếu accent có vẽ trong file logo; chạy lại với bộ màu bản tối
python3 scripts/contrast.py --pairs "#FFFFFF" "#F4ECDF" "#2B211B" "#8A4521"   # bảng mọi cặp chữ/nền
```
Không chạy được code: tính tay theo công thức trong `references/mau-chat-lieu.md` và ghi là "ước lượng, chưa đo bằng công cụ". Dưới sàn thì sửa màu (đậm hơn ở bản sáng, sáng hơn ở bản tối), không hạ sàn. Logo phải đứng được ở **một màu**.

##### 6. Dựng bộ phiên bản
Symbol, wordmark, lockup ngang, lockup dọc — mỗi cái ba bản: màu, tối, đơn sắc (`currentColor`). Thêm favicon (bản đơn giản), app icon bo góc, maskable (hình trong vùng an toàn 80%). Chi tiết và quy chuẩn dùng logo trong `references/ban-giao.md`. Có công cụ chạy code thì sinh các bản bằng script/manifest thay vì sửa tay từng file; không có thì xuất SVG trực tiếp và ghi rõ.

##### 7. Thử và sửa (ít nhất hai vòng)
Làm 15 bài thử trong `references/kiem-thu.md` (16 px, một màu, âm bản, lật gương, nheo mắt, chữ cái ngoài ý muốn, mối nối, cạnh đối thủ, lặp lại, nhiều nền, tiếp cận, mắt người địa phương, giống logo có sẵn, in/khắc…). Bài thử bằng mắt cần ảnh render: có công cụ thì xuất PNG ở 16/32/64/512 px rồi nhìn; không có thì ghi bài đó vào "chưa thử". Mỗi vòng ghi ba lỗi nặng nhất (xếp mức Nặng / Vừa / Nhẹ), sửa bản gốc, xuất lại.

##### 8. Giao
Bộ file, quy chuẩn dùng, và **giới hạn** (nhãn hiệu chưa tra, giấy phép font, màu in, văn hóa, bài thử chưa làm).

#### Luật cứng

- Không chép, trace, lật, hay "làm giống" logo của thương hiệu có thật, không ngụ ý liên kết với họ. Cần logo thật (ngân hàng, thương hiệu Việt) để đặt cạnh → lấy từ nguồn chính thức (`references/lay-logo-that.md`).
- Không giao logo sinh từ mô hình tạo ảnh; ảnh AI chỉ làm bảng cảm hứng. Bản gốc là vector vẽ có chủ đích.
- Không chữ Hán, Nôm, Chăm, Khmer khi chưa có người đọc kiểm tra. Không quốc huy, biểu trưng cơ quan nhà nước, biểu trưng UNESCO. Cờ đỏ sao vàng không làm chất độn.
- Không dùng nón lá, hoa sen, rồng, tre, trống đồng làm "dấu Việt" khi chúng không thuộc câu chuyện của khách. Rồng, phượng phải theo một triều cụ thể; họa tiết dân tộc phải đúng dân tộc.
- Không nói đã kiểm nhãn hiệu, giấy phép font hay một bài thử chưa làm.
- Không đăng ký tên miền, nhãn hiệu, tạo tài khoản thay khách.

#### Báo cáo khi xong

Không dán cả khối mã SVG vào câu trả lời nếu đã giao file. Theo thứ tự:
1. **Chế độ và ý tưởng:** một câu logo kể chuyện gì.
2. **File:** danh sách file/phiên bản.
3. **Màu:** tên bảng, chất liệu từng màu, tương phản thấp nhất, ghi chú bản tối.
4. **Chữ:** font, giấy phép, thông số đã dùng.
5. **Đã thử:** bài nào, cỡ nào, kết quả script; bài nào chưa làm.
6. **Giới hạn** và **bước tiếp theo** (tra nhãn hiệu tại ipvietnam.gov.vn, in thử trên chất liệu thật…).

#### Tài liệu kèm theo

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


---

## [logo-design-vn] references/ban-giao.md

### Bàn giao bộ logo và quy chuẩn sử dụng

Phần bộ file phỏng theo vnlogos (`vn-logo/references/giao.md`, MIT); phần quy chuẩn sử dụng do TUPN tổng hợp.

#### Bộ file tối thiểu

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

#### Quy chuẩn sử dụng logo (đưa vào guideline hoặc file HUONG-DAN.md)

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

#### Giới hạn phải nói rõ

- **Chưa phải tra cứu nhãn hiệu.** Trước khi đăng ký hay in số lượng lớn, khách nên tra tại Cục Sở hữu trí tuệ (ipvietnam.gov.vn) và hỏi luật sư. Nhãn hiệu được bảo hộ phải gia hạn định kỳ (thông tin tham khảo: mỗi 10 năm — kiểm lại quy định hiện hành).
- **Giấy phép font:** đã kiểm hay chưa.
- **Tên miền, mạng xã hội:** chưa kiểm, không đăng ký hộ.
- **Bản in:** màu màn hình khác màu in; in thử trên đúng chất liệu (kraft, ly nhựa, vải).
- **Văn hóa:** hình dùng vật/công trình/hoa văn địa phương mà chưa có người địa phương xem thì ghi rõ.
- **Bài thử chưa làm:** liệt kê.


---

## [logo-design-vn] references/chu-viet.md

### Chữ tiếng Việt trong logo và nhận diện

Phỏng theo vnlogos (`vn-logo/references/chu-viet.md`, MIT), bổ sung quy tắc font của bộ skill TUPN.

#### Chọn font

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

#### Dấu

- Dấu không chạm chữ dòng trên/dưới. Chữ hoa dấu chồng (Ấ Ầ Ẩ Ẫ Ậ Ế Ề Ể Ễ Ệ Ố Ồ Ổ Ỗ Ộ Ắ Ằ Ẳ Ẵ) cao vượt đường đỉnh chữ hoa; dấu nặng (Ạ Ệ Ị Ọ Ụ Ỵ) thò xuống dưới đường chân chữ. Vì vậy: tính vùng an toàn và khung cắt (viewBox, avatar tròn, app icon) theo **hộp bao cả dấu**, không theo thân chữ; tên hai dòng cần giãn dòng rộng hơn tên không dấu.
- Căn giữa theo chiều dọc bằng mắt theo thân chữ: căn theo hộp bao có dấu thì chữ trông tụt xuống.
- Dấu hỏi và ngã phải phân biệt được ở cỡ nhỏ nhất của wordmark (nheo mắt ở 16–24 px chiều cao chữ).
- Râu của ơ, ư gắn vào thân chữ, không lơ lửng.
- Chữ tự vẽ: dấu cùng độ dày nét và góc với chữ.
- **Giữ chấm trên của chữ i thường, kể cả khi có dấu nặng (ị).** Biến dấu nặng thành chấm màu mà dùng chữ ı không chấm thì người đọc thấy thiếu dấu ("Dıch"). Các dấu ngồi trên đầu (í, ì, ỉ, ĩ) thay chỗ dấu chấm như trong font. Mọi chỗ cách điệu dấu: so từng chữ với tên gõ bằng font gốc.
- **Không bỏ dấu cho gọn** trừ khi khách chủ động chọn tên không dấu (ra nước ngoài); khi đó vẫn giữ bản có dấu cho thị trường trong nước và hỏi trước.

#### Chuyển chữ thành path

File giao không chứa `<text>`: máy người xem không có font thì chữ đổi kiểu, dấu lệch.
- Chuẩn hóa văn bản về Unicode NFC trước (ví dụ "ớ" là một ký tự dựng sẵn, không phải o + dấu tổ hợp).
- Công cụ: trình vẽ vector (Illustrator/Figma/Inkscape "Create outlines"/"Object to path"); hoặc nếu chạy được code: `python3 scripts/text_to_path.py --font Font.ttf --text "Tên" --out wordmark.svg` (cần fontTools; có `--tracking`, `--kern`, `--wght` cho font biến thiên). Script từ chối ghi file nếu font thiếu chữ.
- Không có cả hai: giao bản nháp còn `<text>` và nói rõ "chưa outline" (xem SKILL.md bước 4). Không tự bịa tọa độ path cho chữ.
- Nhiều công cụ không áp kern của font khi outline: chỉnh tracking cả từ và kerning từng cặp bằng mắt ở cỡ lớn và nhỏ.
- Lưu "bản chữ sống": font, cỡ, tracking, kerning — để sửa sau ra đúng như cũ.

#### Chính tả và cách viết

- Tên riêng viết hoa theo cách khách dùng: Phở Thìn, Bánh Mì Phượng, Hội An. Không "HÀ NỘi", không "Ha Noi" khi khách không yêu cầu.
- Kiểm từng chữ có dấu trên bản render cuối, so với tên khách viết.
- Thư pháp chữ Quốc ngữ là lựa chọn bản sắc Việt tốt hơn chữ Hán/Nôm chưa kiểm.

#### Hai chỗ dễ đọc nhầm

- Ghép chữ với hình (chữ P thành cái phin, chữ H thành Tháp Rùa): che hình đi vẫn đọc được tên, che tên đi vẫn nhận ra hình.
- Chữ chạy trên cung tròn (con dấu): dấu bị xoay, dễ thành vết bẩn.

#### Quy chuẩn chữ trong nhận diện (để ghi vào guideline)

- Typeface chính + quy định vai: in hoa/đậm cho tiêu đề, thường/nghiêng cho nội dung.
- Font thay thế cho PowerPoint, email, web khi font chính không có (chọn font tương đồng, phổ biến, đủ dấu Việt).
- Quy cách: cỡ chữ theo tỉ lệ tiêu đề–thân–ghi chú; leading, tracking cụ thể.
- Gửi in: kèm font hoặc chuyển outline; gửi tài liệu: xuất PDF.


---

## [logo-design-vn] references/kiem-thu.md

### Bài thử, bảng điểm và cách ghi kết quả

Phỏng theo vnlogos (`vn-logo/references/kiem-thu.md`, MIT).

Script kiểm được phần máy kiểm (cấu trúc SVG, tương phản, độ phủ chữ Việt). Ý tưởng, độ đọc ở cỡ nhỏ, độ giống logo khác phải thử bằng mắt. Làm ít nhất **hai vòng**: mỗi vòng ghi ba lỗi nặng nhất, sửa bản gốc, xuất lại, thử lại. Quá vòng ba chưa ổn thì báo người dùng.

Agent không render được ảnh thì nói rõ bài nào chưa làm được bằng mắt, không tự nhận "đã kiểm 16 px".

**Script kiểm được gì:** `svg_lint.py` đọc cả thuộc tính trực tiếp, `style="..."` và giá trị thừa kế từ nhóm cha; báo lỗi với chữ chưa outline, ảnh nhúng, gradient, filter, mask, clipPath, stroke, transform; cảnh báo với độ trong suốt, số lẻ dài, path quá dài, quá 4 màu, hình không khai fill, bản `mono` còn màu cứng, symbol không vuông (`--strict` để coi cảnh báo là lỗi). Path nhiều đường con phải khai `fill-rule`: `evenodd` cho hình khoét lỗ, `nonzero` cho chữ outline từ font. `contrast.py` đo tương phản; `vn_glyphs.py` kiểm font có đủ chữ.

**Xếp mức lỗi** (dùng chung cả bộ skill): **Nặng** — logo không dùng được hoặc gây rủi ro (không đọc được ở cỡ dùng thật, sai chính tả/dấu, giống logo có sẵn, hình bị đọc thành thứ phản cảm, dưới sàn tương phản); **Vừa** — dùng được nhưng yếu rõ (mối nối, khoảng chữ, bản tối, lockup chưa cân); **Nhẹ** — tinh chỉnh.

#### 15 bài thử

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

#### Bảng điểm (chế độ Phê bình hoặc sau vòng cuối)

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

#### Ghi kết quả

```
Đã thử:   <bài, cỡ, nền>
Script:   svg_lint <số lỗi>/<cảnh báo>; contrast thấp nhất <x:1>; vn_glyphs <đủ/thiếu>
Ảnh đã nhìn: <đường dẫn render/preview>
Chưa thử: <bài nào và vì sao>
```


---

## [logo-design-vn] references/lay-logo-that.md

### Lấy logo thương hiệu Việt có thật (vnlogos.com)

Khi cần đặt logo của ngân hàng, ví điện tử, thương hiệu Việt, món ăn, icon tỉnh thành vào sản phẩm (trang thanh toán, mục đối tác, dải logo khách hàng) hoặc chỉ để so sánh trong bài thử "cạnh đối thủ" — **lấy file chính thức, không vẽ lại**.

#### vnlogos là gì
Thư viện mở logo Việt Nam (MIT cho mã, dữ liệu, icon món ăn, line icon): logo ngân hàng, thương hiệu, món ăn, line icon tỉnh thành và di sản, logo công nghệ. Có npm package, component React/Vue/Svelte, CDN, API, MCP server và Agent Skills. Trang: https://vnlogos.com — mã nguồn: https://github.com/RinNguyens/vnlogos — mục lục cho AI: https://vnlogos.com/llms.txt

#### Cách dùng nhanh

```bash
npx vnlogos list <từ khóa> --json      # tìm id (không dấu, gạch nối: phuc-long, bun-bo-hue; ngân hàng mã ngắn: vcb, tcb, mbb)
npx vnlogos info <id> --json           # màu, website, file và link CDN
npx vnlogos add vcb highlands          # sinh component cho React/Vue/Svelte
```

- Không đoán id: luôn tra. `hasFile: false` nghĩa là chưa có file — nói vậy, đừng tự vẽ; gợi ý gửi yêu cầu tại https://vnlogos.com/request/
- HTML thuần/email: dùng link CDN jsDelivr ghim phiên bản lấy từ `info --json`.
- Python: `pip install vnlogos`. MCP cho agent: `claude mcp add vnlogos -- npx -y vnlogos mcp` (công cụ: search, info, add, match).
- API không cần key: `https://vnlogos.com/meta.json` (danh mục, có màu thương hiệu), `https://vnlogos.com/api/match?q=...` (khớp tên giao dịch sao kê với thương hiệu).
- Line icon 24 px, nét 1,75, vẽ bằng `currentColor`: dùng component hoặc SVG inline để đổi màu.
- Bộ skill vẽ của vnlogos (vn-logo, vn-icon, vn-motion): `npx skills add RinNguyens/vnlogos` — dùng khi cần script dựng bộ file logo đầy đủ.

#### Quy tắc pháp lý và đạo đức

- Logo ngân hàng, thương hiệu, công nghệ **vẫn là nhãn hiệu của chủ sở hữu**, không đi kèm giấy phép. Chỉ dùng để **nhận diện** đúng ngân hàng/thương hiệu đó (cạnh phương thức thanh toán, giao dịch, danh sách đối tác), dùng nguyên bản, cỡ vừa phải, theo brand guideline của chủ sở hữu.
- Không vẽ lại, đổi phong cách, ghép thành dấu mới, hay dùng để ngụ ý được bảo trợ/hợp tác.
- Liệt kê đối tác/khách hàng cần có sự đồng ý của họ trong thực tế.
- Không dùng logo thật làm nguyên liệu tạo logo mới.
- Bộ tranh tỉnh thành màu (bản Pro) là bộ trả phí, không có trong gói mở — không tìm cách tái tạo.


---

## [logo-design-vn] references/mau-chat-lieu.md

### Màu từ chất liệu Việt và kiểm tương phản

Phỏng theo vnlogos (`vn-logo/references/mau.md`, MIT), bổ sung quy tắc chọn và quản trị màu của bộ skill TUPN.

Màu đúng là màu kể được nó lấy từ đâu. "Đỏ son của cửa đình", "nâu cà phê rang bơ", "chàm vải Tày" đứng vững; "xanh tím công nghệ" là hàng đại trà.

#### Bốn vai màu (mỗi vai có bản sáng và bản tối)

| Vai | Dùng cho | Ghi chú |
|---|---|---|
| `paper` | nền chính | giấy, gỗ, vải nền; không nhất thiết trắng |
| `ink` | nét, chữ, khối chính | thường nâu đen hoặc chàm đậm, ít khi đen tuyền |
| `brand` | màu nhận diện | màu người ta nhớ; một màu |
| `accent` | nhấn | tùy chọn, dùng ít |

Bản tối không phải đảo màu: `ink` thành màu sáng giấy, `brand` sáng lên một bậc, `paper` là nâu đen ấm hoặc chàm đêm thay vì #000.

#### Ba hướng chọn màu thương hiệu
1. Theo màu phổ biến của ngành — dễ nhưng khó khác biệt.
2. Theo nguyên liệu/chất liệu sản phẩm.
3. Theo tính cách thương hiệu và khách hàng — mở nhất. Kết hợp 3 với 1 hoặc 2 là tốt nhất.

Kiểm thêm: đặt cạnh đối thủ trực tiếp; nếu trùng, chỉnh thông số hoặc thêm màu thứ cấp. Kiểm ý nghĩa văn hóa (đỏ: may mắn ở VN nhưng tang tóc ở một số nơi).

#### Bảng chất liệu Việt (điểm xuất phát — đối chiếu ảnh thật trước khi chốt mã)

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

#### Sàn tương phản (WCAG, đo với `paper` ở cả hai chế độ)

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

#### Luật

- 1–2 màu chính, 1 màu nhấn; symbol + wordmark tối đa 4 màu, tốt nhất 3. (Số liệu tham khảo do TUPN tổng hợp: ~95% thương hiệu hàng đầu chỉ dùng 1–2 màu nhận diện.)
- Không gradient trang trí, bóng đổ, ánh kim, glow trong logo chính.
- Logo phải đứng được ở **một màu**: không hình nào chỉ phân biệt nhờ màu; hai mảng khác màu sát nhau cần khe thở hoặc khoét evenodd.
- Đỏ + vàng là màu quốc kỳ: đỏ trên vàng hay sao vàng trên đỏ dễ đọc thành biểu tượng quốc gia — dùng có chủ ý.
- Màu tín ngưỡng (vàng hoàng lưu ly, đỏ đền phủ) dùng cho thương mại thì cân nhắc và nói với khách.

#### Mã màu để giao

Mỗi màu ghi: tên + chất liệu, HEX, RGB, và nếu có thì CMYK, Pantone gần nhất. Nói rõ CMYK/Pantone chuyển từ màn hình là **ước lượng**, phải in thử trên chất liệu thật. Tỉ lệ dùng trong ấn phẩm gợi ý: chủ đạo ~60%, cấp hai ~30%, nhấn ~10%.


---

## [logo-design-vn] references/phong-cach.md

### Dạng logo, lối tinh giản và bẫy văn hóa

Phần lối tinh giản và bẫy văn hóa phỏng theo vnlogos (`vn-logo/references/phong-cach.md`, `vn-icon/references/bai-hoc.md`, MIT). Phần dạng logo do TUPN tổng hợp.

#### Ba dạng logo

| Dạng | Ví dụ kiểu | Mạnh | Yếu |
|---|---|---|---|
| Logo chữ (wordmark/lettermark) | tên đầy đủ cách điệu, hoặc viết tắt | đọc được tên ngay; hợp thương hiệu mới | cần font tốt và chữ Việt chuẩn |
| Logo biểu tượng | chỉ hình | gọn, đẹp ở cỡ nhỏ, vượt ngôn ngữ | cần thời gian dài để khách nhớ |
| Logo kết hợp | biểu tượng + chữ (tách hoặc lồng), có thể kèm tagline | linh hoạt nhất | phải có quy định khi nào tách |

Tagline không phải logo; bỏ ở cỡ nhỏ.

#### Sáu lối tinh giản — chọn theo cỡ dùng nhỏ nhất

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

#### Bẫy Trung Hoa / Nhật Bản

- Chấm tròn đỏ cạnh nét cọ = mặt trời kiểu Nhật. Vòng tròn một nét = ensō Thiền tông.
- Hai nét ngang trên hai cột = cổng torii. Mái Việt vểnh **hai đầu**, nóc gần phẳng, chỉ cong ở đầu đao.
- Nét cọ mái võng sâu ở giữa → trông như cái bát.
- Mái vút gắt, bầu hồ lô trên nóc, cửa vòm tròn giữa mặt tiền = chùa kiểu Trung Hoa chung chung.
- Đèn lồng đỏ tròn, thuyền mành buồm kiểu Trung Hoa không phải dấu Việt mặc định.
- Bản sắc Việt của lối nét cọ: thư pháp chữ Quốc ngữ, tranh Đông Hồ, Hàng Trống — đừng mượn thủy mặc Trung Hoa hay thiền họa Nhật.

#### Hình dễ đọc nhầm ở cỡ nhỏ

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

#### Đúng với vật thật

- Vẽ *một vật, một nơi, một thời điểm*: "chùa Một Cột" (đài vuông **một mái** trên một cột giữa hồ), không phải "một ngôi chùa".
- Số đếm được (tầng mái, gian, nhịp cầu, cột) phải đúng ảnh.
- Trí nhớ chung hay sai; ảnh có ngày chụp đáng tin hơn lời tả.
- Ở cỡ nhỏ, cận cảnh một đạo cụ đặc trưng thắng toàn cảnh nhiều vật li ti.
- Sáng tối trước màu: chủ thể phải tách nền ở bản đen trắng.


---

## [logo-design-vn] references/phong-van-brief.md

### Phỏng vấn, brief và sáo mòn

Logo dựa trên câu chuyện có thật thì khó thành hàng đại trà. Mục tiêu là tìm câu chuyện, không phải hỏi "bạn thích màu gì".

#### Hỏi gì (tối đa 5 câu một lượt, bỏ câu người dùng đã trả lời)

1. **Tên chính xác:** viết hoa thế nào, có dấu không, có tên phụ không ("Phin Sớm", không phải "PHIN SOM" trừ khi khách muốn).
2. **Bán gì, cho ai, ở đâu:** quán phở ngõ chợ khác chuỗi phở trong trung tâm thương mại.
3. **Câu chuyện thật:** năm mở, người sáng lập, nghề làng, con sông, món gốc, vật dụng gắn với họ (cái phin, gánh hàng, nồi đồng, khung cửi).
4. **Khác đối thủ ở đâu**, đối thủ trông ra sao.
5. **Logo sống ở đâu:** biển hiệu, ly giấy, túi, app, favicon, con dấu, đồng phục, khắc gỗ, thêu; cỡ nhỏ nhất.
6. **Đã có gì:** logo cũ, màu, font, ảnh cửa hàng; đổi hẳn hay giữ nét cũ.
7. **Ràng buộc:** chi phí in (một màu rẻ hơn), font đã mua, cần tiếng Anh, màu cần tránh và lý do.

#### Tên dài, song ngữ, viết tắt (hay gặp ở B2B, dự án, khu công nghiệp)

Tên pháp nhân kiểu "Công ty Cổ phần Đầu tư …" hay "Cụm công nghiệp … – …" không nhét vừa một logo đọc được ở cỡ nhỏ. Chốt với khách trước khi vẽ:

- **Tên thương mại ngắn** dùng trong logo (1–3 từ). Tên pháp nhân đầy đủ để cho văn bản, chân trang, con dấu — không nằm trong lockup chính.
- **Mô tả loại hình** ("Khu công nghiệp", "Industrial Park", "Investment") là dòng phụ: cỡ nhỏ hơn, bỏ được ở kích thước tối thiểu, giống tagline.
- **Song ngữ:** chọn một ngôn ngữ chính cho lockup; bản ngôn ngữ kia là lockup riêng cùng cấu trúc, không xếp chồng hai thứ tiếng ngang hàng. Tên riêng tiếng Việt giữ dấu ở bản trong nước; bản quốc tế có bỏ dấu hay không là quyết định của khách — hỏi, đừng tự bỏ.
- **Viết tắt:** chỉ dùng chữ cái đầu làm biểu tượng khi khách thật sự được gọi bằng tên tắt; kiểm chuỗi chữ cái không trùng thương hiệu lớn cùng ngành và không đọc thành từ nhạy cảm.
- **Dự án thuộc một chủ đầu tư:** hỏi quan hệ với logo công ty mẹ (đứng riêng, hay luôn kèm chữ ký "phát triển bởi …") để dựng sẵn lockup đồng thương hiệu.
- Khách B2B đọc logo trên hồ sơ năng lực, biển cổng, bản đồ quy hoạch, slide, chữ ký email, văn bản in đen trắng và bản fax/scan: bản **một màu** và bản **ngang** phải tốt trước tiên.

#### Khuôn brief

```
Tên:            <đúng dấu, đúng hoa thường>
Ngành, nơi:     <bán gì, ở đâu>
Khách:          <ai, vì sao họ đến>
Câu chuyện:     <một câu, có thật>
Vật gắn với họ: <đồ vật, nghề, nơi chốn cụ thể có thể thành hình>
Khác đối thủ:   <một câu>
Tính cách:      <3–5 tính từ cụ thể>
Sống ở đâu:     <bề mặt; cỡ nhỏ nhất>
Ràng buộc:      <in ấn, font, màu, chữ>
Giả định:       <tự chọn vì chưa được trả lời>
Sáo mòn ngành:  <xem bảng>
```

#### Sáo mòn theo ngành (khởi điểm khi không tra cứu được)

| Ngành | Tránh |
|---|---|
| Cà phê | hạt cà phê, khói cuộn hình chữ S, ly có trái tim, cốc mang đi chung chung |
| Phở, bún, quán ăn Việt | đôi đũa cắm tô (đũa cắm bát là điềm cúng người chết), khói ba sợi, nón lá trên tô, rồng |
| Trà | lá trà ba lá, ấm trà kiểu Trung Hoa, vòng ensō |
| Homestay, du lịch | nón lá, ruộng bậc thang chung chung, mặt trời lặn sau núi, máy bay giấy |
| Nông sản, sạch, xanh | chiếc lá, giọt nước, mầm hai lá, bàn tay nâng cây |
| Công nghệ, app | chữ cái lồng swoosh, quả địa cầu, mạch điện, tia chớp |
| Thời trang | chữ cái đan nhau rỗng nghĩa, kim chỉ, móc áo |
| Thủ công, làng nghề | hoa sen, tre, rồng làm "dấu Việt" mà không có câu chuyện |
| Sự kiện, lễ hội | đèn lồng đỏ kiểu Trung Hoa, pháo hoa, cờ đỏ sao vàng làm chất độn |
| Bất động sản, khu công nghiệp | mái nhà tam giác, tòa tháp chung chung, mũi tên đi lên, bàn tay bắt nhau, bánh răng, ống khói, quả địa cầu có vòng quỹ đạo |
| Giáo dục, đào tạo, công cụ học | mũ cử nhân, quyển sách mở, bóng đèn, cây bút chì |

Một sáo mòn chỉ được dùng khi nó là **vật thật của chính khách** và vẽ **cụ thể** (chiếc phin nhôm của quán, không phải "một cốc cà phê").

#### Từ câu chuyện tới hình

1. Viết 10–20 hình ảnh liên quan câu chuyện (vật, động tác, nơi chốn, chữ cái).
2. Gạch những cái nằm trong cột sáo mòn.
3. Phác 8–12 ý, mỗi ý một câu ("đĩa phin nhìn ngang, ly sữa đá hai lớp phía dưới").
4. Gom thành **ba hướng thật sự khác nhau**, mỗi hướng một kiểu dấu: biểu tượng hình; chữ cái lồng hình hoặc không gian âm; wordmark thuần hoặc huy hiệu.
5. Chọn một, lý do một câu.


---

## [brand-guideline-vn] SKILL.md

### Soạn brand guideline

Guideline tốt giúp **người không phải designer** (nhân viên, đại lý, nhà in, agency mới) dùng nhận diện đúng mà không cần hỏi lại. Vì vậy nó phải cụ thể (có số đo, mã màu, ví dụ đúng/sai), ngắn gọn ở phần hay dùng, và nói rõ chỗ nào được linh hoạt. Thuộc bộ skill Thiết kế & Nhận diện thương hiệu TUPN; phần quy chuẩn bàn giao logo có tham khảo vnlogos (MIT).

#### Chọn chế độ

| Chế độ | Khi nào | Đầu ra |
|---|---|---|
| **Guideline đầy đủ** (mặc định) | có logo + màu + font, cần tài liệu quy chuẩn | tài liệu theo khung 12 phần |
| **Quick guide 1 trang** | cho đại lý, nhà in, nhân viên mới | 1 trang: logo, vùng an toàn, cỡ tối thiểu, màu, font, 6 điều cấm |
| **Chuẩn hóa guideline cũ** | guideline rời rạc, thiếu, lỗi thời, hoặc bằng tiếng Anh cần bản Việt | bảng rà soát theo khung 12 phần (Có / Thiếu / Mâu thuẫn / Lỗi thời) + bản viết lại; giữ nguyên mọi số đo, mã màu gốc, ghi lịch sử phiên bản |
| **Design tokens** | cần cho web/app | `tokens.json` + CSS variables từ `assets/tokens-template.json` |
| **Phụ lục riêng** | thêm thương hiệu nhánh, dự án, bản song ngữ, bộ quy chuẩn cho một điểm chạm | phụ lục bám tài liệu lõi, chỉ nêu phần khác |

Câu đầu nói chế độ và định dạng sẽ giao (tài liệu, slide, markdown…). Nếu môi trường có công cụ tạo tài liệu/slide, dùng nó; không thì giao markdown có cấu trúc rõ để dàn trang sau.

#### Quy trình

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

#### Nguyên tắc viết

- **Cụ thể, đo được:** "vùng an toàn bằng chiều cao chữ H của wordmark", "tối thiểu 24 mm in / 120 px màn hình", không "để logo thoáng".
- **Mỗi quy tắc kèm lý do một dòng:** người làm theo dễ nhớ và biết khi nào được linh hoạt.
- **Đúng/sai bằng ví dụ:** mỗi phần quan trọng có "Nên" và "Không nên".
- **Phân tầng tuân thủ:** *bắt buộc* (logo, màu chính, font chính ở ấn phẩm quy chuẩn) — *khuyến nghị* (bố cục, ảnh) — *linh hoạt* (ấn phẩm chiến dịch, mùa lễ hội).
- **Tiếng Việt chuẩn, thuật ngữ có kèm tiếng Anh lần đầu** (vùng an toàn – clear space; giãn dòng – leading); dùng một từ cho một khái niệm trong cả tài liệu (bảng thuật ngữ ở mục 12 của mẫu).
- **Quy tắc riêng cho chữ Việt là bắt buộc**, không phải phụ lục: đủ dấu, font đủ chữ, giãn dòng theo chữ có dấu, không cắt dấu, cách viết số và ngày — vì đây là lỗi người dùng guideline phạm nhiều nhất.
- **Viết cho người dùng, không cho designer khoe:** phần hay tra nhất (logo, màu, font) đặt đầu và ngắn.
- **Không hứa pháp lý:** phần bảo hộ nhãn hiệu chỉ mang tính tham khảo.

#### Checklist trước khi giao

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

#### Tài liệu kèm theo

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


---

## [brand-guideline-vn] references/khung-guideline.md

### Khung brand guideline 12 phần

Mỗi phần: mục đích — nội dung bắt buộc — lỗi hay gặp. Khung do TUPN tổng hợp quanh 6 yếu tố nhận diện và ứng dụng linh hoạt; phần quy chuẩn bàn giao logo có tham khảo vnlogos (MIT).

#### 1. Giới thiệu và cách dùng tài liệu
- Mục đích tài liệu, ai cần đọc, phiên bản, ngày, đầu mối liên hệ duyệt.
- Phân tầng: bắt buộc / khuyến nghị / linh hoạt.

#### 2. Thương hiệu
- Sứ mệnh, giá trị, định vị (một câu), khách hàng mục tiêu.
- Tính cách: 3–5 tính từ, kèm "là / không là" (ví dụ: *thân thiện* — không suồng sã).
- Lợi ích lý tính và cảm tính chính.
- Giọng điệu ngắn (nếu có) — để chữ và hình cùng một tính cách.
*Vì sao:* phần chìm của tảng băng; mọi quy tắc phía sau dựa vào đây.

#### 3. Logo
- Câu chuyện/ý nghĩa logo (ngắn).
- Dạng logo (chữ / biểu tượng / kết hợp) và **các phiên bản**: đầy đủ ngang, dọc, biểu tượng, wordmark, có/không tagline, màu, đơn sắc đen, đơn sắc trắng (âm bản).
- Lưới dựng và tỉ lệ (minh họa).
- **Vùng an toàn**: theo một đơn vị từ chính logo (ví dụ chiều cao chữ đầu).
- **Kích thước tối thiểu**: từng phiên bản, cho in (mm) và màn hình (px); tagline bỏ ở cỡ nhỏ; favicon dùng biểu tượng giản lược.
- **Màu và nền**: bảng nền được phép cho từng phiên bản; quy định trên nền ảnh (độ tương phản, lớp phủ).
- **Vị trí ưu tiên** trên ấn phẩm in, web, slide.
- **Sai cách dùng**: kéo méo; xoay; đổi màu ngoài bảng; thêm bóng/viền/glow/hiệu ứng; đặt trên nền rối không vùng đệm; đổi vị trí biểu tượng và chữ; dùng riêng một phần khi không được phép; đổi font chữ trong logo; viền khung quanh logo; dùng bản ảnh mờ, vỡ.
- **Thi công**: âm/dương/đơn sắc theo chất liệu (gỗ, kim loại, kính, vải, thêu); cỡ khắc tối thiểu.
- **Đồng thương hiệu** (co-branding): khoảng cách (tối thiểu một vùng an toàn), cân theo kích thước quang học, đường phân cách; dải nhiều logo dùng bản đơn sắc; thương hiệu nhánh/dự án quy định chữ ký thương hiệu mẹ.
- **Tên thương hiệu trong câu chữ**: viết hoa thế nào, có được viết tắt không, tên ở bản tiếng Anh; không tự gõ lại tên bằng font khác để thay logo.
*Lỗi hay gặp:* chỉ có một file PNG; không có bản đơn sắc; không quy định cỡ tối thiểu.

#### 4. Màu sắc
- Màu chính (1–2) và màu bổ trợ (giới hạn số lượng), có tên + nguồn cảm hứng/chất liệu.
- Mã: HEX, RGB, CMYK, Pantone (nếu có); ghi chú CMYK/Pantone là ước lượng cần in thử.
- **Tỉ lệ dùng** gợi ý: chủ đạo ~60%, cấp hai ~30%, nhấn ~10%.
- **Kết hợp được phép**: bảng màu chữ nào trên nền nào, kèm tương phản đo được (chữ thường ≥ 4,5:1; chữ lớn từ khoảng 18 pt hoặc 14 pt đậm, và hình đồ họa ≥ 3:1). Đo bằng `scripts/contrast.py --pairs`, hoặc tính tay: mỗi kênh R, G, B chia 255 được c; c′ = c/12,92 nếu c ≤ 0,04045, ngược lại ((c + 0,055)/1,055)^2,4; độ sáng L = 0,2126·R′ + 0,7152·G′ + 0,0722·B′; tương phản = (L sáng + 0,05)/(L tối + 0,05). Tính tay thì ghi "ước lượng".
- Bảng màu theo mục đích (nếu có): bao bì, chiến dịch, thương hiệu nhánh, văn phòng; ví dụ màu phụ theo dòng sản phẩm.
- Bản tối (dark mode) cho số.
*Vì sao:* màu tăng nhận diện mạnh nhưng chỉ khi lặp lại đúng sắc độ.

#### 5. Chữ (typography)
- Typeface chính: tên, độ đậm, giấy phép, nơi tải; đủ dấu tiếng Việt.
- Font phụ (nếu có) và **font thay thế** cho PowerPoint, email, web, văn bản chính thống.
- Vai trò: tiêu đề, phụ đề, khẩu hiệu, nội dung, chú thích, số liệu.
- Quy cách: thang cỡ chữ theo tỉ lệ; leading (ví dụ 130–150% cho nội dung tiếng Việt, 120% trở lên cho tiêu đề); tracking; căn lề; hoa/thường.
- **Quy tắc chữ tiếng Việt** (nên có trong mọi guideline dùng ở Việt Nam):
  - luôn viết đủ dấu; trường hợp ngoại lệ (tên miền, tên file, bản quốc tế) nêu rõ;
  - font chính và font thay thế phải đủ chữ Việt ở mọi độ đậm được quy định; nêu dấu hiệu nhận biết lỗi thiếu chữ (chữ có dấu khác kiểu, ô vuông) và cách xử lý;
  - giãn dòng tính theo chữ có dấu chồng (Ấ, Ễ, Ộ) và dấu nặng; dấu không chạm dòng khác, không bị mép khung, nút, ảnh cắt;
  - in hoa toàn bộ chỉ cho tiêu đề ngắn; không bóp, kéo chữ;
  - không ngắt dòng giữa tên riêng, cụm từ ghép, số và đơn vị; không gạch nối cuối dòng;
  - cách viết số tiền, ngày giờ, số điện thoại, viết hoa tên riêng, cách đặt dấu thanh (chọn một kiểu);
  - song ngữ: ngôn ngữ chính/phụ, cách phân biệt, vị trí, cách viết tên thương hiệu ở từng ngôn ngữ; font đi kèm cho hệ chữ khác (Trung, Hàn, Nhật) nếu dùng.
- Ví dụ trình bày mẫu (một đoạn tiếng Việt thật có đủ loại dấu, không dùng chữ giả Latin).
- Lưu ý in ấn (gửi font/outline) và gửi tài liệu (PDF).

#### 6. Họa tiết và yếu tố đồ họa
- Nguồn gốc (tách từ logo/phát triển tương đồng), các dạng (đường nét, mảng, pattern).
- Quy định vị trí, kích thước, tần suất, màu; vùng không được đặt (sau chữ nội dung).
- Nên/không nên: không lấn át thông tin, dùng để phân vùng và dẫn mắt.

#### 7. Hình ảnh
- Loại hình: ảnh chụp và/hoặc minh họa, icon.
- Ảnh chụp: tinh thần/chủ đề (sản phẩm, lifestyle, con người, doanh nghiệp); bố cục (độ sâu, góc, khoảng chừa chữ); màu ảnh (tông, bão hòa, "nháy" màu thương hiệu); điều kiện chụp đồng nhất.
- Minh họa: cách thể hiện (hình học, nét, mảng), hiệu ứng (phẳng, bóng 45°…), màu.
- Icon: lưới, độ dày nét, góc bo.
- Nên/không nên: ảnh vỡ, ảnh stock rập khuôn, filter lệch tông, chi tiết màu đối thủ.

#### 8. Bố cục và lưới
- Lưới cho các khổ chính (A4, A5, vuông 1:1, 4:5, 9:16, 16:9).
- Vị trí và kích thước logo trên từng khổ.
- Phân cấp chữ trong bố cục (tiêu đề – nội dung – thông tin bổ sung).
- **Template** cho ấn phẩm quy chuẩn (văn bản, slide, thông cáo); **bố cục cơ bản** cho ấn phẩm chiến dịch.

#### 9. Ứng dụng
Mẫu ứng dụng có chú thích số đo cho các điểm chạm chính (xem `ung-dung-diem-cham.md`): văn phòng phẩm, số, biển hiệu – không gian, phương tiện, bao bì, đồng phục, vật phẩm.

#### 10. Linh hoạt có kiểm soát
- Khi nào dùng biểu tượng một mình, khi nào không cần logo.
- Tài trợ/đồng thương hiệu: chọn phiên bản theo nền chương trình.
- Thay áo mùa lễ hội (Tết, Giáng sinh, kỷ niệm): được thêm gì, giữ gì.
- Ấn phẩm chiến dịch được phá template tới đâu; luôn giữ ít nhất một tín hiệu nhận diện mạnh.
- Thương hiệu nhánh: quan hệ với thương hiệu mẹ.

#### 11. Quy trình quản trị
- Đầu mối duyệt; quy trình: brief → thiết kế → duyệt nhận diện → in thử/kiểm trên thiết bị → ký duyệt → sản xuất.
- In ấn: hệ màu, in thử, duyệt màu tại xưởng, lưu mẫu chuẩn; sai lệch chấp nhận.
- Lưu trữ file: thư mục, định dạng (SVG/AI/EPS/PDF cho in; PNG/SVG cho số), quy ước đặt tên.
- Bảo hộ nhãn hiệu (tham khảo): đã đăng ký chưa, gia hạn, theo dõi xâm phạm.
- Lịch rà soát guideline định kỳ.

#### 12. Phụ lục
- Bảng tra nhanh mã màu, font, kích thước.
- Danh sách file tải về.
- Thuật ngữ Việt–Anh (bảng dùng chung ở dưới).
- Lịch sử phiên bản: phiên bản, ngày, thay đổi gì, ai duyệt.

##### Thuật ngữ dùng thống nhất (cả bộ skill dùng cùng cách gọi)

| Tiếng Việt | Tiếng Anh | Ghi chú |
|---|---|---|
| vùng an toàn | clear space | còn gọi "khoảng cách an toàn" |
| kích thước tối thiểu | minimum size | riêng cho in (mm) và màn hình (px) |
| biểu tượng / chữ logo | symbol / wordmark | |
| bố cục logo ngang / dọc | horizontal / stacked lockup | |
| bản đơn sắc | monochrome | một màu |
| âm bản | reversed, negative | logo sáng trên nền tối |
| họa tiết, yếu tố đồ họa | graphic element, pattern | |
| màu chính / bổ trợ / nhấn | primary / secondary / accent | |
| giãn dòng / giãn chữ / chỉnh cặp chữ | leading / tracking / kerning | |
| font thay thế | fallback font | dùng khi font chính không có |
| ấn phẩm quy chuẩn | standard collateral | văn phòng phẩm, website, profile: tuân thủ chặt |
| ấn phẩm chiến dịch | campaign material | linh hoạt có kiểm soát |
| điểm chạm | touchpoint | |
| đồng thương hiệu | co-branding | |

#### Gợi ý độ dài
- Thương hiệu nhỏ: 12–20 trang (gộp 2+8, 6+7, 10+11).
- Doanh nghiệp vừa: 25–40 trang.
- Tập đoàn/đa nhánh: tài liệu lõi + phụ lục theo nhánh/điểm chạm.


---

## [brand-guideline-vn] references/ung-dung-diem-cham.md

### Ứng dụng theo điểm chạm

Quy tắc ngắn cho phần "Ứng dụng" của guideline.

#### Văn phòng phẩm (áp dụng nhận diện đầy đủ và chặt nhất)
- **Danh thiếp:** chuẩn 5,5 × 9 cm (khổ lạ chỉ khi có ý đồ thương hiệu). Logo đúng vùng an toàn; tên, chức danh, liên hệ phân cấp rõ, đúng font quy chuẩn; mặt sau dùng họa tiết/màu có chủ đích, không để mảng trống vô nghĩa; chất liệu giấy hợp tính cách.
- **Giấy tiêu đề, phong bì, bìa hồ sơ, thư mời, thiệp:** logo vị trí cố định; họa tiết thay ảnh để trang nhã; vùng nội dung rộng, dùng font thay thế phổ biến nếu soạn bằng Word.
- **Thẻ nhân viên, đồng phục, tem nhãn:** logo đơn sắc hoặc âm bản khi in/thêu một màu; cỡ thêu tối thiểu lớn hơn cỡ in.
- **Chữ ký email:** logo PNG nhỏ (≈ 120–160 px ngang), font hệ thống thay thế, không ảnh nặng.
- **Template slide, văn bản:** cố định vị trí logo, lưới, thang cỡ chữ, màu tiêu đề; bản 16:9.

#### Tài liệu B2B, dự án, song ngữ
- **Hồ sơ năng lực, brochure dự án:** một lưới và một hệ tiêu đề cho cả tập; trang số liệu có ngày cập nhật; bản đồ, biểu đồ dùng bảng màu nhận diện + màu trung tính, có chú giải; ảnh phối cảnh ghi "hình ảnh minh họa".
- **Mẫu slide:** trang bìa, trang mục, trang nội dung, trang số liệu, trang kết; vị trí logo và số trang cố định; cỡ chữ tối thiểu.
- **Văn bản hành chính, hợp đồng, báo giá:** dùng font thay thế phổ biến; logo ở tiêu đề thư, không trang trí; thể thức văn bản theo quy định hiện hành thì ưu tiên quy định.
- **Song ngữ:** ngôn ngữ chính/phụ, cách phân biệt, vị trí; danh thiếp hai mặt hai ngôn ngữ; biển chỉ dẫn hai dòng.
- **Nhiều logo (chủ đầu tư, đối tác, nhà tài trợ):** thương hiệu chủ lớn nhất; các bên khác có nhãn vai trò, cân quang học, cách nhau một vùng an toàn; chỉ dùng file chính thức của đối tác.
- **Biển cổng, biển chỉ dẫn, hàng rào công trường:** đọc được từ xe đang chạy; bản logo theo chất liệu; màu an toàn lao động giữ theo quy định an toàn.

#### Số
- **Website/app:** logo trái trên header; favicon từ biểu tượng giản lược; bảng màu sáng/tối; tokens dùng chung; icon cùng lưới và độ dày nét.
- **Fanpage:** ảnh đại diện dùng biểu tượng hoặc logo đầy đủ đặt trong vùng tròn an toàn; ảnh bìa theo kích thước hiện hành của nền tảng (kiểm tra lại, thông số đổi thường xuyên); bài đăng có khung/template nhận diện nhẹ (họa tiết, màu, vị trí logo), không đè chữ quá nhiều.
- **Quảng cáo số:** đơn giản — một hình mạnh, một câu; kiểm hiển thị trên điện thoại nhỏ; logo đủ lớn ở khổ banner nhỏ nhất.
- **Video/TVC:** logo đầu/cuối; nhắc nhận diện bằng màu trang phục, tông màu phim, âm thanh thương hiệu.

#### In ấn truyền thông
- **Poster, tờ rơi, brochure, catalogue, hồ sơ năng lực:** phân cấp thông tin rõ; logo vị trí quy chuẩn; khoảng trống chủ động; ảnh đúng quy chuẩn ảnh; chọn giấy theo tính cách (bóng – hiện đại; offset/nhám – gần gũi; kraft/tái chế – mộc, vintage; lưu ý in màu kém tươi trên giấy thô).
- **Standee, băng rôn, biển quảng cáo:** đọc được từ xa — ít chữ, chữ lớn, tương phản cao; logo đủ lớn; kiểm khoảng cách xem.

#### Không gian và phương tiện
- **Biển hiệu, mặt tiền, showroom, quầy lễ tân, nội thất:** bản logo theo chất liệu (đèn, mica, inox, gỗ); màu thương hiệu phủ không gian có chủ đích; giữ vùng an toàn quanh logo trên biển.
- **Xe:** logo đọc được khi xe chạy; đặt tránh đường cong, khe cửa; bản âm/dương theo màu sơn.

#### Bao bì
- Mặt chính: tên nhãn hiệu, tên/loại sản phẩm, một hình nổi bật, ít thông tin; tuyệt đối không gây hiểu nhầm loại sản phẩm.
- Mặt phụ: thông tin pháp lý, thành phần, hướng dẫn — gọn, căn gióng, đúng font.
- Dòng sản phẩm: giữ bố cục, font, họa tiết, phong cách hình; đổi màu/hình theo biến thể.
- Băng dính niêm phong, túi, giấy gói: cơ hội nhận diện rẻ — dùng họa tiết/logo.

#### Vật phẩm thương mại
Áo, mũ, dù, túi, bút, sổ, móc khóa: logo đơn sắc hoặc âm bản; kiểm cỡ in nhỏ nhất theo kỹ thuật (in lụa, khắc laser, thêu).

#### Tình huống linh hoạt
| Tình huống | Quy tắc |
|---|---|
| Tài trợ, đồng thương hiệu | chọn bản logo (màu/âm/đơn sắc) theo nền ấn phẩm của chương trình; giữ tỉ lệ quang học ngang hàng |
| Tết, Giáng sinh, kỷ niệm | thêm texture/biểu tượng lễ hội hoặc phối màu lễ hội với màu nhận diện; không đổi cấu trúc logo; dùng có thời hạn |
| Chiến dịch quảng cáo | được phá template, kể cả vị trí logo, nếu thông điệp cần; phải còn ít nhất một tín hiệu nhận diện mạnh |
| Sản phẩm trên ảnh đã có logo | không cần logo góc |
| Thương hiệu nhánh | quy định rõ chữ ký thương hiệu mẹ (vị trí, cỡ, phiên bản) |


---

## [brand-guideline-vn] assets/guideline-template.md

### [TÊN THƯƠNG HIỆU] — Cẩm nang nhận diện thương hiệu

Phiên bản [1.0] · [tháng/năm] · Đầu mối duyệt: [tên, email]

Cách dùng mẫu này: thay mọi chỗ trong ngoặc vuông; chỗ chưa có dữ liệu ghi `[CẦN BỔ SUNG: …]`, không tự điền số đo, mã Pantone, giấy phép. Số mục khớp với khung 12 phần trong `references/khung-guideline.md`; thương hiệu nhỏ có thể gộp mục.

---

#### 1. Giới thiệu và cách dùng tài liệu
Tài liệu này giúp mọi người — nhân viên, đại lý, nhà in, agency — sử dụng nhận diện [TÊN] đúng và nhất quán.

| Tầng | Áp dụng cho | Nghĩa |
|---|---|---|
| **Bắt buộc** | logo, màu chính, font chính trên ấn phẩm quy chuẩn | không được làm khác |
| **Khuyến nghị** | bố cục, hình ảnh, họa tiết | làm khác phải có lý do |
| **Linh hoạt** | ấn phẩm chiến dịch, mùa lễ hội (mục 10) | được biến tấu trong giới hạn nêu rõ |

Cần file gốc hoặc chưa chắc cách dùng: liên hệ [đầu mối] trước khi in/đăng.

#### 2. Thương hiệu của chúng tôi
**Sứ mệnh:** [một câu]
**Định vị:** [TÊN] là [loại] dành cho [khách hàng], mang lại [lợi ích lý tính] và [lợi ích cảm tính].
**Tính cách:**
| Là | Không là |
|---|---|
| [thân thiện] | [suồng sã] |
| [đáng tin] | [cứng nhắc] |
| [tinh tế] | [xa cách] |

#### 3. Logo
**Ý nghĩa:** [câu chuyện logo, 2–3 câu]

**Phiên bản**
| Phiên bản | Dùng khi | File |
|---|---|---|
| Logo ngang màu | mặc định, header, ấn phẩm ngang | `lockup-ngang.svg` |
| Logo dọc màu | biển đứng, bao bì, ly, túi | `lockup-doc.svg` |
| Biểu tượng | favicon, avatar, không gian hẹp | `symbol.svg` |
| Đơn sắc đen / trắng | in một màu, khắc, thêu, nền ảnh | `*-mono.svg` |

**Vùng an toàn:** khoảng trống tối thiểu bằng **[X]** (= chiều cao [chữ/bộ phận]) ở cả bốn phía. Lý do: giữ logo rõ ràng, không bị yếu tố khác lấn.

**Kích thước tối thiểu**
| Phiên bản | In | Màn hình |
|---|---|---|
| Logo ngang | [__] mm | [__] px |
| Logo dọc | [__] mm | [__] px |
| Biểu tượng | [__] mm | 16 px |
Tagline chỉ dùng khi logo ngang ≥ [__] mm / [__] px.

**Nền được phép**
| Nền | Phiên bản |
|---|---|
| Trắng / [paper] | màu |
| [màu chính] | trắng (âm bản) |
| Tối / đen | bản tối hoặc trắng |
| Ảnh | đơn sắc trắng/đen trên vùng ảnh đơn giản; tương phản đủ, thêm lớp phủ nếu cần |

**Vị trí ưu tiên:** [góc trên trái] trên ấn phẩm in và web; [giữa trên] trên [loại ấn phẩm, nếu có].

**Không được** (kèm hình minh họa khi dàn trang):
1. Kéo giãn, bóp méo
2. Xoay, nghiêng
3. Đổi màu ngoài bảng màu
4. Thêm bóng đổ, viền, glow, hiệu ứng 3D
5. Đặt trên nền rối không có vùng đệm
6. Đổi vị trí/tỉ lệ giữa biểu tượng và chữ
7. Đổi font chữ trong logo
8. Dùng file ảnh mờ, vỡ, hoặc tự gõ lại tên thương hiệu bằng font khác thay cho logo

**Đồng thương hiệu:** khi đứng cạnh logo khác, cách nhau tối thiểu [1 vùng an toàn], cân theo kích thước nhìn thấy, [có/không] vạch phân cách; trên dải nhiều logo dùng bản [đơn sắc].

#### 4. Màu sắc
| Vai | Tên — chất liệu/cảm hứng | HEX | RGB | CMYK* | Pantone* |
|---|---|---|---|---|---|
| Chính | [Đỏ son — cửa đình] | #____ | __/__/__ | __/__/__/__ | [__] |
| Chính 2 / Ink | | | | | |
| Bổ trợ | | | | | |
| Nhấn | | | | | |
| Nền (paper) | | | | | |
*CMYK/Pantone là ước lượng, phải in thử trên chất liệu thật trước khi in số lượng.

**Tỉ lệ dùng:** chủ đạo ~60% · cấp hai ~30% · nhấn ~10%.
**Kết hợp chữ/nền cho phép** (tương phản đã đo; chữ thường cần ≥ 4,5:1, chữ lớn và hình đồ họa ≥ 3:1):
| Chữ | Nền | Tương phản | Dùng cho |
|---|---|---|---|
| [ink] | [paper] | [13,4:1] | mọi cỡ chữ |
| [trắng] | [màu chính] | [__:1] | [mọi cỡ / chỉ chữ lớn] |
| [màu nhấn] | [paper] | [__:1] | [chỉ hình đồ họa, không dùng cho chữ] |

#### 5. Chữ
| Vai | Font | Độ đậm | Cỡ (tỉ lệ) | Giãn dòng | Ghi chú |
|---|---|---|---|---|---|
| Tiêu đề | [Be Vietnam Pro] | Bold | 1× (ví dụ 32 pt) | 120% | in hoa / thường |
| Phụ đề | | SemiBold | 0,6× | 120% | |
| Nội dung | | Regular | 0,35× | 130–150% | |
| Chú thích | | Regular | 0,28× | 130% | |
**Font thay thế** (PowerPoint, email, web không có font chính; văn bản hành chính, hợp đồng): [Arial / Segoe UI / Roboto / Times New Roman — đủ dấu tiếng Việt].

**Quy tắc cho chữ tiếng Việt**
- Luôn viết đủ dấu. Không bỏ dấu cho gọn, trừ tên miền, tên file và [trường hợp thương hiệu quy định].
- Chỉ dùng font đủ chữ Việt ở mọi độ đậm quy định. Thấy chữ có dấu khác kiểu với chữ bên cạnh hoặc hiện ô vuông: font đang thiếu chữ — đổi sang font thay thế, không để nguyên.
- Giãn dòng đặt theo chữ có dấu: dấu dòng dưới không chạm chân chữ dòng trên. Tiêu đề in hoa nhiều dòng dùng giãn dòng tối thiểu [120–130%].
- Dấu không bị cắt bởi mép khung, mép ảnh, nút bấm; đệm trên/dưới của nút và nhãn tính theo chữ có dấu chồng (Ấ, Ễ, Ộ).
- In hoa toàn bộ chỉ dùng cho tiêu đề ngắn (tối đa [__] từ). Không kéo giãn, bóp méo chữ.
- Không ngắt dòng giữa tên riêng, cụm từ ghép, số và đơn vị. Tiếng Việt không dùng gạch nối cuối dòng.
- Viết số: [1.500.000 đ]; ngày: [20/3/2026]; số điện thoại: [0xxx xxx xxx]; viết hoa tên riêng theo [quy tắc].
- Tài liệu song ngữ: ngôn ngữ chính [Việt/Anh] dùng [cỡ/độ đậm chuẩn]; ngôn ngữ phụ dùng [nhỏ hơn một bậc / màu phụ / nghiêng], đặt [ngay dưới / cột phải]. Tên thương hiệu ở bản tiếng Anh viết là [__].
**Giấy phép:** [OFL / thương mại — đơn vị sở hữu]. **Tải:** [link].
Gửi in: kèm font hoặc chuyển outline. Gửi tài liệu: xuất PDF.

#### 6. Họa tiết
**Nguồn gốc:** [tách từ … của logo]. **Dạng:** [đường line / pattern / mảng].
**Dùng:** [vị trí, tỉ lệ diện tích tối đa __%, màu]. **Không:** đặt sau chữ nội dung, xoay tùy tiện, đổi màu ngoài bảng.

#### 7. Hình ảnh
**Tinh thần:** [ấm áp, chân thật, có con người…]
**Ảnh chụp:** chủ đề [sản phẩm/lifestyle/con người]; bố cục [chừa khoảng cho chữ, độ sâu…]; màu [tông ấm, bão hòa vừa, có điểm màu thương hiệu]; ánh sáng [tự nhiên].
**Minh họa/icon:** [hình học/nét đơn __ px trên lưới __, bo góc __, phẳng/bóng 45°].
**Không:** ảnh vỡ, stock rập khuôn, filter lệch tông, chi tiết màu đối thủ.

#### 8. Bố cục
Lưới [12 cột / margin __] cho [A4, 1:1, 4:5, 9:16, 16:9]. Logo tại [vị trí], rộng [__% chiều ngang].
Thứ bậc: tiêu đề → nội dung → thông tin bổ sung (hotline, website).
Template: [slide, văn bản, bài đăng] — tải tại [link].

#### 9. Ứng dụng
[Mẫu có chú thích số đo: danh thiếp, giấy tiêu đề, phong bì, chữ ký email, slide, fanpage, banner, biển hiệu, đồng phục, bao bì, xe…]

#### 10. Linh hoạt có kiểm soát
- Biểu tượng đứng riêng khi: [không gian hẹp, thương hiệu đã quen ở kênh…]
- Tài trợ: chọn phiên bản theo nền chương trình.
- Lễ hội: được [thêm texture/biểu tượng, phối màu lễ hội]; không đổi cấu trúc logo; dùng trong [thời gian].
- Thương hiệu nhánh / dự án: chữ ký thương hiệu mẹ đặt tại [vị trí], cỡ [__], phiên bản [__].
- Chiến dịch: được phá template; giữ ít nhất một tín hiệu nhận diện (logo đúng phiên bản / màu chính / họa tiết).

#### 11. Quy trình
Brief → thiết kế → duyệt nhận diện ([đầu mối]) → in thử / kiểm trên điện thoại → ký duyệt → sản xuất.
In ấn: file CMYK, in thử, duyệt màu tại xưởng, lưu mẫu chuẩn.
File gốc: [đường dẫn thư mục]; đặt tên `[ten]-[phien-ban]-[mau].[svg|png|pdf]`.
Nhãn hiệu: [số đơn/văn bằng, hạn gia hạn] (thông tin tham khảo).

---

#### 12. Phụ lục
**Bảng tra nhanh:** mã màu · font · kích thước tối thiểu (chép từ mục 3–5).
**File tải về:** [danh sách + đường dẫn].
**Thuật ngữ:** vùng an toàn (clear space) · kích thước tối thiểu (minimum size) · bản đơn sắc (monochrome) · âm bản (reversed/negative) · bố cục logo ngang/dọc (horizontal/stacked lockup) · biểu tượng (symbol) · chữ logo (wordmark) · họa tiết (graphic element/pattern) · giãn dòng (leading) · giãn chữ (tracking) · chỉnh cặp chữ (kerning) · tràn lề (bleed) · ấn phẩm quy chuẩn (standard collateral) · ấn phẩm chiến dịch (campaign material).
**Lịch sử phiên bản:** | Phiên bản | Ngày | Thay đổi | Người duyệt |

---

### QUICK GUIDE 1 TRANG — [TÊN]

**Logo:** dùng file gốc, không tự vẽ lại. Ngang (mặc định) · Dọc · Biểu tượng · Đơn sắc.
**Vùng an toàn:** [X] mọi phía. **Tối thiểu:** ngang [__] mm / [__] px; biểu tượng 16 px.
**Màu:** Chính [#____] · Ink [#____] · Nền [#____] · Nhấn [#____] (không dùng cho chữ nhỏ).
**Font:** tiêu đề [__] Bold · nội dung [__] Regular · thay thế [__]. Luôn viết đủ dấu tiếng Việt; chữ lệch kiểu ở ký tự có dấu là sai font.
**6 điều cấm:** kéo méo · xoay · đổi màu · thêm hiệu ứng · đặt trên nền rối · tách ghép lại.
**File gốc:** [đường dẫn]. **Cần duyệt:** gửi [email] trước khi in/đăng. Phiên bản [1.0], [tháng/năm].
