#!/usr/bin/env bash
# Self-test cho các script thi hành của framework:
#   1. .claude/hooks/guard.sh          — chặn/cho phép đúng (guard-cases.txt)
#   2. automation/check-pr-disclosure.sh — luật POL-104 trên mô tả PR
#   3. .claude/hooks/audit-log.sh + automation/audit-summary.sh — ghi vết, che secret, JSON hợp lệ
# Chạy: bash automation/tests/run-tests.sh   (CI: job self-tests)
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
FW="$(cd "$HERE/../.." && pwd)"
H="$FW/.claude/hooks"
PY=${PYTHON:-$(command -v python3 || command -v python)}
pass=0; failn=0
ok()  { pass=$((pass+1)); }
bad() { failn=$((failn+1)); echo "  ✗ $1"; }

# --- 1. guard.sh -------------------------------------------------------------
echo "== guard.sh =="
tmp=$(mktemp -d)
export CLAUDE_PROJECT_DIR="$tmp"     # để log của guard không rơi vào repo
while IFS='|' read -r expect json; do
  [ -z "$expect" ] && continue
  printf '%s' "$json" | bash "$H/guard.sh" 2>/dev/null; rc=$?
  if { [ "$expect" = BLOCK ] && [ $rc -eq 2 ]; } || { [ "$expect" = ALLOW ] && [ $rc -eq 0 ]; }; then ok
  else bad "expect=$expect rc=$rc : $json"; fi
done < "$HERE/guard-cases.txt"

# --- 2. check-pr-disclosure.sh ----------------------------------------------
echo "== check-pr-disclosure.sh =="
tpl=$(cat "$FW/.github/PULL_REQUEST_TEMPLATE.md")
mk() { # $1 tier  $2 ai(0/1)  $3 đáng kể  $4 AUR  $5 threat model
  local b
  b=$(printf '%s' "$tpl" | sed "s/Risk Tier của thay đổi (T1–T4): /Risk Tier của thay đổi (T1–T4): $1/")
  if [ "$2" = 1 ]; then b=$(printf '%s' "$b" | sed 's/- \[ \] Có dùng AI/- [x] Có dùng AI/')
  else b=$(printf '%s' "$b" | sed 's/- \[ \] Không dùng AI/- [x] Không dùng AI/'); fi
  [ "$3" = 1 ] && b=$(printf '%s' "$b" | sed 's/- \[ \] Đóng góp của AI/- [x] Đóng góp của AI/')
  [ -n "$4" ] && b=$(printf '%s' "$b" | sed "s|AI Usage Record: <!--|AI Usage Record: $4 <!--|")
  [ "$5" = 1 ] && b=$(printf '%s' "$b" | sed 's/- \[ \] (T3+) Threat model/- [x] (T3+) Threat model/')
  printf '%s' "$b" | sed 's/- \[ \] Tôi đã đọc, hiểu/- [x] Tôi đã đọc, hiểu/'
}
pr() { # expect name body
  PR_BODY="$3" bash "$FW/automation/check-pr-disclosure.sh" >/dev/null; rc=$?
  if { [ "$1" = PASS ] && [ $rc -eq 0 ]; } || { [ "$1" = FAIL ] && [ $rc -ne 0 ]; }; then ok
  else bad "$2 (rc=$rc)"; fi
}
pr FAIL "template chưa điền"          "$tpl"
pr FAIL "body rỗng"                   ""
pr PASS "T1 không AI"                 "$(mk T1 0 0 '' 0)"
pr PASS "T1 AI đáng kể, không AUR"    "$(mk T1 1 1 '' 0)"
pr PASS "T2 AI không đáng kể"         "$(mk T2 1 0 '' 0)"
pr FAIL "T2 AI đáng kể thiếu AUR"     "$(mk T2 1 1 '' 0)"
pr PASS "T2 AI đáng kể có AUR"        "$(mk T2 1 1 'Claude, sinh service X, đã test' 0)"
pr FAIL "T3 AI thiếu AUR"             "$(mk T3 1 0 '' 1)"
pr FAIL "T3 thiếu threat model"       "$(mk T3 1 0 'docs/ai-usage/AUR-2026-001.md' 0)"
pr PASS "T3 đầy đủ"                   "$(mk T3 1 0 'docs/ai-usage/AUR-2026-001.md' 1)"
pr FAIL "thiếu tier"                  "$(mk '' 0 0 '' 0)"
pr FAIL "đánh dấu cả hai ô"           "$(mk T1 0 0 '' 0 | sed 's/- \[ \] Có dùng AI/- [x] Có dùng AI/')"
pr PASS "CRLF"                        "$(mk T2 1 1 'AUR tóm tắt' 0 | sed 's/$/\r/')"

# --- 3. audit-log.sh + audit-summary.sh -------------------------------------
echo "== audit-log.sh / audit-summary.sh =="
proj="$tmp/proj"; mkdir -p "$proj"; export CLAUDE_PROJECT_DIR="$proj"
( cd "$proj" && git init -q && git config user.name "Dev Test" )
fake_token="ghp_$(printf 'a%.0s' $(seq 1 36))"          # dựng động để không bị secret-scan của repo bắt
del_cmd="rm -f""r build"
log() { printf '%s' "$1" | ( cd "$proj" && bash "$H/audit-log.sh" ); }
log '{"session_id":"s1","hook_event_name":"SessionStart"}'
log "{\"session_id\":\"s1\",\"hook_event_name\":\"PostToolUse\",\"tool_name\":\"Bash\",\"tool_input\":{\"command\":\"curl -H \\\"Authorization: Bearer abcdefghij123\\\" https://x?api_key=SECRET123 && echo a@b.com && export TOKEN=$fake_token\"}}"
log '{"session_id":"s1","hook_event_name":"PostToolUse","tool_name":"Edit","tool_input":{"file_path":"/p/src/a.ts","old_string":"x","new_string":"y"}}'
printf '%s' "{\"session_id\":\"s1\",\"tool_name\":\"Bash\",\"tool_input\":{\"command\":\"$del_cmd\"}}" | bash "$H/guard.sh" 2>/dev/null
long=$(printf 'echo \\\\%.0s' $(seq 1 300))
log "{\"session_id\":\"s1\",\"hook_event_name\":\"PostToolUse\",\"tool_name\":\"Bash\",\"tool_input\":{\"command\":\"$long\"}}"
log '{"session_id":"s1","hook_event_name":"Stop"}'

logs=("$proj"/.ai-audit/*.jsonl)
[ -f "${logs[0]}" ] && ok || bad "không tạo được file log"
n=$(cat "$proj"/.ai-audit/*.jsonl | wc -l)
[ "$n" -eq 6 ] && ok || bad "số dòng log = $n (mong đợi 6)"
grep -qE 'SECRET123|abcdefghij123|ghp_a|a@b\.com' "$proj"/.ai-audit/*.jsonl && bad "rò rỉ secret/email trong log" || ok
grep -q '"event":"blocked"' "$proj"/.ai-audit/*.jsonl && ok || bad "guard không ghi sự kiện blocked"
"$PY" - "$proj/.ai-audit" <<'EOF' && ok || bad "log không phải JSON hợp lệ"
import json, glob, os, sys
for f in glob.glob(os.path.join(sys.argv[1], "*.jsonl")):
    for line in open(f, encoding="utf-8"):
        json.loads(line)
EOF
summary=$(cd "$proj" && bash "$FW/automation/audit-summary.sh" --session s1)
printf '%s' "$summary" | grep -q '| Lần bị guard chặn | 1 |' && ok || bad "audit-summary: đếm lần chặn sai"
printf '%s' "$summary" | grep -q '`/p/src/a.ts` (1 lần)' && ok || bad "audit-summary: thiếu file đã sửa"

# Hook không được làm hỏng phiên kể cả khi input rác
printf 'not json' | ( cd "$proj" && bash "$H/audit-log.sh" ); [ $? -eq 0 ] && ok || bad "audit-log exit ≠ 0 với input rác"

find "$tmp" -mindepth 1 -delete 2>/dev/null; rmdir "$tmp" 2>/dev/null
echo "pass=$pass fail=$failn"
if [ $failn -eq 0 ]; then echo "✔ OK"; else echo "✘ Có lỗi"; fi
[ $failn -eq 0 ]
