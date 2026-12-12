"""Kiểm tra mức sẵn sàng của một dự án trước khi bắt đầu pilot (mốc P1 — adoption/pilot/README.md §2).

Chạy tại thư mục gốc dự án:  python .ai-sdlc/automation/pilot-readiness.py [--root .] [--skip-validate]

Kiểm tra tự động (✔ đạt · ✗ thiếu — bắt buộc · ⚠ nên có):
  - validate-framework.sh --project pass (RULE-001..012)
  - owners pilot cần: sponsor, compliance, ai_steward, tech_lead, security (điền trong project-profile.yaml)
  - mỗi ai_tools có approved_ref (AIT-xxx)
  - docs/risk-assessment.md, docs/risk-register.md, docs/evidence-index.md
  - docs/training-log.md có ít nhất một dòng "Đạt"
  - baseline: docs/metrics/inputs-baseline.json hoặc inputs.json có trường "previous"
  - pilot report đã mở: docs/pilot/PLT-*.md
  - có thành phần AI → docs/ai-system-inventory.md (⚠ — đề xuất ADR-0005)
In thêm các mục phải xác nhận thủ công (branch protection, Legal, phạm vi pilot).
Exit: 0 không thiếu mục bắt buộc · 1 còn thiếu.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

PILOT_OWNERS = ["sponsor", "compliance", "ai_steward", "tech_lead", "security"]
MANUAL = [
    "Branch protection: job `compliance` và `ai-disclosure` là required checks (ADOPTION-GUIDE §3 bước 7)",
    "Legal/Compliance đã xác nhận `standards` trong project-profile.yaml",
    "Phạm vi pilot thoả adoption/pilot §1 (khác stack & ngành với pilot còn lại; không phải T4)",
    "Đội đã đọc tiêu chí S1–S8 và đồng ý cách đo",
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def profile_info(text):
    owners = {}
    in_owners = False
    for line in text.splitlines():
        if re.match(r"^\s{2}owners:\s*(#.*)?$", line):
            in_owners = True
            continue
        if in_owners:
            m = re.match(r"^\s{4}(\w+):\s*\"?([^\"#]*)\"?", line)
            if m:
                owners[m.group(1)] = m.group(2).strip()
                continue
            if line.strip() and not line.startswith("    "):
                in_owners = False
    refs = re.findall(r"^\s+approved_ref:\s*\"?([^\"#\n]*)\"?", text, re.M)
    ai = re.search(r"^\s+contains_ai_component:\s*true\b", text, re.M) is not None
    return owners, [r.strip() for r in refs], ai


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    ap.add_argument("--skip-validate", action="store_true", help="Bỏ qua bước chạy validate-framework.sh --project")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.root)
    j = lambda *p: os.path.join(root, *p)  # noqa: E731
    results = []  # (mức, mô tả, ok)

    def check(level, desc, ok):
        results.append((level, desc, ok))

    prof_path = j("project-profile.yaml")
    if not os.path.isfile(prof_path):
        print("✗ Không có project-profile.yaml — chạy bash .ai-sdlc/automation/install.sh trước")
        return 1
    owners, refs, has_ai = profile_info(read(prof_path))

    if not a.skip_validate:
        script = j(".ai-sdlc", "automation", "validate-framework.sh")
        if os.path.isfile(script):
            rc = subprocess.run(["bash", script, "--project"], cwd=root, capture_output=True).returncode
            check("req", "validate-framework.sh --project pass", rc == 0)
        else:
            check("req", "validate-framework.sh --project pass (không tìm thấy .ai-sdlc/automation/validate-framework.sh)", False)
    missing = [o for o in PILOT_OWNERS if not owners.get(o)]
    check("req", "Owners cho pilot đã điền (" + ", ".join(PILOT_OWNERS) + ")" + (f" — thiếu: {', '.join(missing)}" if missing else ""), not missing)
    check("req", "Mỗi công cụ AI có approved_ref (AIT-xxx)" + ("" if refs else " — chưa khai báo ai_tools"),
          bool(refs) and all(refs))
    for rel, desc in (("docs/risk-assessment.md", "Risk assessment"), ("docs/risk-register.md", "Risk register"),
                      ("docs/evidence-index.md", "Evidence index")):
        check("req", f"{desc} ({rel})", os.path.isfile(j(*rel.split("/"))))
    tl = j("docs", "training-log.md")
    check("req", "Training log có ít nhất một người \"Đạt\" (docs/training-log.md)",
          os.path.isfile(tl) and re.search(r"\|\s*Đạt\s*\|", read(tl)) is not None)
    base_ok = os.path.isfile(j("docs", "metrics", "inputs-baseline.json"))
    inp = j("docs", "metrics", "inputs.json")
    if not base_ok and os.path.isfile(inp):
        try:
            data = json.loads(read(inp))
            base_ok = any(isinstance((v or {}).get("previous"), (int, float)) for v in data.values() if isinstance(v, dict))
        except ValueError:
            base_ok = False
    check("req", "Số liệu baseline (docs/metrics/inputs-baseline.json hoặc trường \"previous\" trong inputs.json)", base_ok)
    check("req", "Pilot report đã mở (docs/pilot/PLT-*.md)", bool(glob.glob(j("docs", "pilot", "PLT-*.md"))))
    if has_ai:
        check("rec", "AI System Inventory (docs/ai-system-inventory.md — đề xuất ADR-0005)", os.path.isfile(j("docs", "ai-system-inventory.md")))

    print("== Pilot readiness ==")
    for level, desc, ok in results:
        mark = "✔" if ok else ("✗" if level == "req" else "⚠")
        print(f"  {mark} {desc}")
    print("Xác nhận thủ công (người phụ trách pilot tick vào pilot report §2):")
    for m in MANUAL:
        print(f"  ☐ {m}")
    failed = [d for lv, d, ok in results if lv == "req" and not ok]
    print(f"Kết quả: {'SẴN SÀNG' if not failed else f'CHƯA SẴN SÀNG — thiếu {len(failed)} mục bắt buộc'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
