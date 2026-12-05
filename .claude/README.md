# Cấu hình Claude Code

Hiện thực hoá [autonomy-levels.md](../governance/policies/autonomy-levels.md) và [data-classification.md](../governance/policies/data-classification.md) cho Claude Code. Thư mục này được `automation/install.sh` copy vào `.claude/` của dự án đích.

| Thành phần | Vai trò |
|---|---|
| `settings.json` → `permissions` | Allow/ask/deny theo mẫu lệnh, mặc định tương ứng **A3** (push/commit phải hỏi) |
| `hooks/audit-log.sh` | Ghi vết (SessionStart, PostToolUse, Stop và các lần guard chặn) vào `.ai-audit/`; tóm tắt bằng `automation/audit-summary.sh` |
| `settings.json` → `hooks` + `hooks/guard.sh` | Lớp thứ hai (PreToolUse): chặn truy cập secrets và lệnh phá huỷ kể cả khi viết khác mẫu deny (vd. `rm -fr`, `cat ./.env`) |
| `agents/` | Sub-agent theo vai trò; agent review/audit **chỉ có quyền đọc** (không Bash/Write) |
| `commands/` | Slash command `/gate-check`, `/ai-record`, `/sdlc-phase` |

## Giới hạn cần biết (defense in depth)
- Permissions và hook đều **so khớp chuỗi**, không phải sandbox: lệnh được làm rối (biến, base64, script trung gian) có thể lọt.
- Vì vậy kiểm soát gốc phải nằm ở **môi trường**: không để secrets trong working copy, credential của agent có phạm vi tối thiểu và thời hạn ngắn, chạy agent A3 trong container/VM khi xử lý dữ liệu D2+.
- Hành động không hoàn tác luôn cần con người duyệt (POL-004 §3), bất kể cấu hình.

## Tuỳ chỉnh tại dự án
Chỉ **thêm** deny/ask hoặc siết hook; không bỏ deny mặc định nếu không có waiver. Thiết lập cá nhân đặt ở `settings.local.json` (đã gitignore).
