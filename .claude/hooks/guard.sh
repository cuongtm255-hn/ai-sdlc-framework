#!/usr/bin/env bash
# PreToolUse hook — lớp bảo vệ bổ sung cho permissions trong settings.json.
# Chặn (exit 2) khi agent:
#   - đọc/sửa file secrets (.env, *.pem, *.key, id_rsa, secrets/)
#   - chạy lệnh Bash chạm tới file secrets hoặc lệnh phá huỷ (rm -rf/-fr, force-push, reset --hard)
# Hạn chế: so khớp chuỗi trên JSON đầu vào, KHÔNG phải sandbox. Vẫn cần least privilege
# ở mức OS/credential (xem governance/policies/autonomy-levels.md).

input=$(cat)

tool=$(printf '%s' "$input" | grep -oE '"tool_name"[[:space:]]*:[[:space:]]*"[^"]*"' | head -1 | sed -E 's/.*"([^"]*)"$/\1/')

block() {
  # Ghi vết lần chặn vào audit log (nếu hook audit-log có mặt); không ảnh hưởng quyết định chặn
  audit="$(dirname "$0")/audit-log.sh"
  [ -f "$audit" ] && printf '%s' "$input" | bash "$audit" --blocked "$1" >/dev/null 2>&1
  echo "AI-SDLC guard: chặn $tool — $1. Nếu thật sự cần, con người tự thực hiện hoặc xin waiver." >&2
  exit 2
}

# Chuỗi cần soi: Bash → command; công cụ file → file_path/path
case "$tool" in
  Bash) subject=$(printf '%s' "$input" | grep -oE '"command"[[:space:]]*:[[:space:]]*"([^"\\]|\\.)*"' | head -1) ;;
  Read|Edit|Write|MultiEdit|NotebookEdit)
        subject=$(printf '%s' "$input" | grep -oE '"(file_path|notebook_path|path)"[[:space:]]*:[[:space:]]*"[^"]*"' | head -1) ;;
  *) exit 0 ;;
esac
[ -z "$subject" ] && exit 0

# Bỏ qua file mẫu không chứa secret thật
cleaned=$(printf '%s' "$subject" | sed -E 's/\.env\.(example|sample|template)//g')

if printf '%s' "$cleaned" | grep -Eq '(^|[/\\ "'"'"'=])\.env([."'"'"' ]|$)|\.env\.[A-Za-z0-9_-]+|\.(pem|key|jks|keystore|p12|pfx|mobileprovision)([" ]|$)|id_rsa|id_ed25519|(^|[/\\ "])secrets[/\\]'; then
  block "truy cập file secrets"
fi

if [ "$tool" = "Bash" ]; then
  if printf '%s' "$subject" | grep -Eq 'rm[[:space:]]+(-[A-Za-z]*r[A-Za-z]*f|-[A-Za-z]*f[A-Za-z]*r|-r[[:space:]]+-f|-f[[:space:]]+-r|--recursive)'; then
    block "lệnh xoá đệ quy"
  fi
  if printf '%s' "$subject" | grep -Eq 'git[[:space:]]+push[^"]*(--force|-f([[:space:]]|$|")|--force-with-lease)'; then
    block "force-push"
  fi
  if printf '%s' "$subject" | grep -Eq 'git[[:space:]]+reset[[:space:]]+--hard'; then
    block "git reset --hard"
  fi
fi
exit 0
