#!/usr/bin/env bash
# Self-test cho các script thi hành của framework:
#   1. .claude/hooks/guard.sh          — chặn/cho phép đúng (guard-cases.txt)
#   2. automation/check-pr-disclosure.sh — luật POL-104 trên mô tả PR
#   3. .claude/hooks/audit-log.sh + automation/audit-summary.sh — ghi vết, che secret, JSON hợp lệ
#   4. automation/validate-framework.sh --project — policy rules RULE-002..010 trên dự án giả lập,
#      chạy trên cả engine bash và Conftest (nếu có; CI đặt AI_SDLC_REQUIRE_CONFTEST=1)
#   5. automation/metrics.py — dashboard metrics trên dự án giả lập (metrics_test.py)
#   6. automation/compliance-check.py — ma trận thật đạt, lỗi cài vào bị bắt (compliance_test.py)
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

# --- 4. validate-framework.sh --project (policy rules) ------------------------
echo "== validate-framework.sh --project (RULE-xxx) =="
vp="$tmp/vproj"; mkdir -p "$vp/.ai-sdlc"
( cd "$FW" && git ls-files -z --cached --others --exclude-standard ) | while IFS= read -r -d '' f; do
  [ -f "$FW/$f" ] || continue
  mkdir -p "$vp/.ai-sdlc/$(dirname "$f")"; cp "$FW/$f" "$vp/.ai-sdlc/$f"
done
( cd "$vp" && git init -q && bash .ai-sdlc/automation/install.sh >/dev/null 2>&1 )
sed -i -E 's/^([[:space:]]+(sponsor|tech_lead|security|ai_steward)): ""/\1: "x"/' "$vp/project-profile.yaml"
cp "$vp/project-profile.yaml" "$tmp/base.yaml"
# Cùng bộ ca chạy trên cả hai engine (bash fallback và Conftest) để bảo đảm hai bản luật không lệch (ADR-0004).
CONFTEST=${CONFTEST:-conftest}; export CONFTEST
engines="bash"
if command -v "$CONFTEST" >/dev/null 2>&1; then engines="bash conftest"
elif [ "${AI_SDLC_REQUIRE_CONFTEST:-0}" = 1 ]; then bad "AI_SDLC_REQUIRE_CONFTEST=1 nhưng không tìm thấy '$CONFTEST'"
else echo "  (bỏ qua engine conftest: không tìm thấy '$CONFTEST')"; fi

# $1 expect (PASS|FAIL)  $2 tên  $3 mẫu lỗi mong đợi (khi FAIL)  $4 biểu thức sed áp lên profile gốc
vcase() {
  local out rc
  sed -E "$4" "$tmp/base.yaml" > "$vp/project-profile.yaml"
  out=$(cd "$vp" && AI_SDLC_POLICY_ENGINE="$ENG" bash .ai-sdlc/automation/validate-framework.sh --project 2>&1); rc=$?
  if [ "$1" = PASS ]; then
    [ $rc -eq 0 ] && ok || bad "[$ENG] $2: mong đợi PASS — $(printf '%s' "$out" | grep '✗' | head -3)"
  else
    { [ $rc -ne 0 ] && printf '%s' "$out" | grep -qF "$3"; } && ok || bad "[$ENG] $2: mong đợi lỗi '$3'"
  fi
}
HLT='s/domain_pack: ""/domain_pack: "healthcare"/; s/profile: "standard"/profile: "regulated"/; s/project_tier: "T2"/project_tier: "T3"/; s/max_autonomy: "A3"/max_autonomy: "A2"/'
for ENG in $engines; do
  vcase PASS "profile mặc định sau install" "" 's/^$//'
  vcase PASS "healthcare, regulated, T3, A2, D3" "" "$HLT; s/max_data_class: \"D1\"/max_data_class: \"D3\"/"
  vcase FAIL "healthcare nhưng dữ liệu D1" "RULE-009: pack 'healthcare' giả định dữ liệu D3 ⇒ max_data_class phải ≥ D3" "$HLT"
  vcase FAIL "ecommerce nhưng dữ liệu D1" "RULE-009: pack 'ecommerce' giả định dữ liệu D2" 's/domain_pack: ""/domain_pack: "ecommerce"/'
  vcase PASS "ecommerce, standard, T2, D2" "" 's/domain_pack: ""/domain_pack: "ecommerce"/; s/max_data_class: "D1"/max_data_class: "D2"/'
  vcase FAIL "public-sector với standard/T2" "RULE-009: pack 'public-sector' yêu cầu profile ≥ regulated" 's/domain_pack: ""/domain_pack: "public-sector"/'
  vcase FAIL "public-sector với T2" "RULE-009: pack 'public-sector' yêu cầu project_tier ≥ T3" 's/domain_pack: ""/domain_pack: "public-sector"/'
  vcase FAIL "pack không tồn tại" "RULE-009: domain_pack 'nope' không tồn tại" 's/domain_pack: ""/domain_pack: "nope"/'
  vcase FAIL "Tier không hợp lệ" "RULE-002: project_tier 'T9' không hợp lệ" 's/project_tier: "T2"/project_tier: "T9"/'
  vcase FAIL "profile không hợp lệ" "RULE-003: profile 'strict' không hợp lệ" 's/profile: "standard"/profile: "strict"/'
  vcase FAIL "D4 bị cấm" "RULE-004: max_data_class 'D4' không hợp lệ (D4 bị cấm)" 's/max_data_class: "D1"/max_data_class: "D4"/'
  vcase FAIL "lite nhưng có thành phần AI" "RULE-005" 's/profile: "standard"/profile: "lite"/; s/contains_ai_component: false/contains_ai_component: true/'
  vcase PASS "lite hợp lệ" "" 's/profile: "standard"/profile: "lite"/'
  vcase FAIL "T3 nhưng A3" "RULE-007: max_autonomy A3 vượt trần A2 của T3" 's/domain_pack: ""/domain_pack: "healthcare"/; s/profile: "standard"/profile: "regulated"/; s/project_tier: "T2"/project_tier: "T3"/; s/max_data_class: "D1"/max_data_class: "D3"/'
  vcase FAIL "T3 nhưng profile standard" "RULE-006" 's/project_tier: "T2"/project_tier: "T3"/; s/max_autonomy: "A3"/max_autonomy: "A2"/'
  vcase FAIL "lĩnh vực quy định nhưng standard" "RULE-006" 's/regulated_domain: \[\]/regulated_domain: ["health"]/'
  vcase FAIL "adapter không tồn tại" "RULE-008: adapter 'cobol' không tồn tại" 's/adapters: \["java-spring"\]/adapters: ["cobol"]/'
  vcase FAIL "owner chưa điền" "RULE-010: owners.security chưa điền" 's/^([[:space:]]+security): "x"/\1: ""/'
done

if [ "$engines" != "bash" ]; then
  # Chỉ Conftest đọc được YAML nhiều dòng (parser thật); bash fallback yêu cầu định dạng POL-007 §3.
  ENG=conftest
  vcase PASS "danh sách adapter dạng nhiều dòng" "" 's/^adapters: \["java-spring"\].*/adapters:\n  - java-spring\n  - python/'
  vcase FAIL "YAML nhiều dòng có adapter sai" "RULE-008: adapter 'cobol' không tồn tại" 's/^adapters: \["java-spring"\].*/adapters:\n  - java-spring\n  - cobol/'
  ( cd "$FW" && "$CONFTEST" verify --no-color -p governance/policies/rego >/dev/null 2>&1 ) && ok || bad "conftest verify (unit test Rego) fail"
fi
ENG=conftest CONFTEST=/nonexistent/conftest vcase FAIL "bắt buộc conftest nhưng thiếu binary" "không tìm thấy" 's/^$//'

# --- 5. metrics.py (dashboard) -------------------------------------------------
"$PY" -B -E -s "$HERE/metrics_test.py" && ok || bad "metrics_test.py fail (xem chi tiết ở trên)"

# --- 6. compliance-check.py (ma trận tuân thủ) ------------------------------
"$PY" -B -E -s "$HERE/compliance_test.py" && ok || bad "compliance_test.py fail (xem chi tiết ở trên)"

# --- 7. contract-check.py (hợp đồng adapter/pack v1, ADR-0006) -------------
"$PY" -B -E -s "$HERE/contract_test.py" && ok || bad "contract_test.py fail (xem chi tiết ở trên)"

# --- 7b. release.py, pilot-readiness.py, pilot-compare.py ------------------
"$PY" -B -E -s "$HERE/release_test.py" && ok || bad "release_test.py fail (xem chi tiết ở trên)"
"$PY" -B -E -s "$HERE/pilot_test.py" && ok || bad "pilot_test.py fail (xem chi tiết ở trên)"

# --- 8. Ma trận tương thích: mọi adapter × mọi domain pack cài & validate được ----
# Mỗi adapter ghép với một pack (vòng tròn) + một dự án không pack; profile điền theo sàn đọc từ pack.yaml.
# Đây cũng là "pilot mô phỏng": hai tổ hợp khác stack & ngành phải chạy được trước khi pilot thật.
echo "== Ma trận adapter × domain pack (--project) =="
ENG=bash
mapfile -t ADS < <(cd "$FW/adapters" && ls -d */ | tr -d /)
mapfile -t PKS < <(cd "$FW/domain-packs" && ls -d */ | tr -d /)
i=0
for ad in "${ADS[@]}"; do
  pk=${PKS[$(( i % ${#PKS[@]} ))]}; i=$((i+1))
  pf="$FW/domain-packs/$pk/pack.yaml"
  minp=$(sed -n 's/^min_profile:[[:space:]]*\([a-z]*\).*/\1/p' "$pf")
  mint=$(sed -n 's/^min_project_tier:[[:space:]]*T\([1-4]\).*/\1/p' "$pf")
  mind=$(sed -n 's/^min_data_class_assumed:[[:space:]]*D\([0-3]\).*/\1/p' "$pf")
  tier=$mint; prof=$minp
  [ "$prof" = lite ] && prof=standard
  [ "$tier" -ge 3 ] && prof=regulated
  aut=A3; [ "$tier" -ge 3 ] && aut=A2; [ "$tier" -ge 4 ] && aut=A1
  vcase PASS "$ad + $pk ($prof, T$tier, D$mind, AI component)" "" \
    "s/adapters: \[\"java-spring\"\]/adapters: [\"$ad\"]/; s/domain_pack: \"\"/domain_pack: \"$pk\"/; s/profile: \"standard\"/profile: \"$prof\"/; s/project_tier: \"T2\"/project_tier: \"T$tier\"/; s/max_data_class: \"D1\"/max_data_class: \"D$mind\"/; s/max_autonomy: \"A3\"/max_autonomy: \"$aut\"/; s/contains_ai_component: false/contains_ai_component: true/"
  vcase PASS "$ad không pack" "" "s/adapters: \[\"java-spring\"\]/adapters: [\"$ad\"]/"
done

# /ai-record chép tiêu chí "đáng kể" của POL-104 để agent khỏi đọc cả ai-policy.md:
# ngưỡng trong bản chép phải khớp nguồn chuẩn.
echo "== /ai-record khớp POL-104 =="
pol="$FW/governance/policies/ai-policy.md"; cmd="$FW/.claude/commands/ai-record.md"
for k in '30%' '50 dòng' 'A2 trở lên' 'T3/T4'; do
  if grep -qF "$k" "$pol" && grep -qF "$k" "$cmd"; then ok; else bad "ngưỡng '$k' lệch giữa ai-policy.md §3 và /ai-record"; fi
done

find "$tmp" -mindepth 1 -delete 2>/dev/null; rmdir "$tmp" 2>/dev/null
echo "pass=$pass fail=$failn"
if [ $failn -eq 0 ]; then echo "✔ OK"; else echo "✘ Có lỗi"; fi
[ $failn -eq 0 ]
