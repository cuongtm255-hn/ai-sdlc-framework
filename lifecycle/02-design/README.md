# 02 — Design (Gate G2)

**Owner:** Architect · **Trạng thái:** Draft · **Version:** 0.9.0

**Mục tiêu:** kiến trúc và quyết định thiết kế được ghi nhận, có threat model cho phần rủi ro cao.

| | |
|---|---|
| **Đầu vào** | Requirements đã qua G1, Risk Tier, data classification |
| **Hoạt động** | Thiết kế kiến trúc; ghi ADR; threat model (bắt buộc T3+, gồm mối đe doạ đặc thù LLM: prompt injection, data leakage, excessive agency); thiết kế dữ liệu & luồng dữ liệu tới AI; chọn thư viện (kiểm tra tồn tại, license) |
| **Vai trò của AI** | A1–A2: đề xuất phương án, so sánh trade-off, soạn nháp ADR/diagram, gợi ý threat. Architect quyết định |
| **Đầu ra** | Architecture doc, ADRs, threat model, data-flow diagram |
| **Gate** | [G2](../../quality-gates/README.md#g2--design) — Architect + Security |
| **Templates** | [adr](../../templates/adr.template.md), [threat-model](../../templates/threat-model.template.md), [ai-impact-assessment](../../templates/ai-impact-assessment.template.md), [ai-data-card](../../templates/ai-data-card.template.md) |
| **Agent** | `solution-architect`, `security-reviewer` |
| **Evidence** | CTL-005 |
