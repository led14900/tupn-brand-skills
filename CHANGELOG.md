# CHANGELOG — Bộ skill Thiết kế & Nhận diện thương hiệu TUPN

Tác giả: Phạm Ngọc Tú

## 1.3.2

- Thêm `LICENSE`: giữ mọi bản quyền; các phần phỏng theo vnlogos vẫn theo MIT.

## 1.3.1

- Thông tin liên hệ chỉ còn ở README, không nằm trong từng SKILL.md và các gói.
- Thêm `.claude-plugin/marketplace.json`: cài được bằng lệnh `/plugin` của Claude Code.

## 1.3.0

- Mô tả 5 skill rút còn khoảng 400 ký tự (trước 760–1.000), giữ các câu gọi hay dùng; phần này được nạp vào mọi cuộc trò chuyện.
- **brand-identity-system-vn:** bỏ checklist và bảng ứng dụng linh hoạt lặp lại trong SKILL.md, chỉ còn ở references; bổ sung dòng đồng thương hiệu vào bảng tình huống.
- **design-review-vn:** bỏ bảng loại đầu vào lặp lại với `references/tinh-huong-dau-vao.md`.
- Bỏ các số liệu thống kê không có nguồn dẫn được (17 lần, 80%, 84,7%, 105.000 từ…), giữ ý chính.
- Dòng cuối mỗi skill con gộp còn một dòng.

## 1.2.1

- **Sửa sai chuyên môn:** bỏ mốc "màu in lệch 20% là chấp nhận được"; dùng ΔE so với mẫu chuẩn, ngưỡng chốt với nhà in.
- **logo-design-vn:** thêm luật giữ chấm trên của chữ i khi cách điệu dấu nặng ("Dịch", không phải "Dıch") và đưa vào bài thử số 6.
- `text_to_path.py` ghi rõ `fill-rule="nonzero"`, nên `svg_lint.py` không còn báo cảnh báo giả với chữ do chính script tạo ra; `svg_lint.py` nhận ra `opacity="50%"` (trước đây bỏ sót).
- **brand-guideline-vn:** tên file logo trong mẫu và tokens khớp với bộ file của logo-design-vn (`lockup-ngang.svg`, `lockup-doc.svg`).
- Kích thước ảnh bìa Facebook theo cách hiển thị trên máy tính và điện thoại.
- Thêm `scripts/build.py` sinh lại `dist/` và gói portable từ nguồn (có `--check`), kiểm độ dài mô tả và đường dẫn tài liệu; đưa `plugin.json`, icon vào `packaging/` (trước đây chỉ có trong file zip). Sửa dòng lệnh trong khối code bị biến thành tiêu đề ở `KNOWLEDGE-ALL-IN-ONE.md`.

## 1.2

### Mới: skill điều phối `tupn`
- Gõ `/tupn` để bắt đầu: không kèm yêu cầu thì hiện menu 6 lựa chọn; có yêu cầu thì nhận diện và chuyển sang đúng skill con, nói rõ chuyển sang đâu và vì sao.
- Bảng phân vai bốn skill con và các ca biên (logo sai trên một ấn phẩm / trên nhiều điểm chạm / logo tự nó yếu; sửa guideline cũ vs kiểm thực tế có theo guideline).
- Bốn quy trình phối hợp: A — thương hiệu mới; B — rebrand; C — chuẩn bị chiến dịch; D — kiểm tra nhanh. Dữ kiện bước trước dùng lại cho bước sau.
- Cách "chuyển" chạy được trên mọi nền tảng: gọi skill theo tên nếu có công cụ; không thì đọc `SKILL.md` của skill con; skill con chưa cài thì báo và gợi ý cài cả bộ.
- Bốn skill con có thêm dòng trỏ về `tupn` cho việc trải nhiều mảng.

### Đóng gói và tài liệu
- Bản plugin Claude (`.claude-plugin/plugin.json` + icon) cài một lần đủ 5 skill.
- README trên GitHub có hình minh họa: tổng quan, quy trình `/tupn`, từng skill, cách cài.

## 1.1

### Chung cả bộ
- Đặt tên bộ là TUPN; thêm thông tin tác giả vào README, cuối mỗi SKILL.md và gói portable. Số liệu thống kê ghi là "số liệu tham khảo do TUPN tổng hợp", kèm nhắc kiểm chứng trước khi trích dẫn.
- Thang mức lỗi dùng chung **Nặng / Vừa / Nhẹ** cho cả bốn skill (trước đây mỗi skill một cách gọi).
- Thống nhất thuật ngữ: "vùng an toàn" (thay "khoảng an toàn"); thêm bảng thuật ngữ Việt–Anh.
- Viết lại phần mô tả (description) của cả bốn skill: thêm cụm từ kích hoạt Việt + Anh, nói rõ ranh giới "một ấn phẩm / nhiều điểm chạm / logo / tài liệu" và skill nào dùng thay; sửa lỗi cú pháp YAML tiềm ẩn (dấu hai chấm trong mô tả).
- Thêm hướng dẫn cho đầu vào khó: chỉ có mô tả lời, ảnh mờ, tài liệu nhiều trang, ảnh chụp website, carousel, storyboard video, tài liệu song ngữ, thương hiệu B2B/công nghiệp.
- Thêm quy tắc kiểm chữ tiếng Việt có dấu (dấu bị cắt, lệch font, giãn dòng, ngắt dòng, chính tả – số liệu).

### design-review-vn
- Thêm chế độ **Duyệt vòng sửa** và quy trình các vòng góp ý (bảng đối chiếu Đã sửa / Sửa chưa tới / Chưa sửa / Phát sinh; phân biệt "lỗi" và "đổi brief").
- Báo cáo có **Kết luận** (Duyệt / Duyệt sau khi sửa lỗi Nặng / Chưa duyệt), dòng Giả định, mức cho từng lỗi; có bản trả lời gọn cho câu hỏi nhanh.
- File mới: `references/tinh-huong-dau-vao.md`, `references/chu-viet-de-doc.md`.
- `brief-va-phan-cap.md`: thêm mục quy trình, bổ sung brief cho bộ nhiều kích thước, tài liệu nhiều trang, song ngữ, video, B2B.
- `ung-dung-in-an-online.md`: thêm checklist soát file trước khi gửi in.
- `vi-du-tham-dinh.md`: thêm Ví dụ 7 — một báo cáo điền đủ cho bìa brochure song ngữ khu công nghiệp; trung tính hóa tên và chi tiết các ví dụ.
- `9-bi-kip.md`: sửa cách gọi nhóm font (bốn nhóm, nhóm có chân chia hai loại).

### brand-identity-system-vn
- Thêm chế độ **Đổi mới nhận diện**; viết quy trình và mẫu đầu ra cho **Dựng khung**, **Kế hoạch quản trị** (trước đây chỉ có tên chế độ).
- Audit: xử lý khi thiếu guideline/ít mẫu/chỉ có ảnh chụp; trạng thái "?" cho ô không đủ dữ kiện; bước tìm nguyên nhân gốc; thứ tự ưu tiên sửa; mục "Chưa kiểm được".
- File mới: `references/quan-tri-va-chuyen-doi.md` (vai trò, kho file gốc, duyệt theo mức rủi ro, bốn mức đổi mới, lộ trình theo đợt), `references/b2b-cong-nghiep-song-ngu.md` (điểm chạm B2B, nhiều logo, song ngữ).
- `audit-checklist.md`, `yeu-to-bo-tro.md`, `diem-cham.md`: bổ sung kiểm chữ Việt, song ngữ, kho file, đối tác.

### logo-design-vn
- Sửa lỗi script: `svg_lint.py` trước đây bỏ sót stroke/fill khai trong `style="..."`, stroke thừa kế từ `<g>`, `<clipPath>`, độ trong suốt, số lẻ dài ở `points`, gộp sai màu viết khác kiểu, và báo lỗi thô khi thiếu file; `contrast.py` không nhận `rgb()`, HEX 8 chữ số; `vn_glyphs.py` sập khi thiếu tham số hoặc thiếu file, chỉ đọc font đầu của file `.ttc`.
- Script mới `text_to_path.py` (đổi chữ thành path; phỏng theo vnlogos, MIT) và `contrast.py --pairs`; thêm `svg_lint.py --strict`; `vn_glyphs.py --text` cảnh báo bản IN HOA thiếu chữ.
- Thêm chế độ **Vẽ lại** (logo của chính khách từ ảnh), xử lý đầu vào đặc biệt, cách giao khi không outline được chữ, công thức tính tương phản bằng tay.
- `phong-van-brief.md`: mục tên dài/song ngữ/viết tắt; thêm sáo mòn ngành công nghiệp, giáo dục. `chu-viet.md`: bỏ một font chưa kiểm chứng khỏi danh sách, thêm cảnh báo font phổ biến thiếu chữ Việt, quy tắc hộp bao có dấu. `ban-giao.md`: đặt tên file, đồng thương hiệu.
- Kèm `LICENSE-vnlogos.txt`.

### brand-guideline-vn
- Sửa lệch số mục giữa mẫu tài liệu và khung 12 phần (mẫu dẫn "xem mục 10" nhưng mục đó là số 9); mẫu nay đủ 12 mục, có bảng tầng tuân thủ, bảng cặp chữ/nền, đồng thương hiệu, phụ lục thuật ngữ và lịch sử phiên bản.
- Thêm **quy tắc chữ tiếng Việt** vào khung, mẫu, quick guide, checklist và tokens (giãn dòng tiêu đề nâng lên cho chữ có dấu chồng).
- Thêm chế độ **Phụ lục riêng**; hướng dẫn khi chỉ có ảnh logo, guideline cũ, chưa có quy chuẩn, B2B/song ngữ.
- Thêm `scripts/contrast.py` và công thức tính tay để bước "đo tương phản" làm được thật.

### Gói portable và README
- Viết lại `CUSTOM-GPT-INSTRUCTIONS.md` theo các thay đổi trên (vẫn dưới 8.000 ký tự).
- README: bảng script, câu thử nhanh, mục Tác giả / Liên hệ.

## 1.0
- Bản đầu: bốn skill, gói portable.
