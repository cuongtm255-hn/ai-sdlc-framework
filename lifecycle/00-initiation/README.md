# 00 — Initiation (Gate G0)

**Owner:** AI Steward · **Trạng thái:** Draft · **Version:** 0.2.0

**Mục tiêu:** quyết định dự án có được dùng AI không, ở Risk Tier nào, với công cụ/dữ liệu nào, ai chịu trách nhiệm.

| | |
|---|---|
| **Đầu vào** | Business case, phạm vi sơ bộ, danh sách công cụ AI dự kiến |
| **Hoạt động** | Chạy `automation/install.sh`; điền `project-profile.yaml`; phân loại dữ liệu; gán Risk Tier; chọn **profile** ([tailoring](../../governance/policies/tailoring.md)); chọn công cụ trong danh mục duyệt; chỉ định AI Steward & owners; đào tạo; khởi tạo risk register & evidence index |
| **Vai trò của AI** | A1: hỗ trợ soạn business case, phân tích rủi ro sơ bộ. **Không** tự gán Tier hay profile |
| **Đầu ra** | `project-profile.yaml`, risk assessment, G0 record (`docs/gates/`), `CLAUDE.md` của dự án |
| **Gate** | [G0](../../quality-gates/README.md#g0--initiation) — Sponsor (A) + Compliance (S) |
| **Templates** | [project-profile](../../adoption/project-profile.template.yaml), [approved-ai-tools-register](../../templates/approved-ai-tools-register.template.md), [training-log](../../templates/training-log.template.md), [risk-assessment](../../templates/risk-assessment.template.md), [gate-record](../../templates/gate-record.template.md) |
| **Evidence** | CTL-001, CTL-002, CTL-003, CTL-014 |
