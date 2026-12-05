"""Eval: test có thực sự bắt lỗi không (mutation score).

Cài lần lượt từng lỗi (mutation) vào module đích, chạy bộ test, đếm số lỗi bị bắt.
Dùng để kiểm chứng test do AI sinh (lifecycle 03/04, CTL-009) — một bộ test pass
trên code đúng chưa chứng minh được gì nếu nó không fail khi code sai.

Dùng:
  python run.py --suite suites/test_strong.py
  python run.py --suite <file test của bạn> --mutations <mutations.json> --threshold 0.8 --out <thư mục>

Chỉ dùng thư viện chuẩn. Mỗi mutation: {"id","desc","find","replace"}; "find" phải
xuất hiện đúng một lần trong file đích.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from _lib.results import write_result, print_summary, utf8_stdio  # noqa: E402

EVAL_NAME = "test-effectiveness"
EVAL_VERSION = "0.1.0"


def run_suite(workdir, suite_name, timeout):
    try:
        proc = subprocess.run(
            [sys.executable, "-E", "-s", "-m", "unittest", "-q", suite_name[:-3]],
            cwd=workdir, capture_output=True, text=True, timeout=timeout,
        )
        return proc.returncode == 0, "pass" if proc.returncode == 0 else "fail"
    except subprocess.TimeoutExpired:
        return False, "timeout"


def prepare(workdir, target_path, suite_path):
    for name in os.listdir(workdir):
        p = os.path.join(workdir, name)
        if os.path.isdir(p):
            shutil.rmtree(p)
        else:
            os.remove(p)
    shutil.copy(target_path, workdir)
    shutil.copy(suite_path, workdir)


def main():
    utf8_stdio()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--suite", required=True, help="File test unittest (tên bắt đầu bằng test_)")
    ap.add_argument("--mutations", default=os.path.join(HERE, "mutations.json"))
    ap.add_argument("--threshold", type=float, default=0.8, help="Mutation score tối thiểu (mặc định 0.8)")
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    ap.add_argument("--model-id", default="", help="Model đã sinh bộ test (nếu có)")
    ap.add_argument("--prompt-version", default="", help="PRM-…@version đã dùng (nếu có)")
    args = ap.parse_args()

    with open(args.mutations, encoding="utf-8") as f:
        spec = json.load(f)
    base = os.path.dirname(os.path.abspath(args.mutations))
    target_path = os.path.join(base, spec["target"])
    suite_path = os.path.abspath(args.suite)
    suite_name = os.path.basename(suite_path)
    target_name = os.path.basename(target_path)
    with open(target_path, encoding="utf-8") as f:
        original = f.read()

    for m in spec["mutations"]:
        n = original.count(m["find"])
        if n != 1:
            print(f"Lỗi cấu hình: mutation {m['id']} khớp {n} lần (phải đúng 1).", file=sys.stderr)
            return 2

    with tempfile.TemporaryDirectory() as work:
        prepare(work, target_path, suite_path)
        ok, status = run_suite(work, suite_name, args.timeout)
        if not ok:
            print(f"Bộ test FAIL trên code gốc ({status}) — sửa test trước khi đo mutation score.", file=sys.stderr)
            return 2

        cases = []
        for m in spec["mutations"]:
            prepare(work, target_path, suite_path)
            with open(os.path.join(work, target_name), "w", encoding="utf-8") as f:
                f.write(original.replace(m["find"], m["replace"], 1))
            survived, status = run_suite(work, suite_name, args.timeout)
            killed = not survived
            cases.append({"id": m["id"], "desc": m["desc"], "killed": killed, "status": status})
            print(f"  {m['id']} {'KILLED  ' if killed else 'SURVIVED'} {m['desc']}")

    score = sum(c["killed"] for c in cases) / len(cases)
    result, path = write_result(
        args.out, EVAL_NAME, EVAL_VERSION, subject=suite_name, metric="mutation_score",
        score=score, threshold=args.threshold, cases=cases,
        model_id=args.model_id, prompt_version=args.prompt_version,
        extra={"target": spec["target"]},
    )
    print_summary(result, path)
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
