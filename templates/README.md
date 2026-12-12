# Templates

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.12.0

Biểu mẫu chuẩn (`*.template.md`). Tạo tài liệu dự án bằng `python .ai-sdlc/automation/new-doc.py <template> <đích>` (vd. `new-doc.py risk-assessment docs/risk-assessment.md`): script copy, tự viết lại link tương đối để vẫn trỏ vào `.ai-sdlc/` và không ghi đè file đã có. Copy tay sẽ làm gãy link và `validate-framework.sh --project` báo lỗi.

| Template | Dùng ở giai đoạn | Lưu tại dự án (gợi ý) |
|---|---|---|
| [approved-ai-tools-register](approved-ai-tools-register.template.md) | Cấp tổ chức; tham chiếu ở G0 | Kho của AI Governance Board |
| [training-log](training-log.template.md) | 00 (G0) và định kỳ | `docs/training-log.md` |
| [risk-assessment](risk-assessment.template.md) | 00 | `docs/risk-assessment.md` |
| [gate-record](gate-record.template.md) | G0–G7 | `docs/gates/<Gx>-<ngày>.md` |
| [prd](prd.template.md) | 01 | `docs/` |
| [traceability-matrix](traceability-matrix.template.md) | 01 → 05 | `docs/traceability-matrix.md` |
| [adr](adr.template.md) | 02 | `docs/adr/` |
| [threat-model](threat-model.template.md) | 02 | `docs/security/` |
| [ai-system-inventory](ai-system-inventory.template.md) | 01 → 06 (sản phẩm có AI; CTL-016, đề xuất ADR-0005) | `docs/ai-system-inventory.md` |
| [ai-impact-assessment](ai-impact-assessment.template.md) | 00–02, rà soát ở 06 (CTL-017, đề xuất ADR-0005) | `docs/ai-impact/AIA-<năm>-<số>.md` |
| [ai-data-card](ai-data-card.template.md) | 02–04 (CTL-018, đề xuất ADR-0005) | `docs/ai-data/DS-<số>.md` |
| [ai-usage-record](ai-usage-record.template.md) | Mọi giai đoạn (T3/T4 theo POL-104 §3) | `docs/ai-usage/AUR-<năm>-<số>.md` |
| [test-plan](test-plan.template.md) | 04 | `docs/` |
| [release-record](release-record.template.md) | 05 | `docs/releases/` |
| [incident-report](incident-report.template.md) | 06 | `docs/incidents/` |
| [waiver](waiver.template.md) | Khi cần ngoại lệ | `docs/waivers/` |
| [evidence-index](evidence-index.template.md) | Mọi giai đoạn | `docs/evidence-index.md` |
| [security-policy](security-policy.template.md) | 05 (sản phẩm phát hành ra ngoài; CTL-020, đề xuất ADR-0007) | `SECURITY.md` ở gốc repo |
| [pilot-report](pilot-report.template.md) | Pilot trước v1.0 ([adoption/pilot](../adoption/pilot/README.md)) | `docs/pilot/PLT-<năm>-<số>.md` |
| [compliance-review](compliance-review.template.md) | Khi Legal xác nhận ma trận tuân thủ | `governance/compliance/reviews/REV-<năm>-<số>.md` |
