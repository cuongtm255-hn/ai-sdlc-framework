# Compliance Mapping

**Owner:** Compliance / Legal · **Trạng thái:** Draft — *chỉ dẫn, chưa được Legal xác nhận* · **Version:** 0.11.0

> ⚠️ Bảng dưới liên hệ **ở mức chủ đề** giữa chuẩn/regulation và control của framework. Ma trận **theo từng điều khoản** (bản Draft) có ở [compliance/](compliance/README.md) cho NIST AI RMF, Luật Bảo vệ dữ liệu cá nhân 2025, NIST SSDF, OWASP LLM/Agentic, EU AI Act và ISO/IEC 42001; mọi điểm `TODO(verify)` phải được Compliance/Legal xác nhận (theo khu vực pháp lý & ngành) trước khi dùng làm bằng chứng audit chính thức.

Phân biệt hai đối tượng điều chỉnh:
- **(Q) Quy trình** — việc *dùng AI để phát triển* phần mềm (mọi dự án).
- **(S) Sản phẩm** — phần mềm *có thành phần AI* cung cấp cho người dùng (`contains_ai_component: true`). Nhiều nghĩa vụ của luật AI (minh bạch với người dùng, giám sát con người, quản lý rủi ro hệ thống AI) thuộc nhóm này.

## 1. Chuẩn & khung quốc tế

| Khung | Đối tượng | Control framework liên quan |
|---|---|---|
| ISO/IEC 42001 (AI Management System) | Q + S | POL-001, RACI, risk register, audit, cải tiến liên tục, tài liệu hoá sử dụng AI (CTL-006). Ma trận điều 4–10 + Annex A (danh mục `TODO(verify)`): [compliance/iso-iec-42001.md](compliance/iso-iec-42001.md) |
| NIST AI RMF 1.0 (Govern, Map, Measure, Manage) | Q + S | Govern → `governance/`; Map → G0 & risk tiering; Measure → `evals/`, metrics; Manage → G5–G6, incident. Ma trận 72 subcategory: [compliance/nist-ai-rmf.md](compliance/nist-ai-rmf.md) |
| EU AI Act | **Chủ yếu S** | Phân loại rủi ro hệ thống AI của sản phẩm (risk-tiering §3) → CTL-015; minh bạch với người dùng cuối và giám sát con người trong sản phẩm → CTL-015, NFR ở G1, evals ở G4. POL-104 (disclosure nội bộ) **không** thay thế nghĩa vụ minh bạch của Act. Đã sửa bởi Regulation (EU) 2026/1744 (lùi mốc high-risk). Ma trận theo điều: [compliance/eu-ai-act.md](compliance/eu-ai-act.md) (`TODO(verify)` với Official Journal) |
| ISO/IEC 27001 / 27002 | Q + S | Data classification, least privilege, secret scan, incident, retention |
| NIST SP 800-218 (SSDF) | Q | Giai đoạn 02–05, SAST/DAST, SCA, review, threat model. Ma trận 42 task: [compliance/nist-ssdf.md](compliance/nist-ssdf.md) |
| ISO/IEC/IEEE 12207 | Q | Khung 8 giai đoạn `lifecycle/` |
| OWASP Top 10 for LLM Applications (2025) + Agentic Applications (2026) | S (và agent trong Q) | RSK-005, threat model TM-001..005, evals an toàn, `security-reviewer`. Ma trận: [compliance/owasp-llm-agentic.md](compliance/owasp-llm-agentic.md) |
| SOC 2 (Trust Services Criteria) | Q + S | Change management G5, giám sát G6, bằng chứng audit |
| GDPR | Q + S | Data classification, DPO, privacy impact, residency. `TODO(verify)` khi xử lý dữ liệu người ở EU |

## 2. Văn bản pháp lý Việt Nam (khi dự án/khách hàng tại Việt Nam)

| Văn bản | Đối tượng | Control framework liên quan | Ghi chú |
|---|---|---|---|
| Luật An ninh mạng 2018 | Q + S | Data classification, incident (POL-109), lưu trữ dữ liệu | `TODO(verify)` nghĩa vụ lưu trữ dữ liệu trong nước với dịch vụ AI nước ngoài |
| Luật An toàn thông tin mạng 2015 | Q + S | 27001-tương đương: kiểm soát truy cập, incident, giám sát | `TODO(verify)` |
| Nghị định 85/2016/NĐ-CP (an toàn hệ thống thông tin theo cấp độ) | S (hệ thống khu vực công/quan trọng) | Risk Tier ≥ T3, profile `regulated`, hồ sơ cấp độ ở G0/G5 | `TODO(verify)` văn bản sửa đổi/thay thế hiện hành |
| Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 (hiệu lực 01/01/2026) | Q + S | Data classification D2/D3, DPO, đánh giá tác động xử lý DLCN, chuyển DLCN xuyên biên giới (gồm dùng dịch vụ AI ở nước ngoài — Đ20.1.c), thông báo vi phạm 72h, xử lý DLCN bằng AI (Đ30) | Ma trận 39 điều: [compliance/vn-bvdlcn-2025.md](compliance/vn-bvdlcn-2025.md) (Draft) |
| Nghị định 356/2025/NĐ-CP (hướng dẫn Luật 91/2025; **thay Nghị định 13/2023/NĐ-CP**) | Q + S | Như trên | `TODO(verify)` chưa đối chiếu bản chính thức |
| Luật Công nghiệp công nghệ số (2025) — các quy định về AI | S | CTL-015, risk tiering cho hệ thống AI, minh bạch, giám sát con người | `TODO(verify)` nội dung & hiệu lực |
| Luật/văn bản chuyên ngành về trí tuệ nhân tạo (nếu đã ban hành) | S (và có thể Q) | CTL-015, POL-107 | `TODO(verify)` trạng thái ban hành |

## 3. Ma trận control nội bộ

| Control | Mô tả | Phase | Gate | Evidence | Chủ đề chuẩn liên quan |
|---|---|---|---|---|---|
| CTL-001 | Đăng ký công cụ AI được duyệt | 00 | G0 | [Approved AI Tools Register](../templates/approved-ai-tools-register.template.md) | ISO 42001, 27001 |
| CTL-002 | Đánh giá & gán Risk Tier, chọn profile | 00 | G0 | project-profile.yaml, risk assessment | NIST AI RMF (Map) |
| CTL-003 | Phân loại dữ liệu & kênh AI cho phép | 00–03 | G0,G3 | Data classification record | 27001, GDPR, Luật 91/2025 |
| CTL-004 | Yêu cầu có owner & truy vết | 01 | G1 | [Traceability matrix](../templates/traceability-matrix.template.md) | 12207 |
| CTL-005 | Threat model cho T3+ | 02 | G2 | Threat model | SSDF, OWASP LLM |
| CTL-006 | AI Disclosure + AI Usage Record (POL-104) | 03 | G3 | PR, `docs/ai-usage/`, CI check | ISO 42001 (tài liệu hoá) |
| CTL-007 | Human review theo Tier | 03 | G3 | PR approvals | SSDF, ISO 42001 |
| CTL-008 | SAST, secret scan, license scan | 03–04 | G3,G4 | Scan reports | SSDF, 27001 |
| CTL-009 | Test & eval đạt ngưỡng | 04 | G4 | Test/eval reports | NIST AI RMF (Measure) |
| CTL-010 | Change approval & rollback | 05 | G5 | Release record | SOC 2, 27001 |
| CTL-011 | Giám sát, drift, incident AI | 06 | G6 | Monitoring, incident reports, [metrics](metrics.md) | NIST AI RMF (Manage) |
| CTL-012 | Lưu trữ/huỷ bỏ dữ liệu & quyền | 07 | G7 | Decommission checklist | 27001, GDPR, Luật 91/2025 |
| CTL-013 | Quản lý ngoại lệ có thời hạn | all | all | Waiver records | ISO 42001 |
| CTL-014 | Đào tạo & nhận thức | all | G0 | [Training log](../templates/training-log.template.md) | ISO 42001, 27001 |
| CTL-015 | **Sản phẩm có AI:** phân loại rủi ro hệ thống AI theo luật áp dụng; minh bạch với người dùng (thông báo đang tương tác với AI, nhãn nội dung do AI tạo nếu luật yêu cầu); cơ chế giám sát/can thiệp của con người; ghi log hoạt động | 01–06 | G1,G2,G4,G6 | NFR, thiết kế, eval report, log | EU AI Act, luật AI tại VN, NIST AI RMF |
| CTL-016 | **(Đề xuất ADR-0005)** Danh mục hệ thống AI trong sản phẩm + phân loại rủi ro theo luật áp dụng | 01–06 | G1,G6 | [AI System Inventory](../templates/ai-system-inventory.template.md) | NIST AI RMF GOVERN 1.6, ISO 42001 A.4.2, Luật 91 Đ30.4, EU AI Act Art. 6 |
| CTL-017 | **(Đề xuất ADR-0005)** Đánh giá tác động: hệ thống AI tới con người/xã hội, hồ sơ ĐGTĐ xử lý DLCN và chuyển DLCN xuyên biên giới, FRIA | 00–02, 06 | G0,G2,G6 | [AI Impact Assessment](../templates/ai-impact-assessment.template.md) | ISO 42001 6.1.4/A.5, Luật 91 Đ20–22, EU AI Act Art. 27 |
| CTL-018 | **(Đề xuất ADR-0005)** Data card cho dữ liệu dùng cho AI (huấn luyện, eval, RAG, bộ nhớ agent) | 02–04 | G2,G4 | [AI Data Card](../templates/ai-data-card.template.md) | ISO 42001 A.7, EU AI Act Art. 10, OWASP LLM04 |
| CTL-019 | **(Đề xuất ADR-0005)** Thông báo pháp lý khi có sự cố (cơ quan nhà nước, chủ thể dữ liệu) trong thời hạn luật, do con người gửi | 06 | G6 | [Incident report §6](../templates/incident-report.template.md) | Luật 91 Đ23, EU AI Act Art. 73, ISO 42001 A.8.4 |
| CTL-020 | **(Đề xuất ADR-0007)** Tiếp nhận và xử lý lỗ hổng (VDP, `SECURITY.md`), gồm báo cáo về hành vi AI | 05–06 | G5,G6 | [Security policy](../templates/security-policy.template.md) | SSDF RV.1, RV.2, ISO 27001 |
| CTL-021 | **(Đề xuất ADR-0007)** Cấu hình an toàn mặc định theo stack (`secure_defaults` của adapter) | 02–05 | G2,G5 | Thiết kế, cấu hình production | SSDF PW.6, PW.9, OWASP |

## 4. Việc cần xác nhận
- [ ] Legal xác nhận luật/regulation áp dụng theo thị trường mục tiêu (EU, Việt Nam, khác).
- [ ] Map chi tiết tới điều khoản/Annex: **đã có bản Draft** cho NIST AI RMF, Luật 91/2025, SSDF, OWASP LLM/Agentic, EU AI Act, ISO/IEC 42001 ([compliance/](compliance/README.md)) — chờ Legal xác nhận; ISO/IEC 42001 cần người có bản chuẩn đối chiếu danh mục; còn luật VN khác, GDPR.
- [ ] AI Governance Board quyết định xử lý các khoảng trống GAP-001..019 ([compliance/README §4](compliance/README.md#4-khoảng-trống-gap)).
- [ ] Thời hạn lưu giữ bằng chứng theo luật & hợp đồng (POL-111).
- [ ] Với khu vực công: xác định cấp độ an toàn hệ thống thông tin và yêu cầu kèm theo.
