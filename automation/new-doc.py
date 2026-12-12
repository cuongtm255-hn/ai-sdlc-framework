"""Tạo tài liệu dự án từ một template của framework, viết lại link tương đối cho đúng vị trí mới.

Template nằm trong .ai-sdlc/templates/ và link tới tài liệu framework bằng đường dẫn tương đối
(vd. ../governance/risk-register.md). Copy nguyên văn sang docs/ của dự án sẽ làm gãy các link đó và
validate-framework.sh --project báo lỗi. Script này copy rồi tính lại mọi link tương đối để vẫn trỏ
đúng file trong .ai-sdlc/. Không ghi đè file đã có.

Chạy tại thư mục gốc dự án:
  python .ai-sdlc/automation/new-doc.py <template> <đích>
  vd. python .ai-sdlc/automation/new-doc.py risk-assessment docs/risk-assessment.md
      python .ai-sdlc/automation/new-doc.py pilot-report docs/pilot/PLT-001.md
<template>: tên ngắn (risk-assessment), tên file (risk-assessment.template.md) hoặc đường dẫn.
Exit: 0 đã tạo · 1 đích đã tồn tại · 2 không tìm thấy template / tham số sai.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FW = os.path.dirname(HERE)
# [text](target) — bỏ qua link ngoài (scheme:), anchor nội bộ (#), đường dẫn tuyệt đối (/) và ảnh/placeholder <...>
LINK = re.compile(r"(\]\()([^)\s]+)(\))")


def resolve_template(name):
    cands = [name, os.path.join(FW, "templates", name), os.path.join(FW, "templates", name + ".template.md")]
    for c in cands:
        if os.path.isfile(c):
            return os.path.abspath(c)
    return None


def rewrite(text, src_dir, dst_dir):
    def fix(m):
        target = m.group(2)
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith(("#", "/", "<")):
            return m.group(0)
        path, sep, anchor = target.partition("#")
        if not path:
            return m.group(0)
        absolute = os.path.normpath(os.path.join(src_dir, path))
        if not os.path.exists(absolute):
            return m.group(0)  # link vốn đã gãy/placeholder: giữ nguyên để validate báo
        try:
            new = os.path.relpath(absolute, dst_dir).replace(os.sep, "/")
        except ValueError:  # khác ổ đĩa (Windows): dùng đường dẫn tuyệt đối thì không di chuyển được — giữ nguyên
            return m.group(0)
        return m.group(1) + new + sep + anchor + m.group(3)
    return LINK.sub(fix, text)


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("template")
    ap.add_argument("dest")
    a = ap.parse_args(argv)
    src = resolve_template(a.template)
    if not src:
        avail = sorted(f[: -len(".template.md")] for f in os.listdir(os.path.join(FW, "templates")) if f.endswith(".template.md"))
        print(f"✗ Không tìm thấy template '{a.template}'. Có: {', '.join(avail)}", file=sys.stderr)
        return 2
    dest = os.path.abspath(a.dest)
    if os.path.exists(dest):
        print(f"✗ {a.dest} đã tồn tại — không ghi đè", file=sys.stderr)
        return 1
    with open(src, encoding="utf-8") as f:
        text = f.read()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(rewrite(text, os.path.dirname(src), os.path.dirname(dest)))
    print(f"✔ {a.dest} (từ {os.path.relpath(src).replace(os.sep, '/')})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
