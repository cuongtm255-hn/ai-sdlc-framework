"""Định dạng kết quả chung cho mọi eval (bằng chứng CTL-009 / CTL-011).

Mỗi lần chạy ghi một file JSON:
  <out>/<eval>-<YYYYmmddTHHMMSSZ>.json
với các trường bắt buộc: eval, eval_version, timestamp, subject, model_id,
prompt_version, metric, score, threshold, passed, cases.
"""
import json
import sys
import os
import datetime


def write_result(out_dir, eval_name, eval_version, subject, metric, score, threshold,
                 cases, model_id="", prompt_version="", extra=None):
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    result = {
        "eval": eval_name,
        "eval_version": eval_version,
        "timestamp": ts,
        "subject": subject,
        "model_id": model_id,
        "prompt_version": prompt_version,
        "metric": metric,
        "score": round(score, 4),
        "threshold": threshold,
        "passed": score >= threshold,
        "cases": cases,
    }
    if extra:
        result.update(extra)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{eval_name}-{ts}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    return result, path


def print_summary(result, path):
    status = "ĐẠT" if result["passed"] else "KHÔNG ĐẠT"
    print(f"[{result['eval']}] {result['metric']} = {result['score']:.2%} "
          f"(ngưỡng {result['threshold']:.0%}) -> {status}")
    print(f"Kết quả: {path}")


def utf8_stdio():
    """Tránh lỗi mã hoá tiếng Việt trên console Windows."""
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
