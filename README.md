<p align="center">
  <img src="docs/images/banner.png" alt="TUPN — Bộ skill Thiết kế & Nhận diện thương hiệu" width="100%">
</p>

<p align="center">
  <b>5 Agent Skills tiếng Việt</b> giúp AI thẩm định thiết kế, quản trị nhận diện, thiết kế logo Việt và soạn brand guideline.<br>
  Chạy trên Claude · ChatGPT Skills · Codex · Manus · Cursor · Copilot · OpenCode — có gói riêng cho Custom GPT / Gemini Gem.
</p>

<p align="center">
  <img alt="version" src="https://img.shields.io/badge/version-1.3.2-8A4521">
  <img alt="skills" src="https://img.shields.io/badge/skills-5-2E3A5C">
  <img alt="language" src="https://img.shields.io/badge/ngôn_ngữ-Tiếng_Việt-3F6B4F">
  <img alt="standard" src="https://img.shields.io/badge/chuẩn-SKILL.md-C98A2E">
</p>

---

## Bắt đầu trong 30 giây

1. Tải [`dist/TUPN-brand-skills-plugin.zip`](dist/TUPN-brand-skills-plugin.zip).
2. Claude web/desktop → **Plugins → Add → Upload plugin** → chọn file. Cài một lần là có đủ 5 skill.
3. Gõ **`/tupn`** để xem menu, hoặc nói yêu cầu bình thường:

> - "Xem giúp poster khai trương này ổn chưa, mai in" *(kèm ảnh)*
> - "Name card, brochure, fanpage và biển hiệu của công ty có đồng bộ không?"
> - "Làm logo cho quán cà phê Phin Sớm ở Đà Nẵng"
> - "Có logo, hai mã màu và font rồi — viết giúp brand guideline cho đại lý"
> - "/tupn làm thương hiệu trọn gói cho công ty mới"

---

## Tổng quan bộ skill

<p align="center"><img src="docs/images/skills-overview.png" alt="Tổng quan 5 skill" width="100%"></p>

| Skill | Phạm vi | Làm được gì |
|---|---|---|
| **`tupn`** | Cổng điều phối | Hiện menu, nhận diện yêu cầu, chuyển đúng skill con; nối nhiều skill thành quy trình trọn gói |
| `design-review-vn` | **Một ấn phẩm** | Ấn tượng 5 giây, chấm 9 nhóm theo 20 câu hỏi, 3 lỗi Nặng/Vừa/Nhẹ, kết luận duyệt; viết feedback, brief; duyệt vòng sửa |
| `brand-identity-system-vn` | **Nhiều điểm chạm** | Audit bảng điểm chạm × 6 yếu tố, tìm lỗi gốc; dựng khung; kế hoạch quản trị; tư vấn tình huống; đổi mới nhận diện theo đợt |
| `logo-design-vn` | **Logo** | Phỏng vấn → brief → tránh sáo mòn → 3 hướng → SVG sạch, chữ Việt có dấu, màu chất liệu → 15 bài thử → bộ file bàn giao |
| `brand-guideline-vn` | **Tài liệu** | Cẩm nang nhận diện 12 phần, quick guide 1 trang, design tokens, đánh dấu `[CẦN BỔ SUNG]` thay vì bịa |

**Dùng chung cả bộ:** thang lỗi **Nặng** (chặn duyệt) · **Vừa** (sửa vòng này) · **Nhẹ** (ghi nhận) — bảng thuật ngữ Việt–Anh — quy tắc kiểm chữ tiếng Việt có dấu — nguyên tắc "không kiểm được thì nói chưa kiểm".

---

## `/tupn` — quy trình phối hợp nhiều skill

<p align="center"><img src="docs/images/tupn-flows.png" alt="Quy trình /tupn" width="100%"></p>

Gõ `/tupn` không kèm gì → menu 6 lựa chọn. Kèm yêu cầu → TUPN nói rõ chuyển sang skill nào và vì sao, rồi chạy. Việc nhiều bước thì nêu kế hoạch trước, báo kết quả từng bước và dừng ở các điểm bạn cần chọn (hướng logo, bảng màu).

---

## Từng skill

### 1. `design-review-vn` — Thẩm định một ấn phẩm

<p align="center"><img src="docs/images/design-review-flow.png" alt="Quy trình thẩm định" width="100%"></p>

Báo cáo mẫu:

```
Kết luận: Duyệt sau khi sửa lỗi Nặng
Ấn tượng 5 giây: chuyên nghiệp, ngành công nghiệp — mắt đi: ảnh nhà xưởng → logo → tiêu đề (mong muốn: tiêu đề trước)

| Nhóm                 | Điểm | Nhận xét                                    |
|----------------------|------|---------------------------------------------|
| Phân cấp & dẫn dắt   | 2/5  | tiêu đề cùng cỡ với thông tin phụ           |
| Màu sắc              | 3/5  | chữ trắng trên ảnh trời sáng, khó đọc       |
| …                    |      |                                             |

3 lỗi cần sửa
1. [Nặng] Tiêu đề không nổi → tăng gấp 2–3 lần cụm phụ, đặt vùng trên-trái
2. [Vừa]  Chữ trắng trên nền sáng → thêm lớp phủ tối 40% hoặc đổi chữ sang màu đậm
3. [Nhẹ]  Hotline không căn theo mép logo → căn trái cùng trục
Giữ lại: ảnh thật, tông màu đúng nhận diện
Chưa kiểm được: màu in thực tế
```

### 2. `brand-identity-system-vn` — Hệ thống nhận diện

<p align="center"><img src="docs/images/identity-6-elements.png" alt="6 yếu tố nhận diện" width="100%"></p>

Chế độ: **Audit** · **Dựng khung** · **Tư vấn tình huống** · **Kế hoạch quản trị** · **Đổi mới nhận diện**. Có hướng dẫn riêng cho thương hiệu B2B, khu công nghiệp và tài liệu song ngữ Việt–Anh.

### 3. `logo-design-vn` — Thiết kế logo Việt

<p align="center"><img src="docs/images/logo-flow.png" alt="Quy trình thiết kế logo" width="100%"></p>

Chế độ: **Thiết kế** · **Duyệt 3 hướng** · **Phê bình** · **Làm mới** · **Vẽ lại** · **Đổi màu** · **Bộ file**.

### 4. `brand-guideline-vn` — Brand guideline

<p align="center"><img src="docs/images/guideline-12-parts.png" alt="Khung guideline 12 phần" width="100%"></p>

Mẫu sẵn: `assets/guideline-template.md` (12 phần + quick guide 1 trang) và `assets/tokens-template.json` (màu sáng/tối, thang chữ cho chữ có dấu, khoảng cách → CSS).

---

## Cài đặt

<p align="center"><img src="docs/images/install.png" alt="Cài trên nhiều nền tảng" width="100%"></p>

| Nền tảng | Cách cài |
|---|---|
| **Claude app** (web/desktop) | **Plugins → Add → Upload plugin** → `dist/TUPN-brand-skills-plugin.zip` (đủ 5 skill). Hoặc upload lẻ từng file `.skill` trong `dist/` |
| **Claude Code** | `/plugin install tupn-brand-skills --marketplace led14900/tupn-brand-skills`, hoặc `npx skills add led14900/tupn-brand-skills`, hoặc chép các thư mục skill vào `~/.claude/skills/` |
| **ChatGPT** (gói có Skills) | Skills → Create → Upload → chọn từng file `.skill`/`.zip` (mỗi file một skill) |
| **OpenAI Codex** | chép thư mục skill vào `~/.codex/skills/` (hoặc `.agents/skills/` trong repo) |
| **Manus** | Skills → Add → Upload → chọn từng `.skill`; gọi bằng `/tupn` |
| **Cursor · Copilot · OpenCode** | chép thư mục skill vào thư mục skill mà agent đọc |
| **Custom GPT · Gemini Gem · bot riêng** | dán `portable/CUSTOM-GPT-INSTRUCTIONS.md` vào Instructions, tải `portable/KNOWLEDGE-ALL-IN-ONE.md` vào Knowledge |

> ⚠️ Không upload một file zip chứa nhiều skill mà không có `.claude-plugin/plugin.json` — Claude sẽ báo *"Zip must contain exactly one SKILL.md"*. Dùng bản plugin hoặc từng file `.skill`.

Tên menu các nền tảng có thể đổi theo phiên bản.

---

## Cấu trúc repo

```
tupn/                        # skill điều phối /tupn
design-review-vn/            # thẩm định một ấn phẩm
brand-identity-system-vn/    # hệ thống nhận diện
logo-design-vn/              # thiết kế logo Việt (+ scripts/)
brand-guideline-vn/          # brand guideline (+ assets/, scripts/)
  └─ mỗi skill: SKILL.md · references/ (đọc khi cần) · scripts/ · assets/
dist/                        # bản cài sẵn: plugin .zip + 5 file .skill
portable/                    # Custom GPT / Gem: instructions + knowledge 1 file
docs/images/                 # hình minh họa (PNG + SVG nguồn)
packaging/                   # plugin.json + icon cho bản plugin
scripts/build.py             # sinh lại dist/ và KNOWLEDGE-ALL-IN-ONE.md từ các thư mục skill
CHANGELOG.md
LICENSE
```

Sửa skill thì sửa ở thư mục skill, tăng `version` trong `packaging/plugin.json`, rồi chạy `python3 scripts/build.py`. Không sửa tay `dist/` và `portable/KNOWLEDGE-ALL-IN-ONE.md`.

## Script kiểm tra (tùy chọn, Python 3)

Agent không chạy được code vẫn dùng skill bình thường — mỗi bước có cách kiểm thủ công.

| Script | Việc | Thư viện |
|---|---|---|
| `contrast.py` | đo tương phản WCAG theo vai màu; `--pairs` lập bảng cặp chữ/nền; nhận HEX, rgb(), rgba() | không |
| `svg_lint.py` | soát SVG logo: chữ chưa outline, gradient, filter, mask, stroke, transform, quá nhiều màu… | không |
| `vn_glyphs.py` | kiểm font đủ 146 ký tự tiếng Việt, hoặc đủ chữ của một cái tên | `fonttools` |
| `text_to_path.py` | đổi chữ tiếng Việt thành path SVG, có tracking, kerning, độ đậm font biến thiên | `fonttools` |

---

## Tác giả / Liên hệ

**Phạm Ngọc Tú** (TUPN)
SĐT/Zalo: **0915451313** · Email: **led14900@gmail.com**

## Bản quyền

© 2026 Phạm Ngọc Tú. Giữ mọi quyền. Bạn được cài và dùng nguyên bản cho công việc của mình; muốn sửa rồi phát hành, đăng lại hay bán thì cần tác giả đồng ý bằng văn bản. Các phần phỏng theo vnlogos vẫn theo giấy phép MIT. Chi tiết: [LICENSE](LICENSE).

## Ghi công và lưu ý

- Bộ skill do TUPN tổng hợp và biên soạn thành quy trình cho agent.
- Quy trình thiết kế logo Việt, bảng màu chất liệu, bài thử, hướng dẫn lấy logo thật và `text_to_path.py` phỏng theo dự án mã nguồn mở **[vnlogos](https://github.com/RinNguyens/vnlogos)** — giấy phép MIT, © Nguyễn Văn Rin; bản giấy phép kèm tại `logo-design-vn/LICENSE-vnlogos.txt` (giữ file này khi chia sẻ lại). Logo ngân hàng/thương hiệu trong vnlogos vẫn là nhãn hiệu của chủ sở hữu.
- Thông tin về nhãn hiệu/bảo hộ chỉ mang tính tham khảo, không phải tư vấn pháp lý.
