#!/usr/bin/env bash
# Hook ghi vết hoạt động của AI agent (audit trail) — CTL-006, CTL-011.
#
# Dùng làm:
#   - PostToolUse cho Bash|Edit|Write|MultiEdit|NotebookEdit  → event "tool"
#   - SessionStart / Stop                                     → event "session_start" / "stop"
#   - Được guard.sh gọi khi chặn                              → event "blocked" (đối số: --blocked "<lý do>")
#
# Ghi một dòng JSON / sự kiện vào .ai-audit/<YYYY-MM-DD>.jsonl tại thư mục gốc dự án.
# Không phụ thuộc jq. Không bao giờ làm hỏng phiên: mọi lỗi đều bị nuốt, luôn exit 0.
#
# Bảo vệ dữ liệu:
#   - Chỉ ghi lệnh (đã che secret, cắt 500 ký tự) và đường dẫn file — KHÔNG ghi nội dung file hay output.
#   - Che: token/khoá theo mẫu, giá trị sau password|secret|token|api_key=, email.
#   - .ai-audit/ được gitignore; chỉ commit bản tóm tắt đã rà soát (automation/audit-summary.sh).

{
  input=$(cat)
  root="${CLAUDE_PROJECT_DIR:-$(pwd)}"
  dir="$root/.ai-audit"
  mkdir -p "$dir" 2>/dev/null || exit 0

  # Lấy giá trị chuỗi JSON thô (vẫn ở dạng đã escape) của một khoá
  raw() { printf '%s' "$input" | grep -oE "\"$1\"[[:space:]]*:[[:space:]]*\"([^\"\\\\]|\\\\.)*\"" | head -1 \
            | sed -E "s/^\"$1\"[[:space:]]*:[[:space:]]*\"//; s/\"$//"; }

  redact() {
    sed -E \
      -e 's/AKIA[0-9A-Z]{16}/[REDACTED]/g' \
      -e 's/gh[pousr]_[A-Za-z0-9]{36}/[REDACTED]/g' \
      -e 's/github_pat_[A-Za-z0-9_]{20,}/[REDACTED]/g' \
      -e 's/xox[baprs]-[A-Za-z0-9-]{10,}/[REDACTED]/g' \
      -e 's/AIza[0-9A-Za-z_-]{35}/[REDACTED]/g' \
      -e 's/sk-[A-Za-z0-9_-]{20,}/[REDACTED]/g' \
      -e 's#([Bb]earer)[[:space:]]+[A-Za-z0-9._~+/-]{8,}=*#\1 [REDACTED]#g' \
      -e 's/((password|passwd|pwd|secret|token|api[_-]?key|access[_-]?key)[A-Za-z_]*[[:space:]]*[=:][[:space:]]*)[^[:space:]&;"\\]+/\1[REDACTED]/gI' \
      -e 's/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/[EMAIL]/g'
  }

  # Cắt chuỗi đã escape mà không để lại dấu '\' lẻ ở cuối (giữ JSON hợp lệ)
  clip() { local s="${1:0:500}"; while [[ "$s" =~ (^|[^\\])(\\\\)*\\$ ]]; do s="${s%?}"; done; printf '%s' "$s"; }

  ts=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  day=$(date -u +%Y-%m-%d)
  session=$(raw session_id)
  actor=$(git -C "$root" config user.name 2>/dev/null | redact | sed 's/"/\\"/g')
  branch=$(git -C "$root" rev-parse --abbrev-ref HEAD 2>/dev/null)

  if [ "${1:-}" = "--blocked" ]; then
    event="blocked"; tool=$(raw tool_name)
    reason=$(printf '%s' "${2:-}" | sed 's/\\/\\\\/g; s/"/\\"/g')
  else
    hook=$(raw hook_event_name)
    case "$hook" in
      SessionStart) event="session_start" ;;
      Stop|SessionEnd) event="stop" ;;
      *) event="tool" ;;
    esac
    tool=$(raw tool_name)
    reason=""
  fi

  target=""
  case "$tool" in
    Bash) target=$(clip "$(raw command | redact)") ;;
    Read|Edit|Write|MultiEdit) target=$(raw file_path | redact) ;;
    NotebookEdit) target=$(raw notebook_path | redact) ;;
  esac

  printf '{"ts":"%s","event":"%s","session":"%s","actor":"%s","branch":"%s","tool":"%s","target":"%s","reason":"%s"}\n' \
    "$ts" "$event" "$session" "$actor" "$branch" "$tool" "$target" "$reason" >> "$dir/$day.jsonl"
} 2>/dev/null
exit 0
