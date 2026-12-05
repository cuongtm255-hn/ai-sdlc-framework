# Quality Gates G0–G7

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.3.0

**Nguyên tắc:** gate là điểm kiểm soát có **người duyệt là con người** (có tên, ngày). Không qua gate → không chuyển giai đoạn. Người duyệt khớp cột A + S trong [RACI](../governance/roles-raci.md). Kết quả ghi bằng [gate-record](../templates/gate-record.template.md) tại `docs/gates/` của dự án.
Kiểm tra nhanh bằng slash command `/gate-check <Gx>`. Dự án profile `lite` được gộp một số gate — xem [tailoring.md](../governance/policies/tailoring.md).

Quy ước: ✔ bắt buộc mọi Tier · **T2+/T3+/T4** = bắt buộc từ Tier đó trở lên.

## G0 — Initiation
Người duyệt: Executive Sponsor (A) + Compliance (S)
- ✔ `project-profile.yaml` hoàn chỉnh (Risk Tier, profile, mức dữ liệu cao nhất, chuẩn áp dụng)
- ✔ Công cụ AI nằm trong [danh mục được duyệt](../templates/approved-ai-tools-register.template.md)
- ✔ AI Steward & owners được chỉ định
- ✔ Risk register & evidence index khởi tạo
- ✔ Nhân sự đã đào tạo ([training log](../templates/training-log.template.md), CTL-014)
- ✔ `validate-framework.sh --project` pass
- **T3+:** risk assessment được Security ký duyệt

## G1 — Requirements
Người duyệt: Product Owner (A) + BA (S)
- ✔ Mỗi yêu cầu có ID, owner, acceptance criteria kiểm chứng được
- ✔ Giả định do AI sinh đã được đánh dấu và xác nhận
- ✔ NFR về bảo mật/privacy/giám sát con người đã nêu
- ✔ [Traceability matrix](../templates/traceability-matrix.template.md) khởi tạo

## G2 — Design
Người duyệt: Architect (A) + Security (S)
- ✔ ADR cho quyết định quan trọng
- ✔ Luồng dữ liệu tới AI được vẽ & khớp data classification
- **T3+:** threat model (có mối đe doạ LLM) được duyệt
- ✔ Dependency/thư viện đã xác minh tồn tại & license phù hợp

## G3 — Implementation
Người duyệt: Tech Lead (A); **T3+** thêm Security (S)
- ✔ CI `check-pr-disclosure.sh` pass; AI Usage Record theo bảng POL-104 §3
- ✔ Review của con người theo Tier:

  | Tier | Yêu cầu review |
  |---|---|
  | T1 | 1 reviewer |
  | T2 | 1 reviewer + test tự động pass |
  | T3 | 2 reviewer, trong đó 1 Security |
  | T4 | AI chỉ A1 (advisory) — con người viết thay đổi; 2 reviewer gồm Security + phê duyệt CAB; kiểm toán độc lập trước release |

- ✔ Secret scan sạch; lint pass
- **T2+:** SAST không có lỗi High/Critical chưa xử lý; license/SCA scan
- ✔ Người merge hiểu & giải thích được code

## G4 — Verification
Người duyệt: QA Lead (A)
- ✔ Test đạt ngưỡng đã định trong test plan; không còn defect Critical/High mở
- ✔ Acceptance criteria được kiểm chứng (traceability cập nhật)
- **T2+:** DAST/kiểm thử bảo mật cơ bản
- **Có thành phần AI:** eval accuracy/safety/bias đạt ngưỡng; `prompt-injection` = 100%; regression khi đổi model/prompt
- **T2+, test do AI sinh đáng kể:** mutation score đạt ngưỡng của test plan (`evals/test-effectiveness` hoặc công cụ của stack)
- ✔ UAT bởi con người

## G5 — Release
Người duyệt: Release Manager (A); **T3+** qua CAB; **T4** thêm Executive Sponsor (S)
- ✔ G1–G4 đã qua; evidence đầy đủ trong index
- ✔ Rollback plan đã kiểm tra
- ✔ Release notes kèm disclosure AI; SBOM
- ✔ Người kích hoạt triển khai là con người

## G6 — Operations
Người duyệt: DevOps/SRE Lead (A) — định kỳ mỗi quý (profile `lite`: 6 tháng)
- ✔ Giám sát/alert hoạt động; incident được xử lý đúng SLA
- ✔ Sự cố AI đã báo trong 24h và có postmortem
- ✔ Risk register soát xét; waiver không quá hạn
- ✔ [Metrics](../governance/metrics.md) được thu thập và review
- **Có thành phần AI:** drift/chất lượng trong ngưỡng

## G7 — Retirement
Người duyệt: Executive Sponsor (A) + Compliance (S)
- ✔ Credential/quyền của người & agent đã thu hồi
- ✔ Dữ liệu xử lý theo retention (kể cả dữ liệu tại dịch vụ AI)
- ✔ Evidence được lưu trữ; bài học gửi AI Governance Board
