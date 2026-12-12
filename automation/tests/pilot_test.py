"""Self-test cho automation/pilot-readiness.py và automation/pilot-compare.py.

Chạy: python automation/tests/pilot_test.py   (run-tests.sh gọi script này)
"""
import contextlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
failures = []


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "automation", fname))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


readiness = load("pilot_readiness", "pilot-readiness.py")
compare = load("pilot_compare", "pilot-compare.py")


def run(mod, argv):
    buf = io.StringIO()
    cwd = os.getcwd()
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            rc = mod.main(argv)
    finally:
        os.chdir(cwd)
    return rc, buf.getvalue()


def expect(name, cond, detail=""):
    if not cond:
        failures.append(name)
        print(f"  ✗ {name}\n{detail}")


def write(root, rel, text):
    p = os.path.join(root, *rel.split("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


PROFILE = """project:
  owners:                       # chú thích như template thật
    sponsor: "S"
    compliance: "C"
    tech_lead: "T"
    security: "SEC"
    ai_steward: "AS"
risk:
  contains_ai_component: true
ai_tools:
  - name: "Claude Code"
    approved_ref: "AIT-001"
"""


def test_readiness():
    with tempfile.TemporaryDirectory() as d:
        write(d, "project-profile.yaml", PROFILE.replace('compliance: "C"', 'compliance: ""'))
        rc, out = run(readiness, ["--root", d, "--skip-validate"])
        expect("readiness: dự án trống phải CHƯA SẴN SÀNG", rc == 1 and "thiếu: compliance" in out
               and "✗ Risk assessment" in out and "⚠ AI System Inventory" in out, out)
        write(d, "project-profile.yaml", PROFILE)
        for rel in ("docs/risk-assessment.md", "docs/risk-register.md", "docs/evidence-index.md", "docs/pilot/PLT-2026-001.md"):
            write(d, rel, "# x\n")
        write(d, "docs/training-log.md", "| Người | Khoá | Version | Ngày | Kết quả |\n|---|---|---|---|---|\n| A | AI | v0.11.0 | 2026-11-01 | Đạt |\n")
        write(d, "docs/metrics/inputs.json", json.dumps({"lead_time_hours_median": {"current": 10, "previous": 9}}))
        rc, out = run(readiness, ["--root", d, "--skip-validate"])
        expect("readiness: đủ mục bắt buộc phải SẴN SÀNG", rc == 0 and "SẴN SÀNG" in out, out)
        write(d, "project-profile.yaml", PROFILE.replace('approved_ref: "AIT-001"', 'approved_ref: ""'))
        rc, out = run(readiness, ["--root", d, "--skip-validate"])
        expect("readiness: thiếu approved_ref phải bị bắt", rc == 1 and "✗ Mỗi công cụ AI có approved_ref" in out, out)


def inputs(lead, deploy, cfr, disclosure=0.97, inc=0, ontime=1.0):
    return json.dumps({
        "deployment_frequency": {"current": deploy}, "lead_time_hours_median": {"current": lead},
        "change_failure_rate": {"current": cfr}, "disclosure_first_pass_rate": {"current": disclosure},
        "ai_incidents_sev12": {"current": inc}, "ai_incident_ontime_rate": {"current": ontime},
    })


def test_compare():
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["git", "init", "-q", d], check=True)
        write(d, "docs/metrics/inputs-baseline.json", inputs(10, 10, 0.12))
        write(d, "docs/metrics/inputs.json", inputs(12, 8, 0.10))
        argv = ["--root", d, "--baseline", "2026-08-01:2026-09-30", "--pilot", "2026-10-01:2026-12-10"]
        rc, out = run(compare, argv)
        md = os.path.join(d, "docs", "pilot", "pilot-metrics-2026-10-01_2026-12-10.md")
        expect("compare: sinh báo cáo", rc == 0 and os.path.isfile(md), out)
        data = json.load(open(md[:-3] + ".json", encoding="utf-8")) if os.path.isfile(md[:-3] + ".json") else {"criteria": []}
        got = {c["id"]: c["suggested"] for c in data["criteria"]}
        expect("compare: S3 đạt khi lead time +20%, deploy −20%", got.get("S3") == "Đạt", str(got))
        expect("compare: S5 đạt khi 0 sự cố, báo đúng hạn 100%", got.get("S5") == "Đạt", str(got))
        expect("compare: S2 thiếu dữ liệu khi chưa có training log/AUR", got.get("S2") == "Thiếu dữ liệu", str(got))
        write(d, "docs/metrics/inputs.json", inputs(20, 8, 0.20, inc=1))
        rc, out = run(compare, argv)
        data = json.load(open(md[:-3] + ".json", encoding="utf-8"))
        got = {c["id"]: c["suggested"] for c in data["criteria"]}
        expect("compare: S3 không đạt khi lead time +100%", got.get("S3") == "Không đạt", str(got))
        expect("compare: S4 không đạt khi CFR 20%", got.get("S4") == "Không đạt", str(got))
        expect("compare: S5 không đạt khi có sự cố Sev1–2", got.get("S5") == "Không đạt", str(got))
        rc, _ = run(compare, ["--root", d, "--baseline", "2026-10-01:2026-12-10", "--pilot", "2026-11-01:2026-12-10"])
        expect("compare: baseline chồng kỳ pilot phải lỗi cấu hình", rc == 2)


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    print("== pilot-readiness.py / pilot-compare.py ==")
    test_readiness()
    test_compare()
    print(f"pilot: {'OK' if not failures else str(len(failures)) + ' lỗi'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
