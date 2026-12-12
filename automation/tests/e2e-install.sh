#!/usr/bin/env bash
# Kiểm thử end-to-end việc áp dụng framework vào một dự án đích giả lập — đúng như người dùng làm:
#   đặt framework vào .ai-sdlc/ → install.sh → điền profile → validate --project → pilot-readiness → metrics.
# Bắt lỗi hồi quy mà unit test không thấy: file rác/sai chỗ khi cài, ghi đè file của dự án, cài lại không
# idempotent, đường dẫn .ai-sdlc/... trong file đã cài bị gãy, hook không chạy từ vị trí đã cài.
#
# Chạy: bash automation/tests/e2e-install.sh [--archive <ai-sdlc-framework-x.y.z.tar.gz>]
#   Mặc định lấy framework từ cây làm việc (file được git theo dõi + file mới chưa bị ignore).
#   --archive: cài từ gói phát hành do automation/release.py tạo (release.yml chạy trước khi publish).
# E2E_KEEP=1 giữ lại thư mục dự án giả lập để điều tra lỗi.
# CI: job e2e-install (validate.yml) và bước kiểm tra gói trong release.yml.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
FW="$(cd "$HERE/../.." && pwd)"
PY=${PYTHON:-$(command -v python3 || command -v python)}
archive=""
[ "${1:-}" = "--archive" ] && archive="${2:?thiếu đường dẫn gói}"
pass=0; failn=0
ok()  { pass=$((pass+1)); }
bad() { failn=$((failn+1)); echo "  ✗ $1"; }
check() { if eval "$2"; then ok; else bad "$1"; fi; }   # $1 mô tả  $2 điều kiện (chuỗi lệnh)

tmp=$(mktemp -d)
export CLAUDE_PROJECT_DIR="$tmp/none"   # hook chạy trong test không được ghi vào repo framework
export GIT_AUTHOR_NAME="Dev Test" GIT_AUTHOR_EMAIL="dev@example.com"
export GIT_COMMITTER_NAME="Dev Test" GIT_COMMITTER_EMAIL="dev@example.com"
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false

# Đặt bản framework vào $1/.ai-sdlc
place_fw() {
  mkdir -p "$1/.ai-sdlc"
  if [ -n "$archive" ]; then
    tar -xzf "$archive" -C "$1/.ai-sdlc" --strip-components=1
  else
    ( cd "$FW" && git ls-files -z --cached --others --exclude-standard ) | while IFS= read -r -d '' f; do
      [ -f "$FW/$f" ] || continue
      mkdir -p "$1/.ai-sdlc/$(dirname "$f")"; cp -p "$FW/$f" "$1/.ai-sdlc/$f"
    done
  fi
}
# Dự án Node.js nhỏ, đã có lịch sử git
new_project() {
  mkdir -p "$1/src"
  printf '{ "name": "demo-app", "version": "1.0.0", "private": true }\n' > "$1/package.json"
  printf 'export const add = (a, b) => a + b;\n' > "$1/src/index.js"
  printf '# demo-app\n' > "$1/README.md"
  printf 'node_modules/\n' > "$1/.gitignore"
  ( cd "$1" && git init -q -b main 2>/dev/null || git init -q; git add -A && git commit -qm "feat: initial" )
}
# Checksum mọi file ngoài .git và .ai-sdlc (để so trước/sau)
snapshot() { ( cd "$1" && find . -path ./.git -prune -o -path ./.ai-sdlc -prune -o -type f -print | LC_ALL=C sort | xargs sha256sum ); }

[ -n "$archive" ] && echo "(cài từ gói: $archive)"
version=$(tr -d '[:space:]' < "$FW/VERSION")

# --- 1. Cài vào dự án sạch -----------------------------------------------------
echo "== install.sh: dự án sạch =="
A="$tmp/app"; new_project "$A"; place_fw "$A"
[ -n "$archive" ] && version=$(tr -d '[:space:]' < "$A/.ai-sdlc/VERSION")
before=$(cd "$A" && ls -A | LC_ALL=C sort)
out=$(cd "$A" && bash .ai-sdlc/automation/install.sh 2>&1); rc=$?
check "install.sh exit $rc (mong đợi 0): $out" '[ $rc -eq 0 ]'
check "install.sh không in phiên bản v$version" 'printf "%s" "$out" | grep -qF "v$version"'

expected=".claude/settings.json .claude/hooks/guard.sh .claude/hooks/audit-log.sh .github/PULL_REQUEST_TEMPLATE.md
.github/workflows/ai-sdlc.yml CLAUDE.md project-profile.yaml docs/evidence-index.md docs/risk-register.md"
for f in $expected; do check "thiếu file sau khi cài: $f" '[ -f "$A/$f" ]'; done
for d in ai-usage gates waivers evals metrics ai-impact ai-data; do
  check "thiếu docs/$d/.gitkeep" '[ -f "$A/docs/$d/.gitkeep" ]'
done
for f in "$FW"/.claude/agents/*.md "$FW"/.claude/commands/*.md; do
  rel=".claude/$(basename "$(dirname "$f")")/$(basename "$f")"
  check "thiếu $rel" '[ -f "$A/$rel" ]'
done
# Không tạo gì ngoài các mục đã biết ở gốc dự án
after=$(cd "$A" && ls -A | LC_ALL=C sort)
extra=$(comm -13 <(printf '%s\n' $before) <(printf '%s\n' $after) | grep -vxE '\.claude|\.github|CLAUDE\.md|docs|project-profile\.yaml')
check "install.sh tạo mục lạ ở gốc dự án: $(printf '%s' "$extra" | tr '\n' ' ')" '[ -z "$extra" ]'
check "profile: framework.version ≠ $version" 'grep -qE "^  version: \"$version\"" "$A/project-profile.yaml"'
check ".gitignore chưa có .ai-audit/" 'grep -qxF ".ai-audit/" "$A/.gitignore"'
check ".gitignore mất dòng cũ của dự án" 'grep -qxF "node_modules/" "$A/.gitignore"'
check "file của dự án bị thay đổi" '[ "$(cat "$A/README.md")" = "# demo-app" ] && [ -f "$A/src/index.js" ]'
check "hook guard.sh không có quyền chạy như bản gốc" '[ ! -x "$FW/.claude/hooks/guard.sh" ] || [ -x "$A/.claude/hooks/guard.sh" ]'

# --- 2. Cài lại: idempotent -----------------------------------------------------
echo "== install.sh: chạy lại (idempotent) =="
s1=$(snapshot "$A")
out2=$(cd "$A" && bash .ai-sdlc/automation/install.sh 2>&1); rc=$?
check "install lần 2 exit $rc" '[ $rc -eq 0 ]'
check "install lần 2 vẫn tạo file mới" '! printf "%s" "$out2" | grep -qE "^  \+ "'
check "install lần 2 không liệt kê file bị bỏ qua" 'printf "%s" "$out2" | grep -qF "  - CLAUDE.md"'
s2=$(snapshot "$A")
check "install lần 2 làm thay đổi file: $(diff <(echo "$s1") <(echo "$s2") | head -3)" '[ "$s1" = "$s2" ]'
check ".ai-audit/ bị thêm trùng vào .gitignore" '[ "$(grep -cxF ".ai-audit/" "$A/.gitignore")" -eq 1 ]'

# --- 3. Đường dẫn .ai-sdlc/... trong file đã cài phải tồn tại ------------------
echo "== đường dẫn .ai-sdlc/... trong file đã cài =="
refs=$(cd "$A" && grep -rhoE '\.ai-sdlc/[A-Za-z0-9_./-]+' .claude .github CLAUDE.md project-profile.yaml docs 2>/dev/null \
  | sed -E 's#[.)/]+$##' | LC_ALL=C sort -u)
n=0
for r in $refs; do
  n=$((n+1))
  check "đường dẫn gãy trong file đã cài: $r" '[ -e "$A/$r" ]'
done
check "không tìm thấy dẫn chiếu .ai-sdlc/ nào (grep hỏng?)" '[ $n -gt 3 ]'

# --- 4. Hook chạy từ vị trí đã cài ---------------------------------------------
echo "== hook đã cài =="
printf '%s' '{"tool_name":"Bash","tool_input":{"command":"cat .env"}}' \
  | ( cd "$A" && CLAUDE_PROJECT_DIR="$A" bash .claude/hooks/guard.sh ) >/dev/null 2>&1; rc=$?
check "guard.sh đã cài không chặn đọc .env (rc=$rc)" '[ $rc -eq 2 ]'
printf '%s' '{"tool_name":"Bash","tool_input":{"command":"git status"}}' \
  | ( cd "$A" && CLAUDE_PROJECT_DIR="$A" bash .claude/hooks/guard.sh ) >/dev/null 2>&1; rc=$?
check "guard.sh đã cài chặn lệnh vô hại (rc=$rc)" '[ $rc -eq 0 ]'
printf '%s' '{"session_id":"e2e","hook_event_name":"SessionStart"}' \
  | ( cd "$A" && CLAUDE_PROJECT_DIR="$A" bash .claude/hooks/audit-log.sh ) >/dev/null 2>&1
check "audit-log.sh đã cài không ghi .ai-audit/" 'ls "$A"/.ai-audit/*.jsonl >/dev/null 2>&1'
check ".ai-audit/ không bị git ignore" '( cd "$A" && git check-ignore -q .ai-audit/x.jsonl )'
check "settings.json không phải JSON hợp lệ" '"$PY" -c "import json,sys; json.load(open(sys.argv[1], encoding=\"utf-8\"))" "$A/.claude/settings.json"'

# --- 5. validate --project ------------------------------------------------------
echo "== validate-framework.sh --project =="
out=$(cd "$A" && AI_SDLC_POLICY_ENGINE=bash bash .ai-sdlc/automation/validate-framework.sh --project 2>&1); rc=$?
check "profile mặc định chưa điền owners mà validate vẫn PASS" '[ $rc -ne 0 ]'
sed -i -E 's/^([[:space:]]+(sponsor|compliance|tech_lead|security|ai_steward)): ""/\1: "role-\2"/' "$A/project-profile.yaml"
engines="bash"; command -v "${CONFTEST:-conftest}" >/dev/null 2>&1 && engines="bash conftest"
for eng in $engines; do
  out=$(cd "$A" && AI_SDLC_POLICY_ENGINE=$eng bash .ai-sdlc/automation/validate-framework.sh --project 2>&1); rc=$?
  check "[$eng] validate --project FAIL sau khi điền owners: $(printf '%s' "$out" | grep '✗' | head -3)" '[ $rc -eq 0 ]'
done

# --- 6. pilot-readiness ---------------------------------------------------------
echo "== pilot-readiness.py =="
out=$(cd "$A" && "$PY" -B .ai-sdlc/automation/pilot-readiness.py 2>&1); rc=$?
check "pilot-readiness báo SẴN SÀNG khi chưa có hồ sơ pilot" '[ $rc -eq 1 ] && printf "%s" "$out" | grep -q "CHƯA SẴN SÀNG"'
sed -i -E 's/^([[:space:]]+approved_ref): ""/\1: "AIT-001"/' "$A/project-profile.yaml"
nd() { ( cd "$A" && "$PY" -B .ai-sdlc/automation/new-doc.py "$@" >/dev/null 2>&1 ); }
nd risk-assessment docs/risk-assessment.md; check "new-doc.py risk-assessment exit $?" '[ -f "$A/docs/risk-assessment.md" ]'
nd pilot-report docs/pilot/PLT-001.md;      check "new-doc.py pilot-report exit $?" '[ -f "$A/docs/pilot/PLT-001.md" ]'
nd training-log.template.md docs/training-log.md
printf '\n| dev-a | Developer | %s | v%s | Đạt |\n' "2026-01-05" "$version" >> "$A/docs/training-log.md"
nd risk-assessment docs/risk-assessment.md; rc=$?
check "new-doc.py ghi đè file đã có (rc=$rc, mong đợi 1)" '[ $rc -eq 1 ]'
nd khong-co docs/x.md; rc=$?
check "new-doc.py template không tồn tại phải exit 2 (rc=$rc)" '[ $rc -eq 2 ]'
printf '{ "lead_time_days": { "previous": 5 } }\n' > "$A/docs/metrics/inputs-baseline.json"
out=$(cd "$A" && "$PY" -B .ai-sdlc/automation/pilot-readiness.py 2>&1); rc=$?
check "pilot-readiness chưa SẴN SÀNG khi đã đủ hồ sơ: $(printf '%s' "$out" | grep '✗')" '[ $rc -eq 0 ]'

# Mọi template, tạo ở hai độ sâu khác nhau, không làm gãy link khi validate dự án
for t in "$A"/.ai-sdlc/templates/*.template.md; do
  b=$(basename "$t" .template.md)
  nd "$b" "docs/e2e-templates/$b.md"; nd "$b" "docs/e2e-templates/deep/x/$b.md"
done
out=$(cd "$A" && AI_SDLC_POLICY_ENGINE=bash bash .ai-sdlc/automation/validate-framework.sh --project 2>&1); rc=$?
check "template tạo bằng new-doc.py làm validate FAIL: $(printf '%s' "$out" | grep '✗' | head -5)" '[ $rc -eq 0 ]'
find "$A/docs/e2e-templates" -type f -delete; find "$A/docs/e2e-templates" -depth -type d -exec rmdir {} \;

# --- 7. metrics dashboard -------------------------------------------------------
echo "== metrics.py =="
( cd "$A" && git add -A && git commit -qm "chore: adopt AI-SDLC framework" )
out=$(cd "$A" && "$PY" -B .ai-sdlc/automation/metrics.py 2>&1); rc=$?
check "metrics.py exit $rc: $(printf '%s' "$out" | tail -3)" '[ $rc -eq 0 ]'
check "metrics.py không tạo dashboard trong docs/metrics/" 'ls "$A"/docs/metrics/*.md >/dev/null 2>&1'

# --- 8. Dự án đã có cấu hình riêng: không ghi đè --------------------------------
echo "== install.sh: không ghi đè file sẵn có =="
B="$tmp/existing"; new_project "$B"
mkdir -p "$B/.claude" "$B/.github"
printf '# CLAUDE.md của dự án\n' > "$B/CLAUDE.md"
printf '{ "permissions": { "allow": [] } }\n' > "$B/.claude/settings.json"
printf 'node_modules/\n.ai-audit/\n' > "$B/.gitignore"
( cd "$B" && git add -A && git commit -qm "chore: own config" )
sb=$(snapshot "$B"); place_fw "$B"
out=$(cd "$B" && bash .ai-sdlc/automation/install.sh 2>&1); rc=$?
check "install.sh exit $rc trên dự án có sẵn cấu hình" '[ $rc -eq 0 ]'
check "CLAUDE.md của dự án bị ghi đè" '[ "$(cat "$B/CLAUDE.md")" = "# CLAUDE.md của dự án" ]'
check "settings.json của dự án bị ghi đè" 'grep -qF "\"allow\": []" "$B/.claude/settings.json"'
check "không báo CLAUDE.md và settings.json bị bỏ qua" 'printf "%s" "$out" | grep -qF "  - CLAUDE.md" && printf "%s" "$out" | grep -qF "  - .claude/settings.json"'
check ".ai-audit/ bị thêm trùng vào .gitignore đã có" '[ "$(grep -cxF ".ai-audit/" "$B/.gitignore")" -eq 1 ]'
changed=$(diff <(echo "$sb") <(snapshot "$B") | grep '^<' | head -3)
check "file sẵn có bị sửa: $changed" '[ -z "$changed" ]'

# --- 9. Chạy sai chỗ ------------------------------------------------------------
echo "== install.sh: chạy khi chưa có .ai-sdlc/ =="
C="$tmp/empty"; mkdir -p "$C"
( cd "$C" && bash "$FW/automation/install.sh" >/dev/null 2>&1 ); rc=$?
check "install.sh không có .ai-sdlc/ phải exit 2 (rc=$rc)" '[ $rc -eq 2 ]'
check "install.sh sai chỗ vẫn tạo file" '[ -z "$(ls -A "$C")" ]'

if [ "${E2E_KEEP:-0}" = 1 ]; then echo "(giữ lại dự án giả lập: $tmp)"
else find "$tmp" -mindepth 1 -delete 2>/dev/null; rmdir "$tmp" 2>/dev/null; fi
echo "pass=$pass fail=$failn"
if [ $failn -eq 0 ]; then echo "✔ OK"; else echo "✘ Có lỗi"; fi
[ $failn -eq 0 ]
