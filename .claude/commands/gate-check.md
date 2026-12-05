---
description: Kiểm tra tiêu chí của một Quality Gate (G0–G7) so với bằng chứng hiện có
argument-hint: <G0..G7>
---

Kiểm tra Quality Gate **$ARGUMENTS**.

0. Xác định framework root: `.ai-sdlc/` nếu tồn tại, ngược lại là thư mục gốc repo.
1. Đọc `project-profile.yaml` (gốc dự án) để biết Risk Tier và **profile** (lite/standard/regulated); đọc mục gate tương ứng trong `<root>/quality-gates/README.md` và quy tắc gộp gate của profile trong `<root>/governance/policies/tailoring.md`.
2. Với từng tiêu chí áp dụng (kể cả tiêu chí chỉ áp dụng từ Tier hiện tại trở lên), tìm bằng chứng thực tế trong repo (`docs/gates/`, `docs/ai-usage/`, `docs/evidence-index.md`…).
3. Xuất bảng: Tiêu chí | Đạt / Không đạt / Thiếu bằng chứng | Bằng chứng (đường dẫn) | Ghi chú.
4. Nêu rõ những gì không xác minh được. KHÔNG tự tuyên bố gate đã đạt hay duyệt gate — việc đó thuộc về người duyệt (con người). Gợi ý ghi quyết định vào `docs/gates/<Gx>-<ngày>.md` theo `<root>/templates/gate-record.template.md`.
