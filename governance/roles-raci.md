# Vai trò & RACI

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0
Vai trò là *chức danh chức năng*; một người có thể kiêm nhiều vai trò nếu không vi phạm tách biệt nhiệm vụ (người tạo ≠ người duyệt).

## 1. Vai trò

| Vai trò | Trách nhiệm chính |
|---|---|
| **Executive Sponsor** | Chấp nhận rủi ro còn lại, cấp nguồn lực, duyệt G0/G7 |
| **AI Governance Board** | Sở hữu policy, danh mục công cụ AI, xử lý waiver |
| **Compliance / Legal** | Xác nhận ánh xạ chuẩn & luật, đồng duyệt G0/G7 |
| **CISO / Security** | Threat model, kiểm soát dữ liệu, đồng duyệt G2, duyệt T3/T4, incident |
| **Data Protection Officer** | Phân loại dữ liệu, privacy impact |
| **Product Owner** | Yêu cầu, ưu tiên, nghiệm thu, duyệt G1 |
| **Business Analyst** | Phân tích yêu cầu, truy vết, đồng duyệt G1 |
| **Architect** | Kiến trúc, ADR, threat model cùng Security, duyệt G2 |
| **Tech Lead** | Duyệt code/PR, duyệt G3 |
| **Developer / Engineer** | Triển khai, **chịu trách nhiệm output AI mình đưa vào** |
| **QA Lead** | Chiến lược test/eval, duyệt G4 |
| **Release Manager** | Điều phối & duyệt phát hành (G5), chủ trì CAB cho T3+ |
| **DevOps/SRE Lead** | Pipeline, triển khai, giám sát, incident vận hành, duyệt G6 |
| **AI Steward** (mỗi dự án) | Vận hành framework tại dự án: profile, usage record, metrics |
| **Auditor (nội bộ/độc lập)** | Kiểm tra tuân thủ, không tham gia delivery |

## 2. RACI theo giai đoạn
R = Responsible · **A = Accountable (người duyệt chính, đúng một)** · **S = Sign-off (đồng duyệt gate)** · C = Consulted · I = Informed
Người duyệt một gate = A + các S trên cùng dòng.

| Hoạt động | Sponsor | Gov. Board | Compliance | Security | PO | BA | Architect | Tech Lead | Dev | QA Lead | Release Mgr | DevOps/SRE | AI Steward |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G0 Initiation & Risk Tier | A | C | S | C | R | I | C | C | I | I | I | I | R |
| G1 Requirements | I | I | C | C | A | S | C | C | I | C | I | I | R |
| G2 Design & Threat model | I | I | C | S | C | C | A | C | I | C | I | C | I |
| G3 Implementation & Review | I | I | I | C | I | I | C | A | R | C | I | I | R |
| G4 Verification | I | I | I | C | C | C | I | C | C | A | I | I | I |
| G5 Release | I | I | C | C | C | I | I | C | I | C | A | R | I |
| G6 Operations & Monitoring | I | I | I | C | I | I | I | C | C | I | I | A | R |
| G7 Retirement | A | C | S | C | R | I | I | I | I | I | I | R | R |
| Quản lý waiver | I | A | C | C | C | I | I | I | I | I | I | I | R |
| Audit tuân thủ | I | C | A | C | I | I | I | I | I | I | I | I | R |

Bổ sung theo Tier: **T3+** → Security là S ở G3; Release Manager triệu tập **CAB** ở G5. **T4** → Sponsor là S ở G5.

## 3. Tách biệt nhiệm vụ (SoD)
- Người tạo (kể cả khi nhờ AI) **không** được là người duyệt duy nhất của chính artifact đó.
- Auditor độc lập với đội delivery.
- **AI không giữ vai trò nào trong bảng RACI.**
