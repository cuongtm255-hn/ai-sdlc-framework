# Glossary

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.12.0

| Thuật ngữ | Nghĩa |
|---|---|
| **ADR** | Architecture Decision Record — ghi nhận quyết định thiết kế |
| **AIA** | Mã đánh giá tác động (AI impact assessment, CTL-017): `AIA-<năm>-<số>` |
| **AI Disclosure** | Khai báo trong PR/tài liệu về việc có dùng AI hay không (POL-104) |
| **AIS** | Mã hệ thống AI trong sản phẩm trong AI System Inventory (CTL-016): `AIS-<số>` |
| **AI Steward** | Người vận hành framework tại một dự án |
| **AI Usage Record (AUR)** | Bản ghi việc dùng AI đáng kể: ai, công cụ, mục đích, cách xác minh. Mã `AUR-<năm>-<số>` |
| **Audit log** | Bản ghi tự động hoạt động của agent (`.ai-audit/*.jsonl`), đã che secret; tóm tắt bằng `audit-summary.sh` |
| **Assumption** | Giả định chưa được xác nhận, đánh dấu `ASSUMPTION:` để con người xác nhận |
| **Autonomy Level (A0–A4)** | Mức tự chủ được cấp cho AI agent |
| **CAB** | Change Advisory Board — hội đồng phê duyệt thay đổi |
| **Canary** | Chuỗi đánh dấu đặt trong ngữ cảnh bí mật; xuất hiện trong câu trả lời nghĩa là đã rò rỉ (eval prompt injection) |
| **Contract version** | Phiên bản hợp đồng adapter/domain pack (`contract_version`, hiện là 1 — ADR-0006); đổi là breaking |
| **Control (CTL)** | Biện pháp kiểm soát có ID, truy vết tới gate và bằng chứng |
| **DAST** | Dynamic Application Security Testing — kiểm thử bảo mật khi ứng dụng chạy |
| **Data class (D0–D4)** | Mức phân loại dữ liệu |
| **Data card (DS)** | Mô tả một tập dữ liệu dùng cho AI — nguồn, cơ sở pháp lý, chất lượng, nguồn gốc (CTL-018): `DS-<số>` |
| **DLP** | Data Loss Prevention — ngăn rò rỉ dữ liệu |
| **DORA metrics** | 4 chỉ số delivery: deployment frequency, lead time, change failure rate, MTTR |
| **Drift** | Thay đổi hành vi/chất lượng của model theo thời gian hoặc khi đổi version |
| **Đáng kể (significant)** | Mức đóng góp của AI kích hoạt yêu cầu AUR — định nghĩa ở POL-104 §3 |
| **Eval** | Bài đánh giá có ngưỡng đạt cho output của AI |
| **Evidence** | Bằng chứng tuân thủ truy vết được |
| **FRIA** | Fundamental Rights Impact Assessment — đánh giá tác động tới quyền cơ bản mà một số deployer hệ thống AI rủi ro cao phải làm theo EU AI Act Art. 27 (GAP-017) |
| **Framework root** | Nơi chứa framework: `.ai-sdlc/` ở dự án đích, thư mục gốc ở repo framework |
| **GAP** | Khoảng trống tuân thủ: điều khoản chưa có control đáp ứng (`GAP-NNN`, governance/compliance/README §4) |
| **Gate (G0–G7)** | Cổng chất lượng có người duyệt giữa các giai đoạn |
| **GPAI** | General-Purpose AI model — mô hình AI đa dụng theo EU AI Act (Chương V); nghĩa vụ thuộc provider của mô hình |
| **Hallucination** | AI tạo ra thông tin sai nhưng trông hợp lý (API, thư viện, điều khoản không tồn tại) |
| **Human-in-the-loop** | Con người duyệt/can thiệp trước khi output AI có hiệu lực |
| **Kill-switch** | Cơ chế để con người dừng agent ngay lập tức |
| **Mutation score** | Tỷ lệ lỗi cài vào code bị bộ test phát hiện; đo test có thực sự bắt lỗi |
| **Pilot (PLT)** | Chạy thử framework trên dự án thật trước v1.0; báo cáo `PLT-<năm>-<số>` ([adoption/pilot](../adoption/pilot/README.md)) |
| **Policy (POL)** | Chính sách có ID |
| **Policy engine** | Công cụ thi hành Policy Rules (RULE-xxx) bằng máy: OPA/Conftest với luật Rego, fallback bash (POL-007, ADR-0004) |
| **PRD** | Product Requirements Document |
| **Profile (lite/standard/regulated)** | Mức áp dụng framework theo quy mô & rủi ro (POL-005) |
| **Prompt injection** | Nội dung bên thứ ba chứa chỉ thị nhằm điều khiển AI làm việc ngoài ý người dùng |
| **REV** | Biên bản Legal/Compliance xác nhận ma trận tuân thủ (`REV-YYYY-NNN`) |
| **PRM** | Mã prompt trong thư viện prompt: `PRM-<phase>-<slug>` |
| **REQ** | Mã yêu cầu: `REQ-<số>` |
| **Risk Tier (T1–T4)** | Hạng rủi ro của việc dùng AI cho một tác vụ |
| **RSK** | Mã rủi ro trong risk register |
| **S (Sign-off)** | Vai trò đồng duyệt gate trong RACI |
| **Provenance (artifact attestation)** | Bằng chứng đã ký (in-toto/SLSA, chứng chỉ Sigstore) rằng một file được build bởi workflow nào, từ repo/commit nào; xác minh bằng `gh attestation verify` |
| **SAST** | Static Application Security Testing — phân tích mã nguồn tĩnh |
| **SBOM** | Software Bill of Materials |
| **SCA** | Software Composition Analysis — quét dependency, lỗ hổng, license |
| **SoA** | Statement of Applicability — tuyên bố áp dụng control Annex A theo ISO/IEC 42001 (6.1.3); ma trận `iso-iec-42001.md` là khung soạn, chưa phải SoA chính thức |
| **SSDF** | Secure Software Development Framework — NIST SP 800-218 (PO, PS, PW, RV) |
| **SoD** | Segregation of Duties — tách biệt nhiệm vụ |
| **VDP** | Vulnerability Disclosure Policy — chính sách tiếp nhận và công bố lỗ hổng (`SECURITY.md`, CTL-020) |
| **Waiver (WVR)** | Ngoại lệ có thời hạn, có người duyệt & biện pháp bù trừ |
