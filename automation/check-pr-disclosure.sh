#!/usr/bin/env bash
# Kiểm tra mục AI Disclosure trong mô tả PR (POL-104).
# Đầu vào: biến môi trường PR_BODY (CI truyền qua env, không nội suy vào lệnh).
#
# Quy tắc:
#  - Đúng một trong hai ô "Không dùng AI" / "Có dùng AI" được đánh dấu.
#  - Risk Tier T1–T4 được khai báo.
#  - Ô "Tôi đã đọc, hiểu..." được đánh dấu.
#  - Có dùng AI và (T3+ hoặc T2 + đóng góp đáng kể) → phải có tham chiếu AI Usage Record.
#  - T3+ → ô Threat model/Security review được đánh dấu.
set -u

body=$(printf '%s' "${PR_BODY:-}" | tr -d '\r')
fail=0
err() { echo "✗ $1"; fail=1; }
checked() { printf '%s\n' "$body" | grep -Eq "^[[:space:]]*- \[[xX]\] $1"; }

[ -n "$body" ] || { echo "✗ Mô tả PR trống — dùng .github/PULL_REQUEST_TEMPLATE.md"; exit 1; }

no_ai=0; ai=0
checked "Không dùng AI" && no_ai=1
checked "Có dùng AI" && ai=1
[ $((no_ai + ai)) -eq 1 ] || err "Phải đánh dấu đúng một ô: 'Không dùng AI' hoặc 'Có dùng AI'"

tier=$(printf '%s\n' "$body" | grep -E 'Risk Tier' | grep -oE ':[[:space:]]*T[1-4]' | grep -oE 'T[1-4]' | head -1)
[ -n "$tier" ] || err "Chưa khai báo Risk Tier (T1–T4)"

checked "Tôi đã đọc, hiểu" || err "Chưa xác nhận 'Tôi đã đọc, hiểu và có thể giải thích mọi thay đổi'"

significant=0
checked "Đóng góp của AI là \*\*đáng kể\*\*" && significant=1

need_aur=0
if [ "$ai" -eq 1 ]; then
  case "$tier" in
    T3|T4) need_aur=1 ;;
    T2) [ "$significant" -eq 1 ] && need_aur=1 ;;
  esac
fi
if [ "$need_aur" -eq 1 ]; then
  printf '%s\n' "$body" | grep -Eq 'AI Usage Record:[[:space:]]*[^<[:space:]]' \
    || err "Thiếu tham chiếu AI Usage Record (bắt buộc với $tier theo POL-104)"
fi

case "$tier" in
  T3|T4) checked "\(T3\+\) Threat model" || err "$tier: chưa xác nhận Threat model/Security review" ;;
esac

if [ "$fail" -eq 0 ]; then echo "✔ AI Disclosure hợp lệ (Tier=$tier, AI=$ai, AUR bắt buộc=$need_aur)"; fi
exit "$fail"
