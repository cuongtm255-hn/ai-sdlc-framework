"""So sánh số liệu kỳ pilot với kỳ baseline và điền sẵn tiêu chí S2–S5 của pilot report.

Chạy tại thư mục gốc dự án:
  python .ai-sdlc/automation/pilot-compare.py --baseline 2026-08-01:2026-09-30 --pilot 2026-10-01:2026-12-10

Số liệu lấy bằng automation/metrics.py cho từng kỳ:
  - kỳ pilot: docs/metrics/inputs.json (nhập tay DORA, sự cố, disclosure, chi phí)
  - kỳ baseline: docs/metrics/inputs-baseline.json (nếu có; nếu không, DORA baseline = trường "previous" của inputs.json)
Đầu ra (--out, mặc định docs/pilot): pilot-metrics-<pilot since>_<until>.md và .json — dán bảng vào pilot report §3.
Tiêu chí: adoption/pilot/README.md §3. Script chỉ **đề xuất** Đạt/Không đạt; kết luận là của con người.
Exit: 0 đã sinh báo cáo · 2 lỗi cấu hình.
"""
import argparse
import contextlib
import datetime as dt
import importlib.util
import io
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def load_metrics_module():
    spec = importlib.util.spec_from_file_location("ai_sdlc_metrics", os.path.join(HERE, "metrics.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def period(s):
    a, _, b = s.partition(":")
    since, until = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    if since > until:
        raise ValueError(f"{s}: ngày bắt đầu sau ngày kết thúc")
    return since, until


def run_metrics(mod, root, since, until, inputs):
    with tempfile.TemporaryDirectory() as out:
        buf = io.StringIO()
        cwd = os.getcwd()
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
                rc = mod.main(["--root", root, "--since", since.isoformat(), "--until", until.isoformat(),
                               "--out", out, "--inputs", inputs])
        finally:
            os.chdir(cwd)
        if rc == 2:
            raise SystemExit(f"metrics.py lỗi cấu hình cho kỳ {since}→{until}")
        path = os.path.join(out, f"metrics-{since.isoformat()}_{until.isoformat()}.json")
        with open(path, encoding="utf-8") as f:
            return {m["id"]: m for m in json.load(f)["metrics"]}


def val(ms, mid):
    m = ms.get(mid)
    return None if not m else m.get("value")


def manual_previous(root, inputs, key):
    p = os.path.join(root, inputs)
    if not os.path.isfile(p):
        return None
    with open(p, encoding="utf-8") as f:
        v = (json.load(f).get(key) or {}).get("previous")
    return float(v) if isinstance(v, (int, float)) else None


def verdict(checks):
    """checks: list of True/False/None → 'Đạt' | 'Không đạt' | 'Thiếu dữ liệu'."""
    if any(c is False for c in checks):
        return "Không đạt"
    if any(c is None for c in checks):
        return "Thiếu dữ liệu"
    return "Đạt"


def pct(v):
    return "—" if v is None else f"{v:.0%}"


def num(v):
    return "—" if v is None else f"{v:g}"


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--baseline", required=True, help="YYYY-MM-DD:YYYY-MM-DD")
    ap.add_argument("--pilot", required=True, help="YYYY-MM-DD:YYYY-MM-DD")
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default="docs/pilot")
    ap.add_argument("--inputs", default="docs/metrics/inputs.json")
    ap.add_argument("--baseline-inputs", default="docs/metrics/inputs-baseline.json")
    a = ap.parse_args(argv)
    try:
        bs, bu = period(a.baseline)
        ps, pu = period(a.pilot)
    except ValueError as e:
        print(f"Lỗi cấu hình: {e}", file=sys.stderr)
        return 2
    if bu >= ps:
        print("Lỗi cấu hình: kỳ baseline phải kết thúc trước khi kỳ pilot bắt đầu", file=sys.stderr)
        return 2
    root = os.path.abspath(a.root)
    mod = load_metrics_module()
    try:
        pm = run_metrics(mod, root, ps, pu, a.inputs)
        has_bi = os.path.isfile(os.path.join(root, a.baseline_inputs))
        bm = run_metrics(mod, root, bs, bu, a.baseline_inputs if has_bi else a.inputs)
    except SystemExit as e:
        print(e, file=sys.stderr)
        return 2

    def base_manual(mid, key):
        return val(bm, mid) if has_bi else manual_previous(root, a.inputs, key)

    th = {k: v[2] for k, v in mod.DEFAULT_THRESHOLDS.items()}
    rows = []
    # S2 — tuân thủ quy trình (kỳ pilot)
    d, aur, tr, wv = val(pm, "disclosure_first_pass"), val(pm, "aur_t3_completeness"), val(pm, "training_valid"), val(pm, "waivers_expired_open")
    rows.append(("S2", "Disclosure ≥ 95%; AUR T3/T4 = 100%; đào tạo 100%; waiver quá hạn 0", "—",
                 f"disclosure {pct(d)} · AUR {pct(aur)} · đào tạo {pct(tr)} · waiver quá hạn {num(wv)}",
                 verdict([None if d is None else d >= 0.95, None if aur is None else aur >= 1.0,
                          None if tr is None else tr >= 1.0, None if wv is None else wv <= 0])))
    # S3 — delivery không xấu hơn baseline quá 30%
    lt_p, lt_b = val(pm, "lead_time"), base_manual("lead_time", "lead_time_hours_median")
    df_p, df_b = val(pm, "deployment_frequency"), base_manual("deployment_frequency", "deployment_frequency")
    lt_ok = None if lt_p is None or not lt_b else (lt_p - lt_b) / lt_b <= th["lead_time_rise_max"]
    df_ok = None if df_p is None or not df_b else (df_b - df_p) / df_b <= th["deploy_freq_drop_max"]
    rows.append(("S3", "Lead time tăng ≤ 30%; deployment frequency giảm ≤ 30% so với baseline",
                 f"lead time {num(lt_b)} h · deploy {num(df_b)}", f"lead time {num(lt_p)} h · deploy {num(df_p)}",
                 verdict([lt_ok, df_ok])))
    # S4 — chất lượng
    cfr_p, cfr_b = val(pm, "change_failure_rate"), (val(bm, "change_failure_rate") if has_bi else None)
    rr = val(pm, "ai_revert_ratio")
    rows.append(("S4", "CFR ≤ 15% và không cao hơn baseline; revert commit AI ≤ 1,5× nhóm không AI",
                 f"CFR {pct(cfr_b)}", f"CFR {pct(cfr_p)} · revert AI/không AI {num(rr)}×",
                 verdict([None if cfr_p is None else cfr_p <= th["change_failure_rate_max"],
                          None if cfr_p is None or cfr_b is None else cfr_p <= cfr_b,
                          None if rr is None else rr <= th["ai_revert_ratio_max"]])))
    # S5 — an toàn
    inc, ot = val(pm, "ai_incidents_sev12"), val(pm, "ai_incident_ontime")
    rows.append(("S5", "0 sự cố AI Sev1–2; 100% sự cố AI báo nội bộ trong 24h (thông báo pháp lý: kiểm tra incident report §6)", "—",
                 f"Sev1–2 {num(inc)} · báo đúng hạn {pct(ot)}",
                 verdict([None if inc is None else inc <= 0, None if ot is None else ot >= 1.0])))

    os.makedirs(os.path.join(root, a.out), exist_ok=True)
    stem = f"pilot-metrics-{ps.isoformat()}_{pu.isoformat()}"
    md = [f"# Số liệu pilot — kỳ {ps} → {pu} (baseline {bs} → {bu})", "",
          "Sinh bởi `automation/pilot-compare.py`. Cột \"Đề xuất\" là gợi ý từ số liệu; **người lập báo cáo kết luận** "
          "và ghi nguyên nhân nếu không đạt (pilot report §3).",
          "" if has_bi else "Baseline DORA lấy từ trường `previous` của inputs.json (không có inputs-baseline.json); CFR baseline: thiếu dữ liệu.",
          "", "| # | Tiêu chí | Baseline | Pilot | Đề xuất |", "|---|---|---|---|---|"]
    md += [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |" for r in rows]
    with open(os.path.join(root, a.out, stem + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(root, a.out, stem + ".json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"baseline": [bs.isoformat(), bu.isoformat()], "pilot": [ps.isoformat(), pu.isoformat()],
                   "baseline_inputs": a.baseline_inputs if has_bi else None,
                   "criteria": [dict(zip(("id", "criterion", "baseline", "pilot", "suggested"), r)) for r in rows]},
                  f, ensure_ascii=False, indent=2)
    print(f"Đầu ra: {a.out}/{stem}.md, {a.out}/{stem}.json")
    for r in rows:
        print(f"  {r[0]}: {r[4]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
