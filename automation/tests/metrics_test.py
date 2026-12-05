"""Self-test cho automation/metrics.py trên một dự án giả lập (không mạng, chỉ thư viện chuẩn).

Chạy: python automation/tests/metrics_test.py   (run-tests.sh gọi script này)
"""
import datetime as dt
import io
import json
import os
import subprocess
import sys
import tempfile
import contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import metrics  # noqa: E402

TODAY = dt.datetime.now(dt.timezone.utc).date()
D = lambda days: (TODAY - dt.timedelta(days=days)).isoformat()  # noqa: E731

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"  ✗ {msg}")


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def git(root, *args, date=None):
    env = dict(os.environ, GIT_AUTHOR_NAME="Dev", GIT_AUTHOR_EMAIL="dev@example.com",
               GIT_COMMITTER_NAME="Dev", GIT_COMMITTER_EMAIL="dev@example.com")
    if date:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = f"{date}T12:00:00Z"
    return subprocess.run(["git", *args], cwd=root, env=env, check=True, capture_output=True, text=True).stdout


def build(root):
    git(root, "init", "-q")
    shas = []
    msgs = [
        "feat: a\n\nCo-Authored-By: Claude <noreply@anthropic.com>",
        "feat: b\n\nAI-Assisted: yes",
        "feat: c\n\nCo-Authored-By: GitHub Copilot <copilot@example.com>",
        "fix: d (không AI)",
        "chore: e (không AI)",
    ]
    for i, m in enumerate(msgs):
        write(os.path.join(root, f"f{i}.txt"), str(i))
        git(root, "add", "-A")
        git(root, "commit", "-q", "-m", m, date=D(10 - i))
        shas.append(git(root, "rev-parse", "HEAD").strip())
    # revert 2/3 commit AI và 1/2 commit không AI (commit revert không tính) → 1.33× ≤ 1.5× → đạt
    for s in (shas[0], shas[1], shas[3]):
        git(root, "revert", "--no-edit", s, date=D(3))

    write(os.path.join(root, "project-profile.yaml"),
          "metrics:\n  overrides: { change_failure_rate_max: 0.10, disclosure_first_pass_min: 0.80, nope: 1 }\n")
    write(os.path.join(root, "docs/metrics/inputs.json"), json.dumps({
        "deployment_frequency": {"current": 6, "previous": 10},      # giảm 40% → cảnh báo
        "lead_time_hours_median": {"current": 20, "previous": 18},   # tăng 11% → đạt
        "change_failure_rate": {"current": 0.12},                    # > 0.10 (override chặt hơn) → cảnh báo
        "mttr_hours_median": {"current": 2},                         # thiếu kỳ trước → chưa có dữ liệu
        "disclosure_first_pass_rate": {"current": 0.97},             # override nới bị bỏ qua, 0.97 ≥ 0.95 → đạt
        "ai_incidents_sev12": {"current": 0},
        "ai_incident_ontime_rate": {"current": None},
        "ai_cost": {"current": 1200, "budget": 1000, "currency": "USD"},
    }))

    def ev(name, subject, score, thr, days, sub="x"):
        ts = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).strftime("%Y%m%dT%H%M%SZ")
        write(os.path.join(root, f"docs/evals/{name}/{name}-{ts}-{sub}.json"), json.dumps({
            "eval": name, "timestamp": ts, "subject": subject, "metric": "m",
            "score": score, "threshold": thr, "passed": score >= thr}))
    ev("test-effectiveness", "test_pricing.py", 0.5, 0.8, 9, "old")   # cũ hơn, bị lần mới thay thế
    ev("test-effectiveness", "test_pricing.py", 0.9, 0.8, 2, "new")
    ev("prompt-injection", "bot", 0.8, 1.0, 1)
    ev("prompt-injection", "old-bot", 0.0, 1.0, 400)                    # ngoài kỳ → bỏ qua

    write(os.path.join(root, "docs/waivers/WVR-2026-001.md"),
          f"# Waiver\n\n- **Người đề xuất:** x · **Hết hạn (bắt buộc):** {D(5)}\n\n## 5. Đóng waiver\nNgày đóng · Kết quả\n")
    write(os.path.join(root, "docs/waivers/WVR-2026-002.md"),
          f"# Waiver\n\n- **Hết hạn (bắt buộc):** {D(5)}\n\n## 5. Đóng waiver\nNgày đóng {D(6)} · đã khắc phục\n")
    write(os.path.join(root, "docs/waivers/WVR-2026-003.md"),
          f"# Waiver\n\n- **Hết hạn (bắt buộc):** {D(-30)}\n\n## 5. Đóng waiver\n")

    tpl = open(os.path.join(HERE, "..", "..", "templates", "ai-usage-record.template.md"), encoding="utf-8").read()
    full = (tpl.replace("| Dự án / Repo | |", "| Dự án / Repo | demo |")
               .replace("| Giai đoạn SDLC | 00 / 01 / 02 / 03 / 04 / 05 / 06 / 07 |", "| Giai đoạn SDLC | 03 |")
               .replace("| Người chịu trách nhiệm (human) | |", "| Người chịu trách nhiệm (human) | Tech Lead |")
               .replace("| Ngày | |", f"| Ngày | {D(4)} |")
               .replace("| Công cụ & model (kèm version) | |", "| Công cụ & model (kèm version) | tool 1.0 |")
               .replace("| Autonomy Level (A0–A4) | |", "| Autonomy Level (A0–A4) | A2 |")
               .replace("| Risk Tier tác vụ (T1–T4) | |", "| Risk Tier tác vụ (T1–T4) | T3 |")
               .replace("| Mức dữ liệu cao nhất trong ngữ cảnh (D0–D4) | |", "| Mức dữ liệu cao nhất trong ngữ cảnh (D0–D4) | D2 |")
               .replace("- Người review: ", "- Người review: Security Lead")
               .replace("- [ ] ", "- [x] "))
    write(os.path.join(root, "docs/ai-usage/AUR-2026-001.md"), full)
    write(os.path.join(root, "docs/ai-usage/AUR-2026-002.md"), full.replace("Security Lead", ""))  # thiếu người review
    write(os.path.join(root, "docs/ai-usage/AUR-2026-003.md"),
          full.replace("| T3 |", "| T2 |").replace("Security Lead", ""))                          # T2: không tính

    write(os.path.join(root, "docs/training-log.md"),
          "| Họ tên | Vai trò | Khoá học | Ngày | Hình thức | Kết quả (Đạt/Không) | Hết hạn | Người xác nhận |\n"
          "|---|---|---|---|---|---|---|---|\n"
          f"| Người A | Dev | v0.6 | {D(30)} | lớp | Đạt | {D(-300)} | x |\n"
          f"| Người B | Dev | v0.6 | {D(400)} | lớp | Đạt | {D(35)} | x |\n"
          f"| Người C | QA | v0.6 | {D(30)} | lớp | Không | | x |\n")

    for days, n in ((2, 4), (100, 1)):  # kỳ hiện tại 4 lần chặn, kỳ trước 1 → 4× > 2× → cảnh báo
        lines = [json.dumps({"event": "blocked", "session": f"s{days}-{i}"}) for i in range(n)]
        write(os.path.join(root, f".ai-audit/{D(days)}.jsonl"), "\n".join(lines) + "\n")


def by_id(report, mid):
    return next(m for m in report["metrics"] if m["id"] == mid)


def main():
    metrics.utf8_stdio()
    print("== metrics.py ==")
    cwd = os.getcwd()
    with tempfile.TemporaryDirectory() as root:
        build(root)
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
                rc = metrics.main(["--root", root, "--since", D(89), "--until", TODAY.isoformat()])
        finally:
            os.chdir(cwd)
        out = os.path.join(root, "docs", "metrics")
        files = sorted(os.listdir(out))
        check(rc == 1, f"exit code = {rc} (mong đợi 1 vì có chỉ số vượt ngưỡng)")
        check("dashboard.md" in files and "dashboard.html" in files, f"thiếu dashboard: {files}")
        jf = [f for f in files if f.startswith("metrics-") and f.endswith(".json")]
        check(len(jf) == 1, f"file JSON: {jf}")
        report = json.load(open(os.path.join(out, jf[0]), encoding="utf-8"))

        expect = {
            "deployment_frequency": "alert", "lead_time": "ok", "change_failure_rate": "alert",
            "mttr": "no-data", "disclosure_first_pass": "ok", "ai_incidents_sev12": "ok",
            "ai_incident_ontime": "no-data", "ai_cost": "alert", "ai_commit_ratio": "info",
            "ai_revert_ratio": "ok", "eval:test-effectiveness:test_pricing.py": "ok",
            "eval:prompt-injection:bot": "alert", "waivers_expired_open": "alert",
            "aur_t3_completeness": "alert", "training_valid": "alert", "guard_blocks": "alert",
        }
        for mid, st in expect.items():
            try:
                got = by_id(report, mid)["status"]
            except StopIteration:
                check(False, f"thiếu chỉ số {mid}")
                continue
            check(got == st, f"{mid}: trạng thái {got} (mong đợi {st})")
        check(not any(m["id"] == "eval:prompt-injection:old-bot" for m in report["metrics"]), "eval ngoài kỳ bị tính")
        check(by_id(report, "eval:test-effectiveness:test_pricing.py")["value"] == 0.9, "eval không lấy lần chạy mới nhất")
        check(by_id(report, "waivers_expired_open")["value"] == 1, "đếm waiver hết hạn sai")
        check(abs(by_id(report, "aur_t3_completeness")["value"] - 0.5) < 1e-9, "tỷ lệ AUR T3 đầy đủ sai")
        check(abs(by_id(report, "training_valid")["value"] - 1 / 3) < 1e-9, "tỷ lệ training hợp lệ sai")
        check(by_id(report, "guard_blocks")["value"] == 4, "đếm guard chặn sai")
        cr = by_id(report, "ai_commit_ratio")["note"]
        check(cr.startswith("3/8"), f"đếm commit AI sai: {cr}")
        check(report["thresholds"]["change_failure_rate_max"] == 0.10, "override chặt hơn không được áp dụng")
        check(report["thresholds"]["disclosure_first_pass_min"] == 0.95, "override nới lỏng bị áp dụng")
        check(any("nới hơn" in w for w in report["warnings"]), "thiếu cảnh báo override nới lỏng")
        check(any("nope" in w for w in report["warnings"]), "thiếu cảnh báo override không tồn tại")
        dump = json.dumps(report, ensure_ascii=False) + open(os.path.join(out, "dashboard.html"), encoding="utf-8").read()
        for name in ("Người A", "Người B", "Người C", "dev@example.com", "Security Lead"):
            check(name not in dump, f"dashboard lộ dữ liệu cá nhân: {name}")
        html_text = open(os.path.join(out, "dashboard.html"), encoding="utf-8").read()
        check(html_text.startswith("<!DOCTYPE html>") and "<script" not in html_text, "HTML phải tĩnh, không script")

        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            check(metrics.main(["--since", "2026-12-31", "--until", "2026-01-01"]) == 2, "kỳ ngược phải exit 2")
        os.chdir(cwd)

    print(f"metrics: {'OK' if not failures else str(len(failures)) + ' lỗi'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
