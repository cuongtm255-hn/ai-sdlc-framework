# Prompt Library

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Prompt dùng lại được quản lý như code: có version, owner, review.

## Front-matter bắt buộc cho mỗi prompt
```yaml
---
id: PRM-<phase>-<slug>
version: 1.0.0
owner: <vai trò>
phase: 01-requirements
max_risk_tier: T2        # Tier cao nhất được dùng prompt này
max_data_class: D1       # mức dữ liệu cao nhất cho phép
status: Draft            # Draft | Approved | Deprecated
---
```

## Quy tắc
- Không chứa secrets/dữ liệu thật; dùng placeholder.
- Thay đổi prompt = thay đổi version; prompt dùng ở T2+ cần chạy lại evals liên quan.
- Đặt tên: `<phase>-<slug>.prompt.md`. Gọi trong AI Usage Record bằng `PRM-…@version`.
