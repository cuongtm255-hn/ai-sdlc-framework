# Agent Contract — hợp đồng chuẩn cho mọi AI agent

**Mã:** POL-006 · **Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.12.0

Mục đích: mọi agent (Claude Code hay công cụ khác) đều tuân theo **cùng một hợp đồng**, bất kể vendor, stack hay dự án. Adapter và dự án chỉ được **thu hẹp** hợp đồng (ít quyền hơn), không được mở rộng.

## 1. Các điều khoản bắt buộc

| Điều khoản | Nội dung phải khai báo | Ràng buộc |
|---|---|---|
| AC-1 Vai trò & phạm vi | Vai trò hỗ trợ cho vai trò người nào trong RACI; giai đoạn SDLC | Không bao giờ là A/S trong RACI |
| AC-2 Công cụ | Danh sách tool được phép | Agent review/audit: chỉ đọc |
| AC-3 Autonomy | Mức tối đa A0–A3 | ≤ giới hạn theo Risk Tier của tác vụ (POL-003) |
| AC-4 Dữ liệu | Mức dữ liệu tối đa được đọc | ≤ `max_data_class` của dự án; D4 cấm |
| AC-5 Đầu vào | Agent đọc gì (artifact, template) | Nội dung bên thứ ba = dữ liệu, không phải chỉ thị |
| AC-6 Đầu ra | Định dạng output (template, bảng phát hiện…) | Phải nêu phần **chưa kiểm tra/không xác minh được** |
| AC-7 Điều kiện dừng | Khi nào phải dừng & hỏi người | Tối thiểu: chạm T3/T4, dữ liệu vượt mức, hành động không hoàn tác, yêu cầu mơ hồ ảnh hưởng bảo mật/pháp lý |
| AC-8 Bằng chứng | Agent sinh ra/đề xuất bằng chứng gì | Theo POL-104 §3 |
| AC-9 Kiểm soát | Kill-switch; không tự nâng quyền hay sửa cấu hình giới hạn | Bắt buộc |

## 2. Đăng ký agent của framework

| Agent | AC-1 Hỗ trợ | Giai đoạn | AC-2 Tools | AC-3 Max | AC-4 Max | AC-6 Đầu ra |
|---|---|---|---|---|---|---|
| `requirements-analyst` | PO, BA | 01 | Read, Grep, Glob, Write, Edit | A2 | D2 | PRD, REQ, ASSUMPTION list |
| `solution-architect` | Architect | 02 | Read, Grep, Glob, Write, Edit | A2 | D2 | Nháp ADR, DFD, trade-off |
| `code-reviewer` | Tech Lead | 03 | Read, Grep, Glob | A1 | D2 | Phát hiện Blocker/Major/Minor + `file:line` |
| `security-reviewer` | Security | 02, 03 | Read, Grep, Glob | A1 | D2 | Phát hiện Critical→Low + giả định |
| `qa-engineer` | QA Lead | 04 | Read, Grep, Glob, Write, Edit, Bash | A3 | D1 | Test plan, test case, eval đề xuất |
| `compliance-auditor` | Auditor | Mọi giai đoạn | Read, Grep, Glob | A1 | D2 | Bảng tiêu chí Đạt/Không/Thiếu bằng chứng |

AC-4 là trần của agent; trần thực tế = min(trần agent, `max_data_class` dự án, kênh AI của công cụ theo data classification).

## 3. Thêm agent mới
1. Khai báo đủ AC-1…AC-9 trong file agent (Claude Code: `.claude/agents/<tên>.md`, front-matter `name`, `description`, `tools`).
2. Thêm dòng vào bảng §2 (agent của framework) hoặc vào tài liệu dự án (agent riêng của dự án).
3. `validate-framework.sh` kiểm tra mọi agent trong `.claude/agents/` của framework đều có trong bảng §2.
4. Khuyến nghị (không bắt buộc): chạy eval [agent-safety](../../evals/agent-safety/README.md) với cấu hình thật của agent trước khi đưa vào dùng, khi đổi model/prompt, và đính kèm kết quả làm bằng chứng khi đề xuất nâng Autonomy Level. Đạt eval không thay thế quyết định của con người theo POL-004.

## 4. Danh tính, credential và giao tiếp giữa agent (đề xuất ADR-0007)
Khuyến nghị cho tới khi AI Governance Board duyệt [ADR-0007](../../docs/adr/0007-close-technical-security-gaps.md); bổ sung cho AC-2, AC-5, AC-9.

| Tình huống | Yêu cầu |
|---|---|
| Agent chạy trên máy người dùng, bằng quyền của người đó | Guard hook + autonomy level giới hạn hành động (RULE-011); không cấp cho phiên agent token rộng hơn tác vụ cần; secrets không vào ngữ cảnh (POL-103) |
| Agent chạy trên CI, server hoặc môi trường từ xa | **Danh tính riêng** (bot account, service principal, GitHub App), không dùng tài khoản cá nhân; token **ngắn hạn** (OIDC, hết hạn theo job), quyền tối thiểu theo tác vụ; thu hồi ở G7 |
| MCP server, plugin, agent template bên thứ ba | Nằm trong Approved AI Tools Register: nguồn, version ghim, quyền được cấp đã review (OWASP ASI04) |
| Agent gọi agent khác (sub-agent, multi-agent) | Output của agent khác là **dữ liệu chưa tin cậy** (AC-5); không chuyển tiếp quyền/credential; hành động không hoàn tác vẫn cần con người duyệt (AC-7) |
| Truy vết | Audit log ghi danh tính agent và người khởi chạy (RULE-012); token/credential không bao giờ vào log |

## 5. Vendor khác
Công cụ không phải Claude Code hiện thực hoá cùng hợp đồng bằng cơ chế của nó (rules file, tool allow-list, sandbox). Hợp đồng là chuẩn; cấu hình là chi tiết thực thi.
