"""Self-test cho automation/compliance-check.py: ma trận thật phải đạt; mỗi lỗi cài vào phải bị bắt.

Chạy: python automation/tests/compliance_test.py   (run-tests.sh gọi script này)
"""
import contextlib
import importlib.util
import io
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location("compliance_check", os.path.join(ROOT, "automation", "compliance-check.py"))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

SRC = os.path.join(ROOT, "governance", "compliance")
NIST, VN = "nist-ai-rmf.md", "vn-bvdlcn-2025.md"
failures = []


def run(mdir):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = cc.main(["--root", ROOT, "--dir", mdir])
    return rc, buf.getvalue()


def mutate(fname, old, new, expect, review=None):
    with tempfile.TemporaryDirectory() as d:
        mdir = os.path.join(d, "compliance")
        shutil.copytree(SRC, mdir)
        p = os.path.join(mdir, fname)
        s = open(p, encoding="utf-8").read()
        assert old in s, (fname, old)
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))
        if review:
            os.makedirs(os.path.join(mdir, "reviews"), exist_ok=True)
            open(os.path.join(mdir, "reviews", review), "w", encoding="utf-8").write("# biên bản\n")
        rc, out = run(mdir)
    if expect is None:
        ok = rc == 0
    else:
        ok = rc == 1 and expect in out
    if not ok:
        failures.append(f"{fname}: '{old[:40]}' → mong đợi {'đạt' if expect is None else repr(expect)}, rc={rc}")
        print(f"  ✗ {failures[-1]}\n{out}")


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    print("== compliance-check.py ==")
    rc, out = run(SRC)
    if rc != 0:
        failures.append("ma trận thật không đạt")
        print(out)

    row = "| GOVERN 1.3 | Mức độ hoạt động quản lý rủi ro tương xứng khẩu vị rủi ro | Q+S | POL-003, POL-005, CTL-002, RULE-005, RULE-006 |"
    mutate(NIST, row, row.replace("CTL-002", "CTL-999"), "CTL-999 không tồn tại")
    mutate(NIST, row, row.replace("RULE-006", "RULE-099"), "RULE-099 không tồn tại")
    mutate(NIST, row, row.replace("CTL-002", "ctl2"), "'ctl2' không phải ID")
    mutate(NIST, "| GAP-006 | — | Khoảng trống |", "| — | — | Khoảng trống |", "cần GAP-xxx")
    mutate(NIST, "| GAP-006 | — | Khoảng trống |", "| GAP-099 | — | Khoảng trống |", "GAP-099 chưa được định nghĩa")
    mutate(NIST, "| Ngoài phạm vi | Draft |", "| Tạm ổn | Draft |", "Mức 'Tạm ổn' không hợp lệ")
    mutate(NIST, "| Q+S | — | — | Ngoài phạm vi |", "| QS | — | — | Ngoài phạm vi |", "Q/S 'QS' không hợp lệ")
    mutate(NIST, "| MAP 1.3 |", "| MAP 1.2 |", "Mã 'MAP 1.2' bị trùng")
    # xoá một dòng NIST → thiếu subcategory
    mutate(NIST, "| MEASURE 2.12 |", "| MEASURE 9.9 |", "thiếu subcategory NIST: MEASURE 2.12")
    mutate(VN, "| Đ5 |", "| Đ50 |", "thiếu Điều: 5")
    # Legal-reviewed: thiếu biên bản → lỗi; có biên bản → đạt; AI không thể "tự xác nhận" bằng chữ tuỳ ý
    last = "| Một phần | Draft |\n\n## MAP"
    reviewed = "| Một phần | Legal-reviewed (REV-2026-001) |\n\n## MAP"
    mutate(NIST, last, reviewed, "thiếu biên bản reviews/REV-2026-001.md")
    mutate(NIST, last, reviewed, None, review="REV-2026-001.md")
    mutate(NIST, last, "| Một phần | Approved |\n\n## MAP", "Xác nhận 'Approved' không hợp lệ")
    mutate(NIST, "| Mã | Yêu cầu (tóm tắt) | Q/S | Control |", "| Mã | Yêu cầu | Q/S | Control |", "phải có đúng các cột")
    # completeness của các khung v0.8
    SSDF, OWASP, EU, ISO = "nist-ssdf.md", "owasp-llm-agentic.md", "eu-ai-act.md", "iso-iec-42001.md"
    mutate(SSDF, "| PW.9.2 |", "| PW.3.1 |", "thiếu task SSDF: PW.9.2")  # task "Moved to" không được tính
    mutate(SSDF, "| PO.5.1 |", "| PO.5.9 |", "mã không thuộc văn bản đã khai báo")
    mutate(OWASP, "| ASI07 |", "| ASI11 |", "thiếu mục OWASP Agentic 2026: ASI07")
    mutate(OWASP, "| LLM10 |", "| LLM11 |", "thiếu mục OWASP LLM 2025: LLM10")
    mutate(EU, "| Art. 28–39 |", "| Art. 28–38 |", "thiếu Article EU AI Act: 39")
    mutate(EU, "| Art. 28–39 |", "| Art. 39–28 |", "mã không thuộc văn bản đã khai báo")
    mutate(EU, "| Art. 75a–75d |", "| Art. 75a–75c |", "thiếu Article EU AI Act: 75d")
    mutate(EU, "| Art. 4a |", "| Article 4a |", "mã không thuộc văn bản đã khai báo")
    mutate(ISO, "| A.6.2.8 |", "| A.6.2.9 |", "thiếu control Annex A ISO/IEC 42001: A.6.2.8")
    mutate(ISO, "| 9.2 |", "| 9.4 |", "thiếu điều khoản ISO/IEC 42001: 9.2")
    mutate(ISO, "<!-- completeness: iso-42001-annex-a -->", "<!-- completeness: iso-9999 -->", "completeness 'iso-9999' không được hỗ trợ")

    print(f"compliance: {'OK' if not failures else str(len(failures)) + ' lỗi'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
