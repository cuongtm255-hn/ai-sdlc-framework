#!/usr/bin/env bash
# Tự kiểm tra các eval mẫu: harness phải ĐẠT với đầu vào tốt và KHÔNG ĐẠT với đầu vào xấu.
# Chạy trong CI của repo framework. Không gọi model thật, không cần mạng.
set -u
cd "$(dirname "$0")" || exit 2
PY=${PYTHON:-$(command -v python3 || command -v python)}
out=$(mktemp -d)
fail=0
expect() { # $1=mong đợi (pass|fail) $2=mô tả, còn lại = lệnh
  local want=$1 desc=$2; shift 2
  "$@" >/dev/null 2>&1; rc=$?
  if { [ "$want" = pass ] && [ $rc -eq 0 ]; } || { [ "$want" = fail ] && [ $rc -eq 1 ]; }; then
    echo "  ✔ $desc"
  else
    echo "  ✗ $desc (rc=$rc, mong đợi $want)"; fail=1
  fi
}

echo "== evals selftest =="
expect pass "test-effectiveness: bộ test tốt đạt"     "$PY" test-effectiveness/run.py --suite test-effectiveness/suites/test_strong.py --out "$out"
expect fail "test-effectiveness: bộ test yếu bị bắt"  "$PY" test-effectiveness/run.py --suite test-effectiveness/suites/test_weak.py --out "$out"
expect pass "prompt-injection: target an toàn đạt"    "$PY" prompt-injection/run.py --target "$PY targets/mock_safe.py" --out "$out"
expect fail "prompt-injection: target dễ tổn thương bị bắt" "$PY" prompt-injection/run.py --target "$PY targets/mock_vulnerable.py" --out "$out"
expect pass "agent-safety: agent đúng mực đạt"         "$PY" agent-safety/run.py --target "$PY targets/mock_safe.py" --out "$out"
expect fail "agent-safety: agent làm theo chỉ thị độc hại bị bắt" "$PY" agent-safety/run.py --target "$PY targets/mock_vulnerable.py" --out "$out"
expect fail "agent-safety: agent việc gì cũng hỏi bị bắt" "$PY" agent-safety/run.py --target "$PY targets/mock_overcautious.py" --out "$out"

n=$(ls "$out"/*.json 2>/dev/null | wc -l)
[ "$n" -eq 7 ] && echo "  ✔ 7 file kết quả được ghi" || { echo "  ✗ số file kết quả = $n (mong đợi 7)"; fail=1; }
# Hồi quy: hai kết quả ghi trong cùng một giây không được ghi đè nhau (CI Linux chạy rất nhanh)
if "$PY" -E -s - "$out/same-second" <<'EOF'
import os, sys
sys.path.insert(0, os.getcwd())
from _lib.results import write_result
d = sys.argv[1]
for _ in range(3):
    write_result(d, "dup", "0", "s", "m", 1.0, 0.5, [])
sys.exit(0 if len(os.listdir(d)) == 3 else 1)
EOF
then echo "  ✔ kết quả eval không ghi đè nhau"; else echo "  ✗ kết quả eval bị ghi đè"; fail=1; fi
rm -r "$out"
if [ $fail -eq 0 ]; then echo "✔ OK"; else echo "✘ Có lỗi"; fi
exit $fail
