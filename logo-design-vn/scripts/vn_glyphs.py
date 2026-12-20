#!/usr/bin/env python3
"""Kiểm font có đủ chữ tiếng Việt không.

Bộ kiểm đầy đủ gồm 146 ký tự: 12 nguyên âm (a ă â e ê i o ô ơ u ư y) × 6 thanh
(ngang, huyền, sắc, hỏi, ngã, nặng) × thường/hoa, cùng đ Đ. Trong đó 134 ký tự
là riêng của tiếng Việt, 12 ký tự là chữ Latin cơ bản.

Cách dùng:
    pip install fonttools
    python3 vn_glyphs.py BeVietnamPro-Bold.ttf [Font2.otf Font3.ttc ...]
    python3 vn_glyphs.py Font.ttf --text "Phin Sớm"   # chỉ kiểm các chữ trong tên

Với --text, script kiểm đúng các ký tự đã gõ (tính là lỗi nếu thiếu) và báo thêm
(chỉ cảnh báo) nếu bản IN HOA / in thường của tên thiếu chữ — vì tên hay được
dùng cả hai kiểu. File .ttc/.otc được kiểm từng font bên trong.

Thiếu một chữ là máy in/trình duyệt sẽ lấy chữ đó từ font khác, dấu lệch kiểu.
Nếu font không có chữ dựng sẵn nhưng có chữ gốc + dấu tổ hợp, script ghi
"có thể ghép" — khi đó phải render thử và nhìn bằng mắt, đừng coi là đủ.
Script chỉ kiểm font CÓ chữ hay không, không kiểm dấu vẽ đẹp hay xấu.

Mã thoát: 0 đủ, 1 thiếu chữ, 2 sai cú pháp / thiếu fontTools / không đọc được font.
"""
import sys
import unicodedata

VOWELS = "aăâeêioôơuưy"
TONES = ["", "\u0300", "\u0301", "\u0309", "\u0303", "\u0323"]  # ngang huyền sắc hỏi ngã nặng
DONG = "\u20ab"  # ₫


def vietnamese_chars():
    chars = set()
    for v in VOWELS:
        for t in TONES:
            c = unicodedata.normalize("NFC", v + t)
            chars.add(c)
            chars.add(c.upper())
    chars.update("đĐ")
    return sorted(chars)


def composable(ch, cmap):
    """True nếu font có đủ chữ gốc + dấu tổ hợp để ghép ra ch."""
    parts = unicodedata.normalize("NFD", ch)
    return len(parts) > 1 and all(ord(p) in cmap for p in parts)


def needed_from_text(text):
    return sorted(c for c in set(unicodedata.normalize("NFC", text)) if not c.isspace())


def check(label, cmap, needed, text):
    missing = [c for c in needed if ord(c) not in cmap]
    have = f"{len(needed) - len(missing)}/{len(needed)}"
    if missing:
        can = [c for c in missing if composable(c, cmap)]
        print(f"{label}: THIẾU {have} — {' '.join(missing)}")
        if can:
            print(f"  ghi chú: {len(can)}/{len(missing)} chữ thiếu có thể ghép từ chữ gốc + dấu tổ hợp "
                  f"({' '.join(can[:12])}{' …' if len(can) > 12 else ''}) — render thử và kiểm bằng mắt")
    else:
        print(f"{label}: ĐỦ {have}")
    if text:
        for kind, variant in (("IN HOA", text.upper()), ("in thường", text.lower())):
            extra = [c for c in needed_from_text(variant) if c not in needed and ord(c) not in cmap]
            if extra:
                print(f"  cảnh báo: bản {kind} của tên thiếu {' '.join(extra)}")
    elif ord(DONG) not in cmap:
        print(f"  ghi chú: không có ký hiệu đồng ({DONG}) — cần thì viết \"đ\" hoặc \"VND\"")
    return bool(missing)


def main(argv):
    argv = list(argv)
    if not argv or "--help" in argv:
        print(__doc__)
        return 2
    text = None
    if "--text" in argv:
        i = argv.index("--text")
        if i + 1 >= len(argv):
            print("LỖI: --text cần một chuỗi theo sau, ví dụ --text \"Phin Sớm\"")
            return 2
        text = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
        if not text.strip():
            print("LỖI: chuỗi sau --text đang rỗng")
            return 2
    unknown = [a for a in argv if a.startswith("--")]
    if unknown:
        print(f"LỖI: tùy chọn không hỗ trợ: {' '.join(unknown)}")
        return 2
    if not argv:
        print("LỖI: chưa đưa file font (.ttf, .otf, .ttc, .woff, .woff2)")
        return 2
    try:
        from fontTools.ttLib import TTCollection, TTFont
    except ImportError:
        print("Thiếu fontTools: pip install fonttools\n"
              "Không cài được thì kiểm tay: gõ chuỗi thử trong references/chu-viet.md bằng font đó và nhìn.")
        return 2
    needed = needed_from_text(text) if text else vietnamese_chars()
    bad = unreadable = False
    for path in argv:
        try:
            with open(path, "rb") as fh:
                is_collection = fh.read(4) == b"ttcf"
            if is_collection:
                fonts = list(TTCollection(path).fonts)
            else:
                fonts = [TTFont(path, lazy=True)]
            for n, font in enumerate(fonts):
                cmap = font.getBestCmap() or {}
                label = f"{path}#{n}" if len(fonts) > 1 else path
                bad |= check(label, cmap, needed, text)
        except FileNotFoundError:
            print(f"{path}: LỖI không tìm thấy file")
            unreadable = True
        except Exception as e:  # font hỏng, định dạng lạ, thiếu brotli cho woff2…
            print(f"{path}: LỖI không đọc được font ({type(e).__name__}: {e})")
            unreadable = True
    if bad:
        return 1
    return 2 if unreadable else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
