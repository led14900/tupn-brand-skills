#!/usr/bin/env python3
"""Đo tỉ lệ tương phản WCAG 2.x giữa các màu. Không cần thư viện ngoài.

Chế độ vai (mặc định) — đo ink/brand/accent với nền paper:
    python3 contrast.py <paper> <ink> [brand] [accent]
    python3 contrast.py "#F4ECDF" "#2B211B" "#8A4521" "#C98A2E"
    python3 contrast.py --json "#1B1511" "#EFE4D2" "#D98B55"
    Sàn: ink >= 4.5:1, brand >= 3:1, accent >= 3:1.
    Accent dưới sàn chỉ là cảnh báo (đừng dùng cho chữ), trừ khi thêm
    --accent-in-master (accent có vẽ trong file logo) thì tính là lỗi.

Chế độ cặp — lập bảng "chữ nào trên nền nào" cho guideline:
    python3 contrast.py --pairs "#FFFFFF" "#F4ECDF" "#2B211B" "#8A4521"
    In mọi cặp màu kèm mức: AA chữ thường (>= 4.5), chỉ chữ lớn/đồ họa (>= 3),
    không dùng cho chữ (< 3). Chế độ này chỉ báo cáo, luôn thoát mã 0.

Định dạng màu nhận: #RGB, #RRGGBB, #RGBA, #RRGGBBAA, RRGGBB (không dấu #),
rgb(138, 38, 68), rgb(138 38 68), rgba(138,38,68,0.5), rgb(54% 15% 27%),
white/black. Màu có alpha được trộn lên nền (paper) trước khi đo;
nền có alpha được trộn lên trắng. Luôn đặt màu trong dấu nháy.

Mã thoát: 0 đạt, 1 có màu dưới sàn, 2 sai cú pháp hoặc mã màu.
"""
import json
import re
import sys

FLOORS = {"ink": 4.5, "brand": 3.0, "accent": 3.0}
ROLES = ["ink", "brand", "accent"]
NAMED = {"white": (255, 255, 255, 1.0), "black": (0, 0, 0, 1.0)}


class ColorError(ValueError):
    pass


def _clamp(x, lo, hi):
    return max(lo, min(hi, x))


def parse_color(value):
    """Trả về (r, g, b, alpha) với r,g,b trong 0..255 và alpha trong 0..1."""
    raw = value.strip()
    v = raw.lower()
    if v in NAMED:
        return NAMED[v]
    m = re.fullmatch(r"rgba?\(\s*(.+?)\s*\)", v)
    if m:
        parts = [p for p in re.split(r"[\s,/]+", m.group(1)) if p]
        if len(parts) not in (3, 4):
            raise ColorError(f"Mã màu không hợp lệ: {raw}")
        try:
            rgb = []
            for p in parts[:3]:
                n = float(p[:-1]) * 2.55 if p.endswith("%") else float(p)
                rgb.append(_clamp(n, 0, 255))
            alpha = 1.0
            if len(parts) == 4:
                p = parts[3]
                alpha = float(p[:-1]) / 100 if p.endswith("%") else float(p)
        except ValueError:
            raise ColorError(f"Mã màu không hợp lệ: {raw}") from None
        return (rgb[0], rgb[1], rgb[2], _clamp(alpha, 0.0, 1.0))
    h = v.lstrip("#")
    if re.fullmatch(r"[0-9a-f]+", h) and len(h) in (3, 4, 6, 8):
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        alpha = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return (r, g, b, alpha)
    raise ColorError(f"Mã màu không hợp lệ: {raw} (dùng #RRGGBB hoặc rgb(r,g,b))")


def over(fg, bg):
    """Trộn màu fg (có alpha) lên nền bg đặc."""
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3)) + (1.0,)


def to_hex(c):
    return "#" + "".join(f"{int(round(x)):02X}" for x in c[:3])


def luminance(c):
    def channel(x):
        x = x / 255
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(x) for x in c[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio_rgb(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def ratio(a, b):
    """Tương phản giữa hai chuỗi màu; màu thứ hai được trộn lên màu thứ nhất nếu có alpha."""
    bg = over(parse_color(a), (255, 255, 255, 1.0))
    fg = over(parse_color(b), bg)
    return ratio_rgb(bg, fg)


def level(r):
    if r >= 7:
        return "AAA chữ thường"
    if r >= 4.5:
        return "AA chữ thường"
    if r >= 3:
        return "chỉ chữ lớn/đồ họa"
    return "KHÔNG dùng cho chữ"


def run_roles(args, as_json, strict_accent):
    paper_in, others = args[0], args[1:4]
    notes = []
    paper_raw = parse_color(paper_in)
    if paper_raw[3] < 1:
        notes.append(f"paper {paper_in} có alpha: đã trộn lên nền trắng")
    paper = over(paper_raw, (255, 255, 255, 1.0))
    if len(args) > 4:
        notes.append(f"bỏ qua {len(args) - 4} màu thừa (chế độ vai nhận tối đa 4 màu; dùng --pairs để đo nhiều màu)")
    results, failed = [], False
    for role, color in zip(ROLES, others):
        c = parse_color(color)
        if c[3] < 1:
            notes.append(f"{role} {color} có alpha: đo màu sau khi trộn lên paper ({to_hex(over(c, paper))})")
        r = round(ratio_rgb(paper, over(c, paper)), 2)
        ok = r >= FLOORS[role]
        if role != "accent" or strict_accent:
            failed |= not ok
        results.append({"role": role, "color": color, "ratio": r,
                        "floor": FLOORS[role], "pass": ok})
    if as_json:
        print(json.dumps({"paper": paper_in, "results": results, "notes": notes,
                          "failed": failed}, ensure_ascii=False, indent=2))
    else:
        print(f"paper {paper_in}")
        for x in results:
            if x["pass"]:
                mark = "ĐẠT"
            elif x["role"] == "accent" and not strict_accent:
                mark = "CẢNH BÁO: đừng dùng cho chữ"
            else:
                mark = "DƯỚI SÀN"
            print(f"  {x['role']:<7} {x['color']:<9} {x['ratio']:>5.2f}:1  (sàn {x['floor']}:1)  {mark}")
        for n in notes:
            print(f"  ghi chú: {n}")
        if failed:
            print("→ Sửa màu (đậm hơn trên nền sáng, sáng hơn trên nền tối), không hạ sàn.")
    return 1 if failed else 0


def run_pairs(args, as_json):
    colors = [(a, over(parse_color(a), (255, 255, 255, 1.0))) for a in args]
    rows = []
    for i, (na, ca) in enumerate(colors):
        for nb, cb in colors[i + 1:]:
            r = round(ratio_rgb(ca, cb), 2)
            rows.append({"a": na, "b": nb, "ratio": r, "level": level(r)})
    rows.sort(key=lambda x: -x["ratio"])
    if as_json:
        print(json.dumps({"pairs": rows}, ensure_ascii=False, indent=2))
    else:
        print("Cặp màu (chữ trên nền hoặc ngược lại) — tương phản — mức dùng")
        for x in rows:
            print(f"  {x['a']:<10} × {x['b']:<10} {x['ratio']:>5.2f}:1  {x['level']}")
        print("Chữ lớn = từ khoảng 18 pt (24 px) thường hoặc 14 pt (18,5 px) đậm trở lên.")
    return 0


def main(argv):
    flags = {a for a in argv if a.startswith("--")}
    unknown = flags - {"--json", "--accent-in-master", "--pairs", "--help"}
    args = [a for a in argv if not a.startswith("--")]
    if unknown:
        print(f"Tùy chọn không hỗ trợ: {' '.join(sorted(unknown))}\n")
        print(__doc__)
        return 2
    if "--help" in flags or len(args) < 2:
        print(__doc__)
        return 2
    try:
        if "--pairs" in flags:
            return run_pairs(args, "--json" in flags)
        return run_roles(args, "--json" in flags, "--accent-in-master" in flags)
    except ColorError as e:
        print(f"LỖI: {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
