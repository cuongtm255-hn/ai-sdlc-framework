#!/usr/bin/env bash
# Tóm tắt audit log của AI agent (.ai-audit/*.jsonl) thành Markdown để dán vào
# AI Usage Record (mục "Bằng chứng tự động") hoặc báo cáo G6.
#
# Dùng (tại thư mục gốc dự án):
#   bash .ai-sdlc/automation/audit-summary.sh                     # tất cả log
#   bash .ai-sdlc/automation/audit-summary.sh --since 2026-12-01  # từ ngày (UTC)
#   bash .ai-sdlc/automation/audit-summary.sh --session <id>      # một phiên
#   bash .ai-sdlc/automation/audit-summary.sh --branch feature/x  # một nhánh
#
# Đầu ra chỉ gồm số liệu, đường dẫn file và lệnh đã được che secret lúc ghi log.
# Người dùng vẫn phải rà soát trước khi commit (POL-104, governance/audit).
set -u

dir=".ai-audit"; since=""; session=""; branch=""
while [ $# -gt 0 ]; do
  case "$1" in
    --since) since="$2"; shift 2 ;;
    --session) session="$2"; shift 2 ;;
    --branch) branch="$2"; shift 2 ;;
    --dir) dir="$2"; shift 2 ;;
    *) echo "Tham số không hợp lệ: $1" >&2; exit 2 ;;
  esac
done

shopt -s nullglob
files=("$dir"/*.jsonl)
if [ ${#files[@]} -eq 0 ]; then echo "Không có audit log trong $dir/" >&2; exit 1; fi

field() { sed -nE "s/.*\"$1\":\"(([^\"\\\\]|\\\\.)*)\".*/\1/p"; }

lines=$(
  for f in "${files[@]}"; do
    d=$(basename "$f" .jsonl)
    [ -n "$since" ] && [[ "$d" < "$since" ]] && continue
    cat "$f"
  done
)
[ -n "$session" ] && lines=$(printf '%s\n' "$lines" | grep -F "\"session\":\"$session\"")
[ -n "$branch" ]  && lines=$(printf '%s\n' "$lines" | grep -F "\"branch\":\"$branch\"")
lines=$(printf '%s\n' "$lines" | grep -v '^$')
if [ -z "$lines" ]; then echo "Không có sự kiện khớp bộ lọc." >&2; exit 1; fi

count() { printf '%s\n' "$lines" | grep -c "$1"; }
first=$(printf '%s\n' "$lines" | head -1 | field ts)
last=$(printf '%s\n' "$lines" | tail -1 | field ts)

echo "### Bằng chứng tự động (audit log)"
echo
echo "| Mục | Giá trị |"
echo "|---|---|"
echo "| Khoảng thời gian (UTC) | $first → $last |"
echo "| Số phiên | $(printf '%s\n' "$lines" | field session | sort -u | grep -vc '^$') |"
echo "| Người khởi chạy | $(printf '%s\n' "$lines" | field actor | sort -u | grep -v '^$' | paste -sd ',' - | sed 's/,/, /g') |"
echo "| Nhánh | $(printf '%s\n' "$lines" | field branch | sort -u | grep -v '^$' | paste -sd ',' - | sed 's/,/, /g') |"
echo "| Lệnh Bash đã chạy | $(count '"event":"tool".*"tool":"Bash"') |"
echo "| Lần sửa/tạo file | $(count '"event":"tool".*"tool":"\(Edit\|Write\|MultiEdit\|NotebookEdit\)"') |"
echo "| Lần bị guard chặn | $(count '"event":"blocked"') |"
echo

echo "**File bị agent sửa/tạo:**"
echo
files_changed=$(printf '%s\n' "$lines" | grep '"event":"tool"' | grep -E '"tool":"(Edit|Write|MultiEdit|NotebookEdit)"' | field target | sort | uniq -c | sort -rn)
if [ -n "$files_changed" ]; then
  printf '%s\n' "$files_changed" | sed -E 's/^ *([0-9]+) (.*)$/- `\2` (\1 lần)/'
else
  echo "- (không có)"
fi
echo

blocked=$(printf '%s\n' "$lines" | grep '"event":"blocked"')
echo "**Hành động bị chặn:**"
echo
if [ -n "$blocked" ]; then
  printf '%s\n' "$blocked" | while IFS= read -r l; do
    echo "- $(printf '%s' "$l" | field ts) · $(printf '%s' "$l" | field tool) · $(printf '%s' "$l" | field reason) · \`$(printf '%s' "$l" | field target)\`"
  done
else
  echo "- (không có)"
fi
echo
echo "_Sinh bởi automation/audit-summary.sh. Lệnh đã được che secret khi ghi log; người chịu trách nhiệm cần rà soát trước khi commit._"
