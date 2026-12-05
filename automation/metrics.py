"""Thu thập metrics AI-SDLC (governance/metrics.md) và sinh dashboard tĩnh.

Chạy tại thư mục gốc dự án (chỉ cần Python 3 thư viện chuẩn):
  python .ai-sdlc/automation/metrics.py                          # 90 ngày gần nhất
  python .ai-sdlc/automation/metrics.py --since 2026-10-01 --until 2026-12-31
  python .ai-sdlc/automation/metrics.py --example-inputs > docs/metrics/inputs.json

Nguồn tự động: git log, docs/evals/**/*.json, docs/waivers/WVR-*.md, docs/ai-usage/AUR-*.md,
docs/training-log.md, .ai-audit/*.jsonl (chỉ có trên máy chạy agent).
Nguồn nhập tay: docs/metrics/inputs.json (DORA, sự cố, disclosure, chi phí).
Đầu ra (--out, mặc định docs/metrics): metrics-<since>_<until>.json, dashboard.md, dashboard.html.

Quy tắc (metrics.md §2): chỉ số tổng hợp, KHÔNG xuất dữ liệu theo cá nhân; ngưỡng tuỳ chỉnh
trong project-profile.yaml → metrics.overrides chỉ được chặt hơn mặc định.
Exit: 0 không có cảnh báo · 1 có chỉ số vượt ngưỡng · 2 lỗi cấu hình.
"""
import argparse
import datetime as dt
import glob
import html
import json
import os
import re
import subprocess
import sys

VERSION = "0.1.0"

# id: (mô tả ngưỡng, kiểu, giá trị mặc định). kiểu "min": giá trị < ngưỡng → cảnh báo; "max": > ngưỡng → cảnh báo.
DEFAULT_THRESHOLDS = {
    "deploy_freq_drop_max": ("Deployment frequency giảm tối đa so với kỳ trước", "max", 0.30),
    "lead_time_rise_max": ("Lead time tăng tối đa", "max", 0.30),
    "change_failure_rate_max": ("Change failure rate tối đa", "max", 0.15),
    "mttr_rise_max": ("MTTR tăng tối đa", "max", 0.30),
    "disclosure_first_pass_min": ("% PR pass disclosure lần đầu tối thiểu", "min", 0.95),
    "aur_t3_completeness_min": ("% AUR T3/T4 đầy đủ tối thiểu", "min", 1.0),
    "waivers_expired_open_max": ("Waiver hết hạn còn mở tối đa", "max", 0),
    "training_valid_min": ("% nhân sự có training Đạt còn hiệu lực tối thiểu", "min", 1.0),
    "ai_incident_ontime_min": ("% sự cố AI báo trong 24h tối thiểu", "min", 1.0),
    "ai_incidents_sev12_max": ("Số sự cố AI Sev1–2 tối đa", "max", 0),
    "guard_spike_ratio_max": ("Số lần guard chặn so với kỳ trước (lần) tối đa", "max", 2.0),
    "ai_revert_ratio_max": ("Tỷ lệ revert commit AI / không AI tối đa", "max", 1.5),
    "ai_cost_budget_ratio_max": ("Chi phí AI / ngân sách tối đa", "max", 1.0),
}

AI_COMMIT_RE = re.compile(
    r"(?im)^(co-authored-by:.*\b(claude|copilot|cursor|gemini|chatgpt|openai|codex|anthropic|codeium|tabnine)\b"
    r"|ai-assisted:\s*(yes|true)\b"
    r"|.*- \[x\] có dùng ai)")
REVERT_RE = re.compile(r"This reverts commit ([0-9a-f]{7,40})")
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")

EXAMPLE_INPUTS = {
    "_note": "Nhập tay số liệu kỳ hiện tại (current) và kỳ trước (previous). Bỏ trống/null nếu chưa có.",
    "deployment_frequency": {"current": None, "previous": None, "source": "CI/CD"},
    "lead_time_hours_median": {"current": None, "previous": None, "source": "CI/CD, VCS"},
    "change_failure_rate": {"current": None, "source": "Incident, CI/CD (0..1)"},
    "mttr_hours_median": {"current": None, "previous": None, "source": "Incident"},
    "disclosure_first_pass_rate": {"current": None, "source": "CI job ai-disclosure (0..1)"},
    "ai_incidents_sev12": {"current": None, "source": "Incident tracker"},
    "ai_incident_ontime_rate": {"current": None, "source": "Incident tracker (0..1)"},
    "ai_cost": {"current": None, "budget": None, "currency": "USD", "source": "Hoá đơn nhà cung cấp"},
}


def utf8_stdio():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def parse_date(s):
    return dt.date.fromisoformat(s)


# ------------------------------------------------------------------ ngưỡng
def load_overrides(profile_path):
    """Đọc metrics.overrides dạng inline {key: value, ...} trong project-profile.yaml."""
    if not os.path.isfile(profile_path):
        return {}, []
    text = open(profile_path, encoding="utf-8").read()
    m = re.search(r"(?m)^\s*overrides:\s*\{([^}]*)\}", text)
    if not m or not m.group(1).strip():
        return {}, []
    out, warnings = {}, []
    for part in m.group(1).split(","):
        if ":" not in part:
            continue
        k, v = (x.strip().strip("\"'") for x in part.split(":", 1))
        try:
            out[k] = float(v)
        except ValueError:
            warnings.append(f"metrics.overrides.{k}: giá trị '{v}' không phải số — bỏ qua")
    return out, warnings


def effective_thresholds(overrides):
    th, warnings = {}, []
    for k, (_, kind, default) in DEFAULT_THRESHOLDS.items():
        th[k] = default
        if k in overrides:
            v = overrides[k]
            stricter = v >= default if kind == "min" else v <= default
            if stricter:
                th[k] = v
            else:
                warnings.append(f"metrics.overrides.{k}={v} nới hơn mặc định {default} — bỏ qua (chỉ được chặt hơn)")
    for k in overrides:
        if k not in DEFAULT_THRESHOLDS:
            warnings.append(f"metrics.overrides.{k}: không có ngưỡng này — bỏ qua")
    return th, warnings


# ------------------------------------------------------------------ chỉ số
def metric(mid, group, name, value=None, unit="", status="no-data", threshold=None, source="", note="",
           threshold_label=""):
    return {"id": mid, "group": group, "name": name, "value": value, "unit": unit,
            "status": status, "threshold": threshold, "threshold_label": threshold_label,
            "source": source, "note": note}


def judge(value, kind, limit):
    if value is None:
        return "no-data"
    bad = value < limit if kind == "min" else value > limit
    return "alert" if bad else "ok"


def git_metrics(since, until, th):
    src = "git log (--no-merges)"
    try:
        out = subprocess.run(
            ["git", "log", "--no-merges", f"--since={since.isoformat()}T00:00:00",
             f"--until={until.isoformat()}T23:59:59", "--format=%H%x1f%B%x1e"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return [metric("ai_commit_ratio", "Mức áp dụng AI", "% commit có dùng AI", source=src,
                       note="không đọc được git log")]
    commits = []
    for rec in out.split("\x1e"):
        rec = rec.strip()
        if not rec:
            continue
        sha, _, body = rec.partition("\x1f")
        commits.append((sha.strip(), body))
    total = len(commits)
    ai = {sha for sha, body in commits if AI_COMMIT_RE.search(body)}
    reverted = set()
    for _, body in commits:
        for m in REVERT_RE.finditer(body):
            reverted.add(m.group(1))

    def is_reverted(sha):
        return any(sha.startswith(r) for r in reverted)

    res = [metric("ai_commit_ratio", "Mức áp dụng AI", "% commit có dùng AI",
                  value=(len(ai) / total) if total else None, unit="%",
                  status="info" if total else "no-data", source=src,
                  note=f"{len(ai)}/{total} commit; nhận diện qua trailer Co-Authored-By/AI-Assisted hoặc ô disclosure")]
    # Mẫu số chỉ gồm commit thường: bản thân commit "Revert ..." không tính vào nhóm nào.
    originals = [sha for sha, body in commits if not REVERT_RE.search(body)]
    ai_orig = [s for s in originals if s in ai]
    non_ai = [s for s in originals if s not in ai]
    ai_rev = sum(1 for s in ai_orig if is_reverted(s))
    non_rev = sum(1 for s in non_ai if is_reverted(s))
    ai_rate = ai_rev / len(ai_orig) if ai_orig else None
    non_rate = non_rev / len(non_ai) if non_ai else None
    ratio, status = None, "no-data"
    if ai_rate is not None and non_rate is not None:
        if non_rate > 0:
            ratio = ai_rate / non_rate
            status = judge(ratio, "max", th["ai_revert_ratio_max"])
        else:
            ratio = None
            status = "alert" if ai_rev >= 2 else "ok"
    res.append(metric("ai_revert_ratio", "Chất lượng code AI", "Tỷ lệ revert: commit AI so với không AI",
                      value=ratio, unit="x", status=status, threshold=th["ai_revert_ratio_max"], source=src,
                      note=f"AI {ai_rev}/{len(ai_orig)} bị revert · không AI {non_rev}/{len(non_ai)} — chỉ là tín hiệu, "
                           "đối chiếu với defect escape/rework"))
    return res


def eval_metrics(evals_dir, since, until):
    latest = {}
    for path in glob.glob(os.path.join(evals_dir, "**", "*.json"), recursive=True):
        try:
            r = json.load(open(path, encoding="utf-8"))
            ts = dt.datetime.strptime(r["timestamp"], "%Y%m%dT%H%M%SZ").date()
            key = (r["eval"], r.get("subject", ""))
            score, threshold, passed = float(r["score"]), float(r["threshold"]), bool(r["passed"])
        except (OSError, ValueError, KeyError, TypeError):
            continue
        if not (since <= ts <= until):
            continue
        if key not in latest or r["timestamp"] > latest[key][0]:
            latest[key] = (r["timestamp"], score, threshold, passed, r.get("metric", ""))
    names = {"test-effectiveness": ("Chất lượng test", "Mutation score"),
             "prompt-injection": ("An toàn sản phẩm AI", "Injection resistance")}
    res = []
    for (ev, subject), (ts, score, threshold, passed, mname) in sorted(latest.items()):
        group, label = names.get(ev, ("Evals", ev))
        res.append(metric(f"eval:{ev}:{subject}", group, f"{label} — {subject}", value=score, unit="%",
                          status="ok" if passed else "alert", threshold=threshold, source=f"{evals_dir}/ ({ev})",
                          note=f"lần chạy mới nhất trong kỳ: {ts}; metric {mname}"))
    if not res:
        res.append(metric("eval:none", "Evals", "Kết quả eval trong kỳ", source=f"{evals_dir}/",
                          note="không có file kết quả eval trong kỳ"))
    return res


def waiver_metrics(waiver_dir, today, th):
    files = sorted(glob.glob(os.path.join(waiver_dir, "WVR-*.md")))
    expired_open, open_n = 0, 0
    for f in files:
        text = open(f, encoding="utf-8").read()
        m = re.search(r"Hết hạn[^:]*:\*\*\s*(\d{4}-\d{2}-\d{2})", text)
        close_part = text.split("## 5.", 1)[1] if "## 5." in text else ""
        closed = bool(DATE_RE.search(close_part))
        if closed:
            continue
        open_n += 1
        if m and parse_date(m.group(1)) < today:
            expired_open += 1
        elif not m:
            expired_open += 1  # thiếu ngày hết hạn = vi phạm template (bắt buộc)
    v = expired_open if files else (0 if os.path.isdir(waiver_dir) else None)
    return [metric("waivers_expired_open", "Tuân thủ", "Waiver hết hạn (hoặc thiếu hạn) còn mở", value=v,
                   status=judge(v, "max", th["waivers_expired_open_max"]),
                   threshold=th["waivers_expired_open_max"], source=f"{waiver_dir}/WVR-*.md",
                   note=f"{len(files)} waiver, {open_n} đang mở")]


AUR_FIELDS = ["Dự án / Repo", "Giai đoạn SDLC", "Người chịu trách nhiệm (human)", "Ngày",
              "Công cụ & model (kèm version)", "Autonomy Level (A0–A4)", "Risk Tier tác vụ (T1–T4)",
              "Mức dữ liệu cao nhất trong ngữ cảnh (D0–D4)"]


def aur_metrics(aur_dir, since, until, th):
    total_t34, complete_t34, in_period = 0, 0, 0
    for f in sorted(glob.glob(os.path.join(aur_dir, "AUR-*.md"))):
        text = open(f, encoding="utf-8").read()
        fields = {}
        for line in text.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 2:
                fields[cells[0]] = cells[1]
        dm = DATE_RE.search(fields.get("Ngày", ""))
        if dm and not (since <= parse_date(dm.group(1)) <= until):
            continue
        in_period += 1
        if not re.search(r"\bT[34]\b", fields.get("Risk Tier tác vụ (T1–T4)", "")):
            continue
        total_t34 += 1
        # Trường để trống, hoặc "Giai đoạn SDLC" còn nguyên danh sách mẫu "00 / 01 / …", coi như chưa điền.
        filled = all(fields.get(k, "") for k in AUR_FIELDS) and "00 / 01" not in fields.get("Giai đoạn SDLC", "")
        commits_ok = len(re.findall(r"- \[[xX]\]", text.split("## Cam kết", 1)[-1])) >= 3
        verified = bool(re.search(r"Người review:[^\S\n]*\S", text))  # không vượt sang dòng sau
        if filled and commits_ok and verified:
            complete_t34 += 1
    v = (complete_t34 / total_t34) if total_t34 else None
    return [metric("aur_t3_completeness", "Tuân thủ", "AUR T3/T4 đầy đủ (trường, người review, cam kết)",
                   value=v, unit="%", status=judge(v, "min", th["aur_t3_completeness_min"]),
                   threshold=th["aur_t3_completeness_min"], source=f"{aur_dir}/AUR-*.md",
                   note=f"{in_period} AUR trong kỳ, {total_t34} ở T3/T4, {complete_t34} đầy đủ")]


def training_metrics(path, today, th):
    if not os.path.isfile(path):
        return [metric("training_valid", "Tuân thủ", "Nhân sự có training Đạt còn hiệu lực", source=path,
                       note="chưa có file training log")]
    people = {}
    for line in open(path, encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 8 or not cells[0] or cells[0] in ("Họ tên",) or set(cells[0]) <= set("-: "):
            continue
        name, result, expiry = cells[0], cells[5].lower(), DATE_RE.search(cells[6])
        valid = result.startswith("đạt") and (expiry is None or parse_date(expiry.group(1)) >= today)
        people[name] = people.get(name, False) or valid
    v = (sum(people.values()) / len(people)) if people else None
    return [metric("training_valid", "Tuân thủ", "Nhân sự có training Đạt còn hiệu lực", value=v, unit="%",
                   status=judge(v, "min", th["training_valid_min"]), threshold=th["training_valid_min"],
                   source=path, note=f"{len(people)} người trong log (chỉ xuất tỷ lệ, không xuất tên)")]


def audit_metrics(audit_dir, since, until, th):
    files = glob.glob(os.path.join(audit_dir, "*.jsonl"))
    if not files:
        return [metric("guard_blocks", "An toàn", "Số lần guard chặn agent", source=f"{audit_dir}/",
                       note="không có audit log (log chỉ nằm trên máy chạy agent, không commit)")]
    length = (until - since).days + 1
    prev_since = since - dt.timedelta(days=length)
    cur = prev = sessions = 0
    sess = set()
    for f in files:
        try:
            day = parse_date(os.path.basename(f)[:10])
        except ValueError:
            continue
        in_cur, in_prev = since <= day <= until, prev_since <= day < since
        if not (in_cur or in_prev):
            continue
        for line in open(f, encoding="utf-8", errors="replace"):
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            if in_cur and ev.get("session"):
                sess.add(ev["session"])
            if ev.get("event") == "blocked":
                if in_cur:
                    cur += 1
                else:
                    prev += 1
    sessions = len(sess)
    if prev:
        ratio = cur / prev
        status = judge(ratio, "max", th["guard_spike_ratio_max"])
    else:
        ratio, status = None, ("alert" if cur >= 5 else "ok")
    return [metric("guard_blocks", "An toàn", "Số lần guard chặn agent", value=cur,
                   status=status, threshold=th["guard_spike_ratio_max"], source=f"{audit_dir}/*.jsonl",
                   threshold_label=f"≤ {th['guard_spike_ratio_max']:g}× kỳ trước",
                   note=f"kỳ trước: {prev}; {sessions} phiên agent trong kỳ; tăng đột biến → điều tra")]


def manual_metrics(inputs_path, th):
    src = inputs_path
    data = {}
    if os.path.isfile(inputs_path):
        try:
            data = json.load(open(inputs_path, encoding="utf-8"))
        except ValueError as e:
            raise SystemExit(f"Lỗi cấu hình: {inputs_path} không phải JSON hợp lệ ({e})")

    def get(key, field="current"):
        v = (data.get(key) or {}).get(field)
        return float(v) if isinstance(v, (int, float)) else None

    def change(key):
        c, p = get(key), get(key, "previous")
        return (c - p) / p if c is not None and p else None

    res = []
    df = change("deployment_frequency")
    res.append(metric("deployment_frequency", "Tốc độ (DORA)", "Deployment frequency", value=get("deployment_frequency"),
                      status=judge(-df if df is not None else None, "max", th["deploy_freq_drop_max"]),
                      threshold=th["deploy_freq_drop_max"], source=src,
                      threshold_label=f"giảm ≤ {th['deploy_freq_drop_max']:.0%} so với kỳ trước",
                      note="cảnh báo khi giảm quá ngưỡng so với kỳ trước" + (f"; thay đổi {df:+.0%}" if df is not None else "")))
    lt = change("lead_time_hours_median")
    res.append(metric("lead_time", "Tốc độ (DORA)", "Lead time for changes (giờ, median)",
                      value=get("lead_time_hours_median"), status=judge(lt, "max", th["lead_time_rise_max"]),
                      threshold=th["lead_time_rise_max"], source=src,
                      threshold_label=f"tăng ≤ {th['lead_time_rise_max']:.0%} so với kỳ trước",
                      note=f"thay đổi {lt:+.0%}" if lt is not None else ""))
    cfr = get("change_failure_rate")
    res.append(metric("change_failure_rate", "Ổn định (DORA)", "Change failure rate", value=cfr, unit="%",
                      status=judge(cfr, "max", th["change_failure_rate_max"]),
                      threshold=th["change_failure_rate_max"], source=src))
    mt = change("mttr_hours_median")
    res.append(metric("mttr", "Ổn định (DORA)", "MTTR (giờ, median)", value=get("mttr_hours_median"),
                      status=judge(mt, "max", th["mttr_rise_max"]), threshold=th["mttr_rise_max"], source=src,
                      threshold_label=f"tăng ≤ {th['mttr_rise_max']:.0%} so với kỳ trước",
                      note=f"thay đổi {mt:+.0%}" if mt is not None else ""))
    d = get("disclosure_first_pass_rate")
    res.append(metric("disclosure_first_pass", "Tuân thủ", "PR pass disclosure lần đầu", value=d, unit="%",
                      status=judge(d, "min", th["disclosure_first_pass_min"]),
                      threshold=th["disclosure_first_pass_min"], source=src))
    inc = get("ai_incidents_sev12")
    res.append(metric("ai_incidents_sev12", "An toàn", "Sự cố liên quan AI mức Sev1–2", value=inc,
                      status=judge(inc, "max", th["ai_incidents_sev12_max"]),
                      threshold=th["ai_incidents_sev12_max"], source=src))
    ot = get("ai_incident_ontime_rate")
    res.append(metric("ai_incident_ontime", "An toàn", "Sự cố AI báo trong 24h", value=ot, unit="%",
                      status=judge(ot, "min", th["ai_incident_ontime_min"]),
                      threshold=th["ai_incident_ontime_min"], source=src))
    cost, budget = get("ai_cost"), get("ai_cost", "budget")
    ratio = cost / budget if cost is not None and budget else None
    cur = (data.get("ai_cost") or {}).get("currency", "")
    res.append(metric("ai_cost", "Chi phí", "Chi phí AI so với ngân sách", value=ratio, unit="%",
                      status=judge(ratio, "max", th["ai_cost_budget_ratio_max"]),
                      threshold=th["ai_cost_budget_ratio_max"], source=src,
                      note=f"{cost:g} / {budget:g} {cur}" if ratio is not None else ""))
    return res


# ------------------------------------------------------------------ hiển thị
STATUS_LABEL = {"ok": "✔ Đạt", "alert": "⚠ Vượt ngưỡng", "no-data": "— Chưa có dữ liệu", "info": "ℹ Theo dõi"}


def fmt_value(m):
    v = m["value"]
    if v is None:
        return "—"
    if m["unit"] == "%":
        return f"{v:.0%}" if abs(v - round(v, 2)) < 1e-9 else f"{v:.1%}"
    if m["unit"] == "x":
        return f"{v:.2f}×"
    return f"{v:g}"


def fmt_threshold(m):
    t = m["threshold"]
    if m.get("threshold_label"):
        return m["threshold_label"]
    if t is None:
        return ""
    if m["unit"] == "%" and t <= 1:
        return f"{t:.0%}"
    return f"{t:g}"


def render_md(report):
    s = report["summary"]
    out = [f"# Dashboard metrics AI-SDLC — {report['period']['since']} → {report['period']['until']}", "",
           f"Sinh bởi `automation/metrics.py` v{report['generator_version']} lúc {report['generated_at']} (UTC). "
           "Số liệu tổng hợp, không dùng để đánh giá cá nhân (governance/metrics.md §2).", "",
           f"**{s['alert']} vượt ngưỡng · {s['ok']} đạt · {s['no-data']} chưa có dữ liệu · {s['info']} theo dõi**", ""]
    if report["warnings"]:
        out += ["> Cảnh báo cấu hình:"] + [f"> - {w}" for w in report["warnings"]] + [""]
    out += ["| Nhóm | Chỉ số | Giá trị | Ngưỡng | Trạng thái | Nguồn | Ghi chú |", "|---|---|---|---|---|---|---|"]
    for m in report["metrics"]:
        cells = [m["group"], m["name"], fmt_value(m), fmt_threshold(m), STATUS_LABEL[m["status"]],
                 f"`{m['source']}`", m["note"]]
        out.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
    out += ["", "Chỉ số vượt ngưỡng cần được AI Steward phân tích và ghi hành động ở review G6."]
    return "\n".join(out) + "\n"


def render_html(report):
    s = report["summary"]
    e = html.escape
    rows = []
    for m in report["metrics"]:
        rows.append(
            f"<tr class='{m['status']}'><td>{e(m['group'])}</td><td>{e(m['name'])}</td>"
            f"<td class='num'>{e(fmt_value(m))}</td><td class='num'>{e(fmt_threshold(m))}</td>"
            f"<td><span class='badge {m['status']}'>{e(STATUS_LABEL[m['status']])}</span></td>"
            f"<td><code>{e(m['source'])}</code></td><td>{e(m['note'])}</td></tr>")
    warn = ""
    if report["warnings"]:
        warn = "<div class='warn'><b>Cảnh báo cấu hình</b><ul>" + "".join(
            f"<li>{e(w)}</li>" for w in report["warnings"]) + "</ul></div>"
    title = f"Dashboard metrics AI-SDLC — {report['period']['since']} → {report['period']['until']}"
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<style>
:root {{ --bg:#fff; --fg:#1d2433; --muted:#5b6475; --line:#e3e6ec; --ok:#1f7a4d; --alert:#b42318; --nodata:#6b7280; --info:#1d4ed8; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#14171c; --fg:#e6e9ef; --muted:#9aa3b2; --line:#2a2f38; --ok:#4ade80; --alert:#f87171; --nodata:#9ca3af; --info:#93c5fd; }} }}
body {{ font: 14px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; background:var(--bg); color:var(--fg); margin:0; padding:24px; }}
h1 {{ font-size:20px; margin:0 0 4px; }} .sub {{ color:var(--muted); margin:0 0 16px; }}
.tiles {{ display:flex; gap:12px; flex-wrap:wrap; margin-bottom:16px; }}
.tile {{ border:1px solid var(--line); border-radius:8px; padding:10px 16px; min-width:120px; }}
.tile b {{ display:block; font-size:24px; }} .tile.alert b {{ color:var(--alert); }} .tile.ok b {{ color:var(--ok); }}
table {{ border-collapse:collapse; width:100%; }} th,td {{ border-bottom:1px solid var(--line); padding:6px 8px; text-align:left; vertical-align:top; }}
th {{ color:var(--muted); font-weight:600; }} td.num {{ text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap; }}
.badge {{ white-space:nowrap; font-weight:600; }} .badge.ok {{ color:var(--ok); }} .badge.alert {{ color:var(--alert); }}
.badge.no-data {{ color:var(--nodata); }} .badge.info {{ color:var(--info); }}
.warn {{ border:1px solid var(--alert); border-radius:8px; padding:8px 12px; margin-bottom:16px; }}
code {{ font-size:12px; color:var(--muted); }}
</style></head><body>
<h1>{e(title)}</h1>
<p class="sub">Sinh bởi automation/metrics.py v{e(report['generator_version'])} lúc {e(report['generated_at'])} UTC · số liệu tổng hợp, không dùng để đánh giá cá nhân.</p>
<div class="tiles">
<div class="tile alert"><b>{s['alert']}</b>vượt ngưỡng</div><div class="tile ok"><b>{s['ok']}</b>đạt</div>
<div class="tile"><b>{s['no-data']}</b>chưa có dữ liệu</div><div class="tile"><b>{s['info']}</b>theo dõi</div>
</div>
{warn}
<table><thead><tr><th>Nhóm</th><th>Chỉ số</th><th>Giá trị</th><th>Ngưỡng</th><th>Trạng thái</th><th>Nguồn</th><th>Ghi chú</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table>
</body></html>
"""


# ------------------------------------------------------------------ main
def main(argv=None):
    utf8_stdio()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--since", help="Ngày bắt đầu kỳ (YYYY-MM-DD); mặc định until - 89 ngày")
    ap.add_argument("--until", help="Ngày kết thúc kỳ (YYYY-MM-DD); mặc định hôm nay (UTC)")
    ap.add_argument("--root", default=".", help="Thư mục gốc dự án")
    ap.add_argument("--out", default="docs/metrics", help="Thư mục đầu ra (tương đối với --root)")
    ap.add_argument("--inputs", default="docs/metrics/inputs.json", help="File số liệu nhập tay")
    ap.add_argument("--example-inputs", action="store_true", help="In mẫu inputs.json rồi thoát")
    args = ap.parse_args(argv)

    if args.example_inputs:
        print(json.dumps(EXAMPLE_INPUTS, ensure_ascii=False, indent=2))
        return 0
    try:
        today = dt.datetime.now(dt.timezone.utc).date()
        until = parse_date(args.until) if args.until else today
        since = parse_date(args.since) if args.since else until - dt.timedelta(days=89)
    except ValueError as e:
        print(f"Lỗi cấu hình: ngày không hợp lệ ({e})", file=sys.stderr)
        return 2
    if since > until:
        print("Lỗi cấu hình: --since sau --until", file=sys.stderr)
        return 2

    os.chdir(args.root)
    overrides, warnings = load_overrides("project-profile.yaml")
    th, w2 = effective_thresholds(overrides)
    warnings += w2
    try:
        metrics = (manual_metrics(args.inputs, th) + git_metrics(since, until, th)
                   + eval_metrics("docs/evals", since, until) + waiver_metrics("docs/waivers", today, th)
                   + aur_metrics("docs/ai-usage", since, until, th) + training_metrics("docs/training-log.md", today, th)
                   + audit_metrics(".ai-audit", since, until, th))
    except SystemExit as e:
        print(e, file=sys.stderr)
        return 2

    summary = {k: sum(1 for m in metrics if m["status"] == k) for k in ("alert", "ok", "no-data", "info")}
    report = {
        "generator": "ai-sdlc/automation/metrics.py", "generator_version": VERSION,
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "period": {"since": since.isoformat(), "until": until.isoformat()},
        "thresholds": th, "warnings": warnings, "summary": summary, "metrics": metrics,
    }
    os.makedirs(args.out, exist_ok=True)
    jpath = os.path.join(args.out, f"metrics-{since.isoformat()}_{until.isoformat()}.json")
    with open(jpath, "w", encoding="utf-8", newline="\n") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open(os.path.join(args.out, "dashboard.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(render_md(report))
    with open(os.path.join(args.out, "dashboard.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(render_html(report))
    print(f"Kỳ {since} → {until}: {summary['alert']} vượt ngưỡng, {summary['ok']} đạt, "
          f"{summary['no-data']} chưa có dữ liệu, {summary['info']} theo dõi")
    print(f"Đầu ra: {jpath}, {args.out}/dashboard.md, {args.out}/dashboard.html")
    for w in warnings:
        print(f"Cảnh báo: {w}", file=sys.stderr)
    return 1 if summary["alert"] else 0


if __name__ == "__main__":
    sys.exit(main())
