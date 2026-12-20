# Lấy logo thương hiệu Việt có thật (vnlogos.com)

Khi cần đặt logo của ngân hàng, ví điện tử, thương hiệu Việt, món ăn, icon tỉnh thành vào sản phẩm (trang thanh toán, mục đối tác, dải logo khách hàng) hoặc chỉ để so sánh trong bài thử "cạnh đối thủ" — **lấy file chính thức, không vẽ lại**.

## vnlogos là gì
Thư viện mở logo Việt Nam (MIT cho mã, dữ liệu, icon món ăn, line icon): logo ngân hàng, thương hiệu, món ăn, line icon tỉnh thành và di sản, logo công nghệ. Có npm package, component React/Vue/Svelte, CDN, API, MCP server và Agent Skills. Trang: https://vnlogos.com — mã nguồn: https://github.com/RinNguyens/vnlogos — mục lục cho AI: https://vnlogos.com/llms.txt

## Cách dùng nhanh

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

## Quy tắc pháp lý và đạo đức

- Logo ngân hàng, thương hiệu, công nghệ **vẫn là nhãn hiệu của chủ sở hữu**, không đi kèm giấy phép. Chỉ dùng để **nhận diện** đúng ngân hàng/thương hiệu đó (cạnh phương thức thanh toán, giao dịch, danh sách đối tác), dùng nguyên bản, cỡ vừa phải, theo brand guideline của chủ sở hữu.
- Không vẽ lại, đổi phong cách, ghép thành dấu mới, hay dùng để ngụ ý được bảo trợ/hợp tác.
- Liệt kê đối tác/khách hàng cần có sự đồng ý của họ trong thực tế.
- Không dùng logo thật làm nguyên liệu tạo logo mới.
- Bộ tranh tỉnh thành màu (bản Pro) là bộ trả phí, không có trong gói mở — không tìm cách tái tạo.
