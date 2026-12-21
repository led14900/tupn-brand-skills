#!/usr/bin/env python3
"""Sinh lại mọi thứ được đóng gói từ các thư mục skill: dist/ và portable/KNOWLEDGE-ALL-IN-ONE.md.

    python3 scripts/build.py           # ghi file
    python3 scripts/build.py --check   # chỉ so, thoát mã 1 nếu dist/ hoặc portable/ đã cũ

Sửa nội dung ở thư mục skill, KHÔNG sửa tay dist/ hay KNOWLEDGE-ALL-IN-ONE.md. Số phiên bản lấy ở
packaging/plugin.json. Zip có mốc giờ cố định nên chạy lại không đổi byte khi nội dung không đổi.
"""
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ["tupn", "design-review-vn", "brand-identity-system-vn", "logo-design-vn", "brand-guideline-vn"]
KNOWLEDGE = "portable/KNOWLEDGE-ALL-IN-ONE.md"


def skill_files(skill):
    return sorted(p for p in (ROOT / skill).rglob("*")
                  if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store")


def make_zip(entries):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name, path in entries:
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, path.read_bytes())
    return buf.getvalue()


def check_skill(skill):
    text = (ROOT / skill / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
    if not m or m.group(1) != skill:
        sys.exit(f"{skill}/SKILL.md: thiếu name/description hoặc name khác tên thư mục")
    if len(m.group(2)) > 1024:
        sys.exit(f"{skill}/SKILL.md: description dài {len(m.group(2))} ký tự, tối đa 1024")
    for ref in re.findall(r"`((?:references|assets|scripts)/[\w.-]+\.\w+)`", text):
        if not (ROOT / skill / ref).is_file():
            sys.exit(f"{skill}/SKILL.md: trỏ tới file không có: {ref}")


def demote(text):
    """Bỏ frontmatter, hạ tiêu đề hai bậc (bỏ qua dòng # trong khối code)."""
    out, code = [], False
    for line in re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).strip().split("\n"):
        if line.lstrip().startswith("```"):
            code = not code
        elif not code and re.match(r"#{1,6} ", line):
            line = "##" + line
        out.append(line)
    return "\n".join(out)


def knowledge(version):
    toc, parts = [], []
    for skill in SKILLS:
        mds = [p for p in skill_files(skill) if p.suffix == ".md"]
        order = {"SKILL.md": 0, "references": 1, "assets": 2}
        mds.sort(key=lambda p: (order[p.relative_to(ROOT / skill).parts[0]], p.name))
        names = [p.relative_to(ROOT / skill).as_posix() for p in mds]
        toc.append(f"- **{skill}**: {', '.join(names)}")
        parts += [f"## [{skill}] {n}\n\n{demote(p.read_text(encoding='utf-8'))}\n" for n, p in zip(names, mds)]
    head = (f"# KIẾN THỨC GỘP — Bộ skill Thiết kế & Nhận diện thương hiệu TUPN (v{version})\n\n"
            "Tác giả: Phạm Ngọc Tú — SĐT/Zalo: 0915451313 — Email: led14900@gmail.com\n\n"
            "File tri thức một tệp cho Custom GPT / Gem / bot không hỗ trợ Agent Skills: gồm toàn bộ SKILL.md, "
            "references và mẫu của 5 skill (tupn là cổng điều phối). Phần thiết kế logo phỏng theo vnlogos "
            "(MIT, © Nguyễn Văn Rin) — xem README.\n\n## Mục lục\n" + "\n".join(toc) + "\n")
    return "\n\n---\n\n".join([head] + parts)


def main():
    version = json.loads((ROOT / "packaging/plugin.json").read_text(encoding="utf-8"))["version"]
    outputs = {KNOWLEDGE: knowledge(version).encode()}
    plugin = [(f".claude-plugin/{n}", ROOT / "packaging" / n) for n in ("plugin.json", "icon.png")]
    plugin += [(n, ROOT / n) for n in ("README.md", "CHANGELOG.md")]
    for skill in SKILLS:
        check_skill(skill)
        files = [(p.relative_to(ROOT).as_posix(), p) for p in skill_files(skill)]
        outputs[f"dist/{skill}.skill"] = make_zip(files)
        plugin += [(f"skills/{n}", p) for n, p in files]
    outputs["dist/TUPN-brand-skills-plugin.zip"] = make_zip(plugin)

    stale = [n for n, data in outputs.items() if not (ROOT / n).is_file() or (ROOT / n).read_bytes() != data]
    if "--check" in sys.argv[1:]:
        print("Đã cũ, chạy scripts/build.py: " + ", ".join(stale) if stale else "dist/ và portable/ khớp nguồn.")
        return 1 if stale else 0
    for n in stale:
        (ROOT / n).write_bytes(outputs[n])
        print("ghi", n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
