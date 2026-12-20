# Bộ skill Thiết kế & Nhận diện thương hiệu TUPN (tiếng Việt)

Phiên bản 1.1 · Tác giả: Phạm Ngọc Tú — SĐT/Zalo: 0915451313 — Email: led14900@gmail.com

Bốn Agent Skills theo chuẩn mở `SKILL.md`. Dùng được trên Claude (claude.ai, Claude Code), ChatGPT (Skills, Codex), Manus, Cursor, GitHub Copilot, OpenCode và mọi agent đọc được thư mục skill. Có thêm gói "portable" cho nơi chưa hỗ trợ skill (Custom GPT, Gemini Gems, bot nội bộ).

| Skill | Làm gì | Gọi khi người dùng nói… |
|---|---|---|
| `design-review-vn` | Thẩm định **một ấn phẩm** (hoặc bộ cùng chiến dịch) theo 20 câu hỏi + 9 bí kíp; xếp mức lỗi, kết luận duyệt; viết feedback, brief; duyệt vòng sửa | "góp ý poster", "thiết kế này ổn không", "viết brief cho designer", "designer sửa xong rồi, xem lại" |
| `brand-identity-system-vn` | Audit **nhiều điểm chạm** qua 6 yếu tố; dựng khung; tư vấn tình huống linh hoạt; kế hoạch quản trị; lộ trình đổi mới nhận diện | "các ấn phẩm có đồng bộ không", "logo tài trợ dùng bản nào", "có nên đổi logo", "rebrand" |
| `logo-design-vn` | Thiết kế/phê bình **logo** Việt: phỏng vấn, sáo mòn, 3 hướng, SVG sạch, chữ có dấu, màu, 15 bài thử, bàn giao | "làm logo cho…", "logo này ổn không", "làm favicon" |
| `brand-guideline-vn` | Soạn **tài liệu** brand guideline 12 phần + quick guide 1 trang + design tokens | "làm brand guideline", "cẩm nang nhận diện", "quy chuẩn logo" |

Mô tả của mỗi skill nói rõ khi nào chuyển sang skill khác, nên có thể cài cả bốn hoặc từng cái riêng (mỗi thư mục tự đủ).

**Dùng chung cả bộ:** thang mức lỗi Nặng (chặn duyệt) / Vừa (sửa trong vòng này) / Nhẹ (ghi nhận); một bảng thuật ngữ Việt–Anh (trong `brand-guideline-vn/references/khung-guideline.md`); quy tắc kiểm chữ Việt có dấu; nguyên tắc "không kiểm được thì nói chưa kiểm".


## Cài nhanh trên Claude (một lần, đủ 4 skill)

Tải `dist/TUPN-brand-skills-plugin-v1.1.zip` → Claude web/desktop → **Plugins → Add → Upload plugin** → chọn file. Không upload file zip gói nguồn có 4 skill trong cùng một zip mà không có `.claude-plugin/plugin.json` (Claude sẽ báo lỗi "Zip must contain exactly one SKILL.md"). Muốn cài từng skill riêng thì dùng các file `.skill` trong `dist/`.

## Thử nhanh

- "Xem giúp poster khai trương này ổn chưa, mai in" (kèm ảnh) → `design-review-vn`
- "Đây là name card, brochure, fanpage và biển hiệu của công ty, nhìn có đồng bộ không?" → `brand-identity-system-vn`
- "Làm logo cho quán cà phê Phin Sớm ở Đà Nẵng" → `logo-design-vn`
- "Mình có logo, hai mã màu và font, viết giúp brand guideline cho đại lý" → `brand-guideline-vn`

## Cấu trúc

```
<skill>/
├── SKILL.md          # metadata (name, description) + quy trình
├── references/       # kiến thức chi tiết, chỉ đọc khi cần
├── scripts/          # script Python tùy chọn (logo-design-vn: 4 script; brand-guideline-vn: contrast.py)
└── assets/           # (brand-guideline-vn) mẫu tài liệu, design tokens
portable/
├── CUSTOM-GPT-INSTRUCTIONS.md   # dán vào ô Instructions (dưới 8.000 ký tự)
└── KNOWLEDGE-ALL-IN-ONE.md      # một file tri thức gộp, tải lên Knowledge
CHANGELOG.md
```

## Cài đặt

Tên menu của các nền tảng thay đổi theo phiên bản; nếu không thấy đúng tên dưới đây, tìm mục Skills trong phần cài đặt.

**Claude (claude.ai / app)** — Settings → Capabilities/Skills → Upload skill: tải từng file `.skill` (hoặc `.zip` của từng thư mục).
**Claude Code** — chép thư mục vào `~/.claude/skills/` (cá nhân) hoặc `.claude/skills/` (theo dự án).
**ChatGPT (gói có Skills)** — Skills → Create → Upload from your computer → chọn `.zip` của từng skill.
**OpenAI Codex** — chép thư mục vào `~/.codex/skills/` (hoặc `.agents/skills/` trong repo), khởi động lại Codex.
**Manus** — Skills → Add → Upload a skill → chọn `.zip`/`.skill`/thư mục; gọi bằng `/design-review-vn`…
**Cursor, Copilot, OpenCode, agent khác** — chép vào thư mục skill mà agent đó đọc (thường `.agents/skills/` hoặc theo tài liệu của agent).
**Custom GPT, Gemini Gem, bot không hỗ trợ skill** — tạo GPT/Gem mới: dán `portable/CUSTOM-GPT-INSTRUCTIONS.md` vào Instructions, tải `portable/KNOWLEDGE-ALL-IN-ONE.md` vào Knowledge. Với API/bot tự viết: đưa nội dung instructions vào system prompt, knowledge vào RAG/file search.

## Script (tùy chọn)

Không bắt buộc: agent không chạy được code vẫn dùng skill bình thường, vì mỗi bước có cách kiểm thủ công và yêu cầu ghi rõ việc nào chưa chạy. Cần Python 3.

| Script | Việc | Thư viện |
|---|---|---|
| `contrast.py` | đo tương phản WCAG theo vai màu; `--pairs` lập bảng mọi cặp chữ/nền; nhận HEX, rgb(), rgba() | không |
| `svg_lint.py` | soát SVG logo: chữ chưa outline, ảnh nhúng, gradient, filter, mask, clipPath, stroke, transform, độ trong suốt, quá nhiều màu… (đọc cả `style="..."`) | không |
| `vn_glyphs.py` | kiểm font đủ 146 ký tự tiếng Việt hoặc đủ chữ của một cái tên (`--text`) | `pip install fonttools` |
| `text_to_path.py` | đổi chữ thành path SVG (outline), có tracking, kerning, độ đậm font biến thiên | `pip install fonttools` |

`brand-guideline-vn/scripts/contrast.py` là bản sao y của `logo-design-vn/scripts/contrast.py` để mỗi skill tự đủ khi cài riêng; sửa một bên thì chép sang bên kia.

## Tác giả / Liên hệ

- **Tác giả:** Phạm Ngọc Tú
- **SĐT/Zalo:** 0915451313
- **Email:** led14900@gmail.com

## Ghi công và lưu ý

- Bộ skill do TUPN tổng hợp và biên soạn thành quy trình cho agent.
- Quy trình thiết kế logo Việt, bảng màu chất liệu, bài thử, hướng dẫn lấy logo thật và script `text_to_path.py` phỏng theo dự án mã nguồn mở **vnlogos** (https://vnlogos.com, https://github.com/RinNguyens/vnlogos) — giấy phép MIT, © Nguyễn Văn Rin; bản giấy phép kèm tại `logo-design-vn/LICENSE-vnlogos.txt` (giữ file này khi chia sẻ lại). Logo ngân hàng/thương hiệu trong vnlogos vẫn là nhãn hiệu của chủ sở hữu.
- Số liệu thống kê trong references là số liệu tham khảo do TUPN tổng hợp; nên kiểm chứng và ghi nguồn gốc trước khi trích dẫn cho khách hàng.
- Thông tin về nhãn hiệu/bảo hộ chỉ mang tính tham khảo, không phải tư vấn pháp lý.
