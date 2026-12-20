#!/usr/bin/env python3
"""Đổi chữ tiếng Việt thành path SVG (outline) bằng một file font — để file logo không còn <text>.

Phỏng theo `chu.py` của vnlogos (skill vn-logo, giấy phép MIT, © Nguyễn Văn Rin,
github.com/RinNguyens/vnlogos — xem LICENSE-vnlogos.txt); viết lại phần tham số và báo lỗi.

Cách dùng:
    pip install fonttools
    python3 text_to_path.py --font BeVietnamPro-Bold.ttf --text "Phin Sớm" --out wordmark.svg
    python3 text_to_path.py --font Font[wght].ttf --wght 700 --text "PHIN SỚM" --tracking 40 --kern "PH:-20,SỚ:10"

Tùy chọn:
    --size 100        cỡ chữ theo đơn vị SVG
    --tracking 0      giãn đều giữa các chữ, phần nghìn của cỡ chữ (như letter-spacing × 1000)
    --kern "Ph:-20"   chỉnh từng cặp (đúng hai ký tự liền nhau trong chuỗi, dấu cách cũng là một ký tự),
                      phần nghìn của cỡ chữ; nhiều cặp cách nhau bằng dấu phẩy
    --wght 700        độ đậm cho font biến thiên (variable); bỏ qua thì dùng độ đậm mặc định của file
    --fill currentColor   màu tô ghi vào mỗi path (currentColor hoặc mã HEX)
    --title "..."     nội dung <title> và aria-label (mặc định là chính đoạn chữ)
    --index 0         số thứ tự font trong file .ttc

Lưu ý:
  - Chữ được chuẩn hóa NFC trước. Font thiếu một chữ thì script báo và KHÔNG ghi file,
    vì chữ lấy từ font khác sẽ lệch kiểu dấu.
  - Script không đọc kerning GPOS của font: nhìn kết quả ở cỡ lớn và nhỏ rồi chỉnh
    --tracking / --kern bằng mắt. Font biến thiên (variable) không kèm --wght sẽ được vẽ ở
    độ đậm mặc định của file (có khi là Thin) — script in tên kiểu đã dùng để kiểm lại.
  - Path sinh từ font dùng luật tô mặc định (nonzero), nên svg_lint sẽ cảnh báo "nhiều đường con
    mà không có evenodd": với chữ outline từ font đây là cảnh báo chấp nhận được, miễn lỗ chữ
    (a, o, đ, ô…) hiện đúng khi nhìn bản render.
  - Ghi lại font, phiên bản, giấy phép và các tham số đã dùng vào bàn giao ("bản chữ sống").
Mã thoát: 0 xong, 2 thiếu chữ / sai tham số / thiếu fontTools.
"""
import argparse
import sys
import unicodedata


def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--font", required=True)
    ap.add_argument("--text", required=True)
    ap.add_argument("--out")
    ap.add_argument("--size", type=float, default=100)
    ap.add_argument("--tracking", type=float, default=0)
    ap.add_argument("--kern", default="")
    ap.add_argument("--fill", default="currentColor")
    ap.add_argument("--title")
    ap.add_argument("--index", type=int, default=0)
    ap.add_argument("--wght", type=float)
    a = ap.parse_args()

    try:
        from fontTools.pens.boundsPen import BoundsPen
        from fontTools.pens.svgPathPen import SVGPathPen
        from fontTools.pens.transformPen import TransformPen
        from fontTools.ttLib import TTFont
    except ImportError:
        print("Thiếu fontTools: pip install fonttools. Không cài được thì outline chữ bằng "
              "Figma / Illustrator / Inkscape (Create outlines / Object to Path).", file=sys.stderr)
        return 2
    try:
        with open(a.font, "rb") as fh:
            is_collection = fh.read(4) == b"ttcf"
        font = TTFont(a.font, fontNumber=a.index) if is_collection else TTFont(a.font)
    except Exception as e:
        print(f"LỖI: không đọc được font {a.font} ({type(e).__name__}: {e})", file=sys.stderr)
        return 2

    style = ""
    if "fvar" in font:
        axes = {ax.axisTag: ax for ax in font["fvar"].axes}
        if a.wght is not None and "wght" in axes:
            from fontTools.varLib import instancer
            ax = axes["wght"]
            wght = max(ax.minValue, min(ax.maxValue, a.wght))
            font = instancer.instantiateVariableFont(font, {"wght": wght})
            style = f" (variable, wght={fmt(wght)})"
        elif "wght" in axes:
            style = f" (variable, độ đậm mặc định wght={fmt(axes['wght'].defaultValue)} — thêm --wght để đổi)"
    elif a.wght is not None:
        print("ghi chú: font không phải font biến thiên, bỏ qua --wght", file=sys.stderr)

    text = unicodedata.normalize("NFC", a.text)
    if not text.strip():
        print("LỖI: --text đang rỗng", file=sys.stderr)
        return 2
    cmap = font.getBestCmap() or {}
    missing = sorted({c for c in text if not c.isspace() and ord(c) not in cmap})
    if missing:
        print("LỖI: font thiếu chữ " + " ".join(missing) + " — không ghi file; chọn font khác đủ dấu tiếng Việt.",
              file=sys.stderr)
        return 2

    kern = {}
    for item in filter(None, (k.strip() for k in a.kern.split(","))):
        pair, sep, val = item.rpartition(":")
        pair = unicodedata.normalize("NFC", pair)
        try:
            if not sep or len(pair) != 2:
                raise ValueError
            kern[pair] = float(val)
        except ValueError:
            print(f"LỖI: --kern cần dạng \"XY:số\" với đúng hai ký tự trước dấu ':' (đang là \"{item}\")",
                  file=sys.stderr)
            return 2

    scale = a.size / font["head"].unitsPerEm
    gs = font.getGlyphSet()
    hmtx = font["hmtx"]
    ascender = font["hhea"].ascent * scale
    x, paths = 0.0, []
    bounds = BoundsPen(gs)
    for i, ch in enumerate(text):
        gname = cmap.get(ord(ch))
        adv = hmtx[gname][0] * scale if gname else a.size * 0.25
        if gname and not ch.isspace():
            matrix = (scale, 0, 0, -scale, x, ascender)
            pen = SVGPathPen(gs, ntos=fmt)
            gs[gname].draw(TransformPen(pen, matrix))
            d = pen.getCommands()
            if d:
                paths.append(d)
            gs[gname].draw(TransformPen(bounds, matrix))
        x += adv + a.tracking * a.size / 1000
        if i + 1 < len(text):
            x += kern.get(text[i] + text[i + 1], 0) * a.size / 1000

    if not bounds.bounds:
        print("LỖI: không có nét nào để vẽ", file=sys.stderr)
        return 2
    x0, y0, x1, y1 = bounds.bounds
    pad = a.size * 0.02
    vb = f"{fmt(x0 - pad)} {fmt(y0 - pad)} {fmt(x1 - x0 + 2 * pad)} {fmt(y1 - y0 + 2 * pad)}"

    def esc(s):
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

    title = esc(a.title or text)
    body = "\n".join(f'<path fill="{esc(a.fill)}" d="{d}"/>' for d in paths)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{title}">\n'
           f"<title>{title}</title>\n{body}\n</svg>\n")
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(svg)
        name = font["name"].getDebugName(4) or a.font
        print(f"{a.out}: {len(paths)} path, viewBox {vb} — font {name}{style}, cỡ {fmt(a.size)}, "
              f"tracking {fmt(a.tracking)}, kern \"{a.kern}\"")
    else:
        sys.stdout.write(svg)
    return 0


if __name__ == "__main__":
    sys.exit(main())
