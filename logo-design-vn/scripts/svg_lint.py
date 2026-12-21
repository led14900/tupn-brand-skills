#!/usr/bin/env python3
"""Soát file SVG logo theo luật của skill logo-design-vn. Không cần thư viện ngoài.

Cách dùng:
    python3 svg_lint.py symbol.svg [wordmark.svg ...]
    python3 svg_lint.py --strict symbol.svg      # cảnh báo cũng tính là lỗi

Đọc cả thuộc tính trực tiếp (fill="...") lẫn thuộc tính style="fill:...;stroke:..."
và giá trị thừa kế từ <g> cha.

LỖI (thoát mã 1):
  - không đọc được file / XML hỏng; gốc không phải <svg>; thiếu viewBox
  - <text>, <tspan>, <image>, <foreignObject>, <filter>, gradient, <pattern>,
    <mask>, <clipPath>, <use>, <symbol>, <marker>, <style>, <script>, hoạt ảnh
  - hình còn stroke (chưa đổi nét thành mảng); <line>/<polyline> (chỉ sống nhờ stroke)
  - transform; fill/stroke dùng url(...); thuộc tính filter, mask, clip-path
CẢNH BÁO:
  - opacity / fill-opacity < 1 (bản một màu, khắc, thêu không giữ được độ trong)
  - tọa độ quá 2 chữ số thập phân; path quá 300 lệnh (dấu hiệu trace/AI sinh)
  - quá 4 màu; có <g>; path nhiều đường con mà không khai fill-rule
  - hình không khai fill (mặc định đen); <svg> có width/height cố định
  - thiếu <title>; file tên có "mono" mà dùng màu khác currentColor;
    file tên có symbol/favicon/app-icon/maskable mà viewBox không vuông
Mã thoát: 0 sạch (hoặc chỉ có cảnh báo), 1 có lỗi, 2 sai cú pháp lệnh.
"""
import os
import re
import sys
import xml.etree.ElementTree as ET

BANNED = {"text", "tspan", "textPath", "image", "foreignObject", "filter",
          "linearGradient", "radialGradient", "meshGradient", "pattern",
          "style", "script", "mask", "clipPath", "use", "symbol", "marker",
          "animate", "animateTransform", "animateMotion", "set"}
SHAPES = {"path", "rect", "circle", "ellipse", "polygon", "polyline", "line"}
STROKE_ONLY = {"line", "polyline"}
INHERITED = ("fill", "stroke", "stroke-width", "fill-rule")
GEOM_ATTRS = ("x", "y", "width", "height", "cx", "cy", "r", "rx", "ry",
              "x1", "y1", "x2", "y2", "points")
NAMED = {"white": "#ffffff", "black": "#000000"}
LONG_DEC = re.compile(r"\d+\.\d{3,}")


def local(tag):
    return tag.split("}", 1)[-1] if isinstance(tag, str) else ""


def style_dict(el):
    """Gộp thuộc tính trình bày và style="..." (style thắng)."""
    props = {local(k): v.strip() for k, v in el.attrib.items()}
    for part in props.get("style", "").split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            props[k.strip().lower()] = v.strip()
    return props


def norm_color(v):
    v = v.strip().lower()
    if v in NAMED:
        return NAMED[v]
    m = re.fullmatch(r"#([0-9a-f]{3,8})", v)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        return "#" + h[:6]
    m = re.fullmatch(r"rgba?\(\s*(\d+)[\s,]+(\d+)[\s,]+(\d+).*\)", v)
    if m:
        return "#" + "".join(f"{min(255, int(x)):02x}" for x in m.groups())
    return v


def as_float(v, default=None):
    try:
        return float(re.sub(r"[a-z%]+$", "", v.strip().lower()))
    except (ValueError, AttributeError):
        return default


def lint(path):
    errors, warns = [], []
    try:
        root = ET.parse(path).getroot()
    except FileNotFoundError:
        return ["không tìm thấy file"], []
    except (OSError, ET.ParseError) as e:
        return [f"không đọc được file SVG: {e}"], []
    if local(root.tag) != "svg":
        errors.append("phần tử gốc không phải <svg>")
    rp = style_dict(root)
    name = os.path.basename(path).lower()
    vb = rp.get("viewBox")
    if not vb:
        errors.append("thiếu viewBox")
    else:
        nums = [as_float(x) for x in re.split(r"[\s,]+", vb.strip())]
        if len(nums) != 4 or None in nums or nums[2] <= 0 or nums[3] <= 0:
            errors.append(f"viewBox không hợp lệ: \"{vb}\"")
        elif any(k in name for k in ("symbol", "favicon", "app-icon", "maskable")) and abs(nums[2] - nums[3]) > 0.01:
            warns.append(f"viewBox {nums[2]:g}×{nums[3]:g} không vuông: symbol/favicon/app icon nên dựng trên lưới vuông")
    if "width" in rp or "height" in rp:
        warns.append("<svg> có width/height cố định: bỏ đi, để viewBox quyết định")
    if not any(local(c.tag) == "title" and (c.text or "").strip() for c in root):
        warns.append("thiếu <title> (tên thương hiệu cho trình đọc màn hình)")

    colors = set()

    def walk(el, inherited):
        tag = local(el.tag)
        p = style_dict(el)
        eff = dict(inherited)
        for k in INHERITED:
            if k in p:
                eff[k] = p[k]
        if tag in BANNED:
            errors.append(f"có <{tag}> (không được dùng trong file logo)")
        if tag == "g":
            warns.append("có <g>: nên làm phẳng các hình")
        if "transform" in p:
            errors.append(f"<{tag}> có transform: áp transform vào tọa độ")
        for key in ("filter", "mask", "clip-path"):
            if p.get(key, "none") != "none":
                errors.append(f"<{tag}> có {key}")
        for key in ("opacity", "fill-opacity"):
            val = as_float(p.get(key, "1"), 1.0)
            if val is not None and p.get(key, "").strip().endswith("%"):
                val /= 100
            if val is not None and val < 1:
                warns.append(f"<{tag}> có {key}={p[key]}: bản một màu/khắc/thêu không giữ được độ trong — dùng màu đặc")
        for key in ("fill", "stroke"):
            if p.get(key, "").startswith("url("):
                errors.append(f"<{tag}> {key} dùng url(): gradient/pattern không được phép")
        if tag in SHAPES:
            stroke = eff.get("stroke", "none")
            width = as_float(eff.get("stroke-width", "1"), 1.0)
            if stroke not in ("none", "transparent") and width != 0:
                errors.append(f"<{tag}> dùng stroke: đổi nét thành mảng (outline stroke)")
            if tag in STROKE_ONLY:
                errors.append(f"<{tag}> chỉ hiện nhờ stroke: vẽ lại thành mảng có fill")
            fill = eff.get("fill")
            if fill is None:
                warns.append(f"<{tag}> không khai fill (mặc định đen): ghi rõ màu hoặc currentColor")
                colors.add("#000000")
            elif fill not in ("none", "transparent", "currentColor", "currentcolor") and not fill.startswith("url("):
                colors.add(norm_color(fill))
            if stroke not in ("none", "transparent", "currentColor", "currentcolor") and not stroke.startswith("url("):
                colors.add(norm_color(stroke))
            for key in GEOM_ATTRS:
                found = LONG_DEC.findall(p.get(key, ""))
                if found:
                    warns.append(f"<{tag}> {key} có số quá 2 chữ số thập phân (ví dụ {found[0]})")
        if tag == "path":
            d = p.get("d", "")
            cmds = len(re.findall(r"[MmLlHhVvCcSsQqTtAaZz]", d))
            if cmds > 300:
                warns.append(f"path có {cmds} lệnh: dấu hiệu trace/AI sinh, nên vẽ lại gọn")
            found = LONG_DEC.findall(d)
            if found:
                warns.append(f"path có {len(found)} số quá 2 chữ số thập phân (ví dụ {found[0]})")
            subpaths = len(re.findall(r"[Mm]", d))
            if subpaths > 1 and eff.get("fill-rule") not in ("evenodd", "nonzero"):
                warns.append("path nhiều đường con mà không khai fill-rule: hình khoét lỗ dùng evenodd, chữ outline dùng nonzero")
        for child in el:
            walk(child, eff)

    walk(root, {})
    if "mono" in name and colors:
        warns.append(f"bản đơn sắc nên chỉ dùng currentColor, đang có: {', '.join(sorted(colors))}")
    if len(colors) > 4:
        warns.append(f"dùng {len(colors)} màu ({', '.join(sorted(colors))}): tối đa 4, tốt nhất 3")
    return errors, warns


def main(argv):
    strict = "--strict" in argv
    unknown = [a for a in argv if a.startswith("--") and a not in ("--strict", "--help")]
    files = [a for a in argv if not a.startswith("--")]
    if unknown:
        print(f"Tùy chọn không hỗ trợ: {' '.join(unknown)}\n")
    if unknown or not files or "--help" in argv:
        print(__doc__)
        return 2
    bad = False
    for f in files:
        errors, warns = lint(f)
        errors = list(dict.fromkeys(errors))
        warns = list(dict.fromkeys(warns))
        print(f"== {f}: {len(errors)} lỗi, {len(warns)} cảnh báo")
        for e in errors:
            print(f"  LỖI      {e}")
        for w in warns:
            print(f"  CẢNH BÁO {w}")
        bad |= bool(errors) or (strict and bool(warns))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
