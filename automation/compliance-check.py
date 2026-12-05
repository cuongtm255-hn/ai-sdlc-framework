"""Kiểm tra ma trận tuân thủ theo điều khoản (governance/compliance/*.md).

Chạy: python automation/compliance-check.py [--root <repo framework>] [--dir <thư mục ma trận>]
(validate-framework.sh gọi script này). Chỉ dùng thư viện chuẩn.

Kiểm tra:
  - bảng có cột "Mã" phải đúng 7 cột theo README §2; Mã không trùng trong file
  - Q/S, Mức, Xác nhận có giá trị hợp lệ
  - mọi ID trong cột Control tồn tại trong framework (CTL, POL, RULE, DP, AC, RSK, GAP, G0–G7)
  - "Đủ"/"Một phần" có ít nhất một control; "Khoảng trống" có GAP-xxx
  - "Legal-reviewed (REV-YYYY-NNN)" phải có biên bản <dir>/reviews/REV-YYYY-NNN.md
  - ma trận khai báo <!-- completeness: ... --> (có thể nhiều) phải đủ điều khoản và không có mã lạ:
    nist-ai-rmf-1.0 (72) · vn-91-2025 (Điều 1–39) · nist-ssdf-1.1 (42 task) · owasp-llm-2025 (LLM01–10)
    owasp-agentic-2026 (ASI01–10) · eu-ai-act (Art. 1–113 + 4a, 60a, 75a–d; cho phép dải "Art. 28–39", "Art. 75a–75d")
    iso-42001-clauses (4.1–10.2) · iso-42001-annex-a (38 control)
Exit: 0 đạt · 1 có lỗi.
"""
import argparse
import glob
import os
import re
import sys

COLUMNS = ["Mã", "Yêu cầu (tóm tắt)", "Q/S", "Control", "Bằng chứng", "Mức", "Xác nhận"]
QS = {"Q", "S", "Q+S", "—"}
LEVELS = {"Đủ", "Một phần", "Khoảng trống", "Ngoài phạm vi"}
ID_RE = re.compile(r"^(CTL-\d{3}|POL-\d{3}|RULE-\d{3}|DP-[A-Z]+-\d{3}|AC-\d|RSK-\d{3}|GAP-\d{3}|G[0-7])$")
REVIEW_RE = re.compile(r"^Legal-reviewed \((REV-\d{4}-\d{3})\)$")

NIST_COUNTS = {
    "GOVERN": {1: 7, 2: 3, 3: 2, 4: 3, 5: 2, 6: 2},
    "MAP": {1: 6, 2: 3, 3: 5, 4: 2, 5: 2},
    "MEASURE": {1: 3, 2: 13, 3: 3, 4: 3},
    "MANAGE": {1: 4, 2: 4, 3: 2, 4: 3},
}


SSDF_TASKS = {  # NIST SP 800-218 v1.1, Table 1 — 42 task (PW.3.x, PW.4.3, PW.4.5, PW.5.2 đã "Moved to")
    "PO": {1: 3, 2: 3, 3: 3, 4: 2, 5: 2},
    "PS": {1: 1, 2: 1, 3: 2},
    "PW": {1: 3, 2: 1, 4: [1, 2, 4], 5: 1, 6: 2, 7: 2, 8: 2, 9: 2},
    "RV": {1: 3, 2: 2, 3: 4},
}
# ISO/IEC 42001:2023 — TODO(verify) với bản chính thức (bản quyền ISO; danh sách lấy từ nguồn thứ cấp)
ISO42001_ANNEX_A = {2: [2, 3, 4], 3: [2, 3], 4: [2, 3, 4, 5, 6], 5: [2, 3, 4, 5],
                    6: ["1.2", "1.3", "2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.8"],
                    7: [2, 3, 4, 5, 6], 8: [2, 3, 4, 5], 9: [2, 3, 4], 10: [2, 3, 4]}
ISO42001_CLAUSES = ["4.1", "4.2", "4.3", "4.4", "5.1", "5.2", "5.3", "6.1.1", "6.1.2", "6.1.3", "6.1.4",
                    "6.2", "6.3", "7.1", "7.2", "7.3", "7.4", "7.5", "8.1", "8.2", "8.3", "8.4",
                    "9.1", "9.2", "9.3", "10.1", "10.2"]
# EU AI Act — Regulation (EU) 2024/1689, đã sửa bởi Regulation (EU) 2026/1744 (thêm 4a, 60a, 75a–75d)
EU_AI_ACT_ARTICLES = {str(n) for n in range(1, 114)} | {"4a", "60a", "75a", "75b", "75c", "75d"}
EU_ART_RE = re.compile(r"^Art\. (\d+)([a-z]?)(?:\(\d+\))?(?:–(\d+)([a-z]?))?$")


def expected_nist():
    return {f"{fn} {c}.{s}" for fn, cats in NIST_COUNTS.items() for c, n in cats.items() for s in range(1, n + 1)}


def expected_ssdf():
    out = set()
    for grp, practices in SSDF_TASKS.items():
        for p, n in practices.items():
            for t in (n if isinstance(n, list) else range(1, n + 1)):
                out.add(f"{grp}.{p}.{t}")
    return out


def eu_articles(code):
    m = EU_ART_RE.match(code)
    if not m:
        return None
    start, letter, end, end_letter = m.groups()
    if not end:
        return {start + letter}
    if letter or end_letter:  # dải chữ trong cùng một điều, vd. "Art. 75a–75d"
        if start != end or not (letter and end_letter) or letter > end_letter:
            return None
        return {start + chr(c) for c in range(ord(letter), ord(end_letter) + 1)}
    return {str(n) for n in range(int(start), int(end) + 1)} if int(start) < int(end) else None


# marker → (tập điều khoản bắt buộc, hàm code → tập khoá hoặc None, nhãn khi thiếu, có cấm mã lạ không)
COMPLETENESS = {
    "nist-ai-rmf-1.0": (expected_nist(), lambda c: {c}, "subcategory NIST", True),
    "vn-91-2025": ({str(n) for n in range(1, 40)},
                   lambda c: {m.group(1)} if (m := re.match(r"^Đ(\d+)(?:\.|$)", c)) else None, "Điều", False),
    "nist-ssdf-1.1": (expected_ssdf(), lambda c: {c}, "task SSDF", True),
    "owasp-llm-2025": ({f"LLM{n:02d}" for n in range(1, 11)}, lambda c: {c}, "mục OWASP LLM 2025", True),
    "owasp-agentic-2026": ({f"ASI{n:02d}" for n in range(1, 11)}, lambda c: {c}, "mục OWASP Agentic 2026", True),
    "eu-ai-act": (EU_AI_ACT_ARTICLES, eu_articles, "Article EU AI Act", True),
    "iso-42001-annex-a": ({f"A.{a}.{c}" for a, cs in ISO42001_ANNEX_A.items() for c in cs},
                          lambda c: {c}, "control Annex A ISO/IEC 42001", True),
    "iso-42001-clauses": (set(ISO42001_CLAUSES), lambda c: {c}, "điều khoản ISO/IEC 42001", True),
}


def sort_key(k):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", k)]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def defined_ids(root):
    ids = {f"G{i}" for i in range(8)}

    def rows(pattern, files):
        for path in files:
            if os.path.isfile(path):
                ids.update(re.findall(pattern, read(path), re.M))

    j = lambda *p: os.path.join(root, *p)  # noqa: E731
    rows(r"^\| (CTL-\d{3}) \|", [j("governance", "compliance-mapping.md")])
    rows(r"^\| (POL-1\d{2}) \|", [j("governance", "policies", "ai-policy.md")])
    rows(r"\*\*Mã:\*\* (POL-0\d{2})", glob.glob(j("governance", "policies", "*.md")))
    rows(r"^\| (RULE-\d{3}) \|", [j("governance", "policies", "policy-rules.md")])
    rows(r"^\| (DP-[A-Z]+-\d{3}) \|", glob.glob(j("domain-packs", "*", "README.md")))
    rows(r"^\| (AC-\d) ", [j("governance", "policies", "agent-contract.md")])
    rows(r"^\| (RSK-\d{3}) \|", [j("governance", "risk-register.md")])
    return ids


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def check_file(path, ids, gaps, review_dir, errors, stats):
    name = os.path.basename(path)
    text = read(path)
    markers = re.findall(r"<!--\s*completeness:\s*([\w.-]+)\s*-->", text)
    codes, lines = set(), text.splitlines()
    i = 0
    used_gaps = set()
    while i < len(lines):
        line = lines[i]
        if line.startswith("| Mã |"):
            header = split_row(line)
            if header != COLUMNS:
                errors.append(f"{name}:{i+1}: bảng ma trận phải có đúng các cột {COLUMNS}")
            i += 2  # bỏ dòng phân cách
            while i < len(lines) and lines[i].startswith("|"):
                cells = split_row(lines[i])
                where = f"{name}:{i+1}"
                if len(cells) != 7:
                    errors.append(f"{where}: cần 7 cột, có {len(cells)}")
                    i += 1
                    continue
                code, _, qs, ctrl, _, level, conf = cells
                if code in codes:
                    errors.append(f"{where}: Mã '{code}' bị trùng")
                codes.add(code)
                if qs not in QS:
                    errors.append(f"{where}: Q/S '{qs}' không hợp lệ ({', '.join(sorted(QS))})")
                if level not in LEVELS:
                    errors.append(f"{where}: Mức '{level}' không hợp lệ ({', '.join(sorted(LEVELS))})")
                tokens = [] if ctrl in ("—", "") else [t.strip() for t in ctrl.split(",")]
                for t in tokens:
                    if not ID_RE.match(t):
                        errors.append(f"{where}: '{t}' không phải ID control hợp lệ")
                    elif t.startswith("GAP-"):
                        used_gaps.add(t)
                        if t not in gaps:
                            errors.append(f"{where}: {t} chưa được định nghĩa trong README §4")
                    elif t not in ids:
                        errors.append(f"{where}: {t} không tồn tại trong framework")
                real = [t for t in tokens if not t.startswith("GAP-")]
                if level in ("Đủ", "Một phần") and not real:
                    errors.append(f"{where}: mức '{level}' cần ít nhất một control")
                if level == "Khoảng trống" and not any(t.startswith("GAP-") for t in tokens):
                    errors.append(f"{where}: mức 'Khoảng trống' cần GAP-xxx")
                if conf != "Draft":
                    rm = REVIEW_RE.match(conf)
                    if not rm:
                        errors.append(f"{where}: Xác nhận '{conf}' không hợp lệ (Draft | Legal-reviewed (REV-YYYY-NNN))")
                    elif not os.path.isfile(os.path.join(review_dir, rm.group(1) + ".md")):
                        errors.append(f"{where}: thiếu biên bản reviews/{rm.group(1)}.md")
                stats.setdefault(name, {}).setdefault(level, 0)
                stats[name][level] += 1
                stats[name]["_reviewed"] = stats[name].get("_reviewed", 0) + (conf != "Draft")
                i += 1
            continue
        i += 1

    known = [mk for mk in markers if mk in COMPLETENESS]
    for mk in markers:
        if mk not in COMPLETENESS:
            errors.append(f"{name}: completeness '{mk}' không được hỗ trợ")
    claimed = set()
    for mk in known:
        exp, keyfn, label, strict = COMPLETENESS[mk]
        covered = set()
        for c in codes:
            k = keyfn(c)
            if k and k <= exp:
                covered |= k
                claimed.add(c)
        missing = sorted(exp - covered, key=sort_key)
        if missing:
            errors.append(f"{name}: thiếu {label}: {', '.join(missing)}")
    if any(COMPLETENESS[mk][3] for mk in known):
        extra = sorted(codes - claimed, key=sort_key)
        if extra:
            errors.append(f"{name}: mã không thuộc văn bản đã khai báo ({', '.join(known)}): {', '.join(extra)}")
    return used_gaps


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=os.path.dirname(here), help="Thư mục gốc framework (nguồn định nghĩa ID)")
    ap.add_argument("--dir", help="Thư mục ma trận (mặc định <root>/governance/compliance)")
    args = ap.parse_args(argv)
    mdir = args.dir or os.path.join(args.root, "governance", "compliance")
    readme = os.path.join(mdir, "README.md")
    if not os.path.isfile(readme):
        print(f"Không tìm thấy {readme}", file=sys.stderr)
        return 1
    gaps = set(re.findall(r"^\| (GAP-\d{3}) \|", read(readme), re.M))
    ids = defined_ids(args.root) | gaps
    errors, stats, used = [], {}, set()
    files = sorted(p for p in glob.glob(os.path.join(mdir, "*.md")) if os.path.basename(p) != "README.md")
    for path in files:
        used |= check_file(path, ids, gaps, os.path.join(mdir, "reviews"), errors, stats)
    for g in sorted(gaps - used):
        errors.append(f"README.md: {g} không được ma trận nào tham chiếu")

    for name, st in stats.items():
        total = sum(v for k, v in st.items() if not k.startswith("_"))
        parts = " · ".join(f"{k} {st.get(k, 0)}" for k in ("Đủ", "Một phần", "Khoảng trống", "Ngoài phạm vi"))
        print(f"  {name}: {total} dòng — {parts} — đã Legal xác nhận {st.get('_reviewed', 0)}/{total}")
    for e in errors:
        print(f"  ✗ {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
