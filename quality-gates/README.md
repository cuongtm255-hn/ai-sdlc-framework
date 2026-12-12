# Quality Gates G0–G7

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.11.0

**Nguyên tắc:** gate là điểm kiểm soát có **người duyệt là con người** (có tên, ngày). Không qua gate → không chuyển giai đoạn. Người duyệt khớp cột A + S trong [RACI](../governance/roles-raci.md). Kết quả ghi bằng [gate-record](../templates/gate-record.template.md) tại `docs/gates/` của dự án.
Kiểm tra nhanh bằng slash command `/gate-check <Gx>`. Dự án profile `lite` được gộp một số gate — xem [tailoring.md](../governance/policies/tailoring.md).

Quy ước: ✔ bắt buộc mọi Tier · **T2+/T3+/T4** = bắt buộc từ Tier đó trở lên.

> Tiêu chí gắn **[Đề xuất ADR-0005]** hoặc **[Đề xuất ADR-0007]** là **khuyến nghị** cho tới khi AI Governance Board duyệt ADR tương ứng ([ADR-0005](../docs/adr/0005-close-priority-compliance-gaps.md), [ADR-0007](../docs/adr/0007-close-technical-security-gaps.md)); sau đó trở thành bắt buộc. Người duyệt gate ghi rõ trong gate record tiêu chí nào đã áp dụng.

## G0 — Initiation
Người duyệt: Executive Sponsor (A) + Compliance (S)
- ✔ `project-profile.yaml` hoàn chỉnh (Risk Tier, profile, mức dữ liệu cao nhất, chuẩn áp dụng)
- ✔ Công cụ AI nằm trong [danh mục được duyệt](../templates/approved-ai-tools-register.template.md)
- ✔ AI Steward & owners được chỉ định
- ✔ Risk register & evidence index khởi tạo
- ✔ Nhân sự đã đào tạo ([training log](../templates/training-log.template.md), CTL-014)
- ✔ `validate-framework.sh --project` pass
- **T3+:** risk assessment được Security ký duyệt
- **[Đề xuất ADR-0005]** Công cụ AI có thể nhận DLCN và xử lý ngoài Việt Nam: đã lập hồ sơ ĐGTĐ chuyển DLCN xuyên biên giới (CTL-017 §6) và theo dõi hạn gửi 60 ngày — hoặc giới hạn công cụ ở mức dữ liệu ≤ D1
- **[Đề xuất ADR-0005]** Công cụ AI dùng trong dự án có kế hoạch thoát và trần chi phí/quota trong Approved AI Tools Register (CTL-001)
- **[Đề xuất ADR-0007]** Agent chạy trên CI/môi trường từ xa dùng danh tính riêng và token ngắn hạn, tối thiểu quyền; MCP server/plugin bên thứ ba có trong register ([Agent Contract §4](../governance/policies/agent-contract.md))

## G1 — Requirements
Người duyệt: Product Owner (A) + BA (S)
- ✔ Mỗi yêu cầu có ID, owner, acceptance criteria kiểm chứng được
- ✔ Giả định do AI sinh đã được đánh dấu và xác nhận
- ✔ NFR về bảo mật/privacy/giám sát con người đã nêu
- ✔ [Traceability matrix](../templates/traceability-matrix.template.md) khởi tạo
- **[Đề xuất ADR-0005]** **Có thành phần AI:** mọi hệ thống AI có trong [AI System Inventory](../templates/ai-system-inventory.template.md) (CTL-016), Legal đã phân loại rủi ro; có NFR giới hạn tiêu thụ (rate limit, quota, trần chi phí)

## G2 — Design
Người duyệt: Architect (A) + Security (S)
- ✔ ADR cho quyết định quan trọng
- ✔ Luồng dữ liệu tới AI được vẽ & khớp data classification
- **T3+:** threat model (có mối đe doạ LLM) được duyệt
- ✔ Dependency/thư viện đã xác minh tồn tại & license phù hợp
- **[Đề xuất ADR-0005]** **Có thành phần AI tác động tới con người, hoặc xử lý DLCN:** [đánh giá tác động](../templates/ai-impact-assessment.template.md) (CTL-017) được phê duyệt; hồ sơ DLCN có hạn gửi 60 ngày được theo dõi
- **[Đề xuất ADR-0007]** Áp dụng `secure_defaults` của adapter (hoặc biện pháp tương đương ghi trong `framework.customizations`) (CTL-021)
- **[Đề xuất ADR-0007]** **Dùng RAG hoặc agent có bộ nhớ lâu dài:** threat model có TM-006/TM-007 kèm biện pháp
- **[Đề xuất ADR-0005]** **Dùng dữ liệu cho AI (huấn luyện, eval, RAG, bộ nhớ agent):** mỗi tập dữ liệu có [data card](../templates/ai-data-card.template.md) được duyệt (CTL-018)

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
- **[Đề xuất ADR-0007]** Artifact phát hành có checksum hoặc chữ ký, kèm SBOM, được lưu trữ theo version; khoá ký không nằm trong repo (`release_integrity` của adapter, CTL-010)
- **[Đề xuất ADR-0007]** Cấu hình production khớp `secure_defaults` đã duyệt ở G2 (CTL-021)
- **[Đề xuất ADR-0007]** **Sản phẩm phát hành ra ngoài tổ chức:** có `SECURITY.md` theo [security-policy](../templates/security-policy.template.md) (CTL-020)

## G6 — Operations
Người duyệt: DevOps/SRE Lead (A) — định kỳ mỗi quý (profile `lite`: 6 tháng)
- ✔ Giám sát/alert hoạt động; incident được xử lý đúng SLA
- ✔ Sự cố AI đã báo trong 24h và có postmortem
- **[Đề xuất ADR-0005]** Sự cố có DLCN hoặc hệ thống AI thuộc phạm vi luật: Legal đã đánh giá và thông báo pháp lý đúng hạn (CTL-019, incident report §6)
- **[Đề xuất ADR-0007]** Báo cáo lỗ hổng từ bên ngoài được xác nhận và xử lý theo thời hạn trong `SECURITY.md` (CTL-020)
- **[Đề xuất ADR-0005]** AI System Inventory và đánh giá tác động được rà soát (tối đa 6 tháng, hoặc khi có thay đổi)
- ✔ Risk register soát xét; waiver không quá hạn
- ✔ [Metrics](../governance/metrics.md) được thu thập và review
- **Có thành phần AI:** drift/chất lượng trong ngưỡng

## G7 — Retirement
Người duyệt: Executive Sponsor (A) + Compliance (S)
- ✔ Credential/quyền của người & agent đã thu hồi
- ✔ Dữ liệu xử lý theo retention (kể cả dữ liệu tại dịch vụ AI)
- ✔ Evidence được lưu trữ; bài học gửi AI Governance Board
