# Risk Tiering — phân hạng rủi ro khi dùng AI

**Mã:** POL-003 · **Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Risk Tier áp dụng cho **từng tác vụ/artifact** (không chỉ cho cả dự án). Tier của tác vụ = max(Tier theo loại việc, Tier theo mức dữ liệu).

## 1. Định nghĩa

| Tier | Tiêu chí | Ví dụ | Kiểm soát tối thiểu | Autonomy tối đa |
|------|----------|-------|---------------------|-----------------|
| **T1 Low** | Hậu quả lỗi thấp, dễ phát hiện/hoàn tác; dữ liệu ≤ D1 | Tài liệu, comment, boilerplate, refactor non-prod, brainstorm | 1 peer review; lint | A3 |
| **T2 Medium** | Ảnh hưởng chức năng nhưng có test bao phủ; dữ liệu ≤ D2 | Business logic, unit/integration test, API không nhạy cảm | Peer review + test tự động + SAST + secret scan + license/SCA + DAST cơ bản (G4) + AI disclosure | A3 |
| **T3 High** | Ảnh hưởng bảo mật, tiền, dữ liệu cá nhân, hạ tầng | Auth/AuthZ, thanh toán, xử lý PII, IaC, DB migration, crypto, CI/CD pipeline | 2 reviewer (≥1 Security) + threat model + test mở rộng + approval của Tech Lead | A2 |
| **T4 Critical** | Quyết định tự động có hiệu lực pháp lý/an toàn đối với con người (đặc biệt khi dựa trên dữ liệu D3); thao tác trực tiếp trên production | Hệ thống y tế/an toàn, chấm điểm tín dụng, thay đổi production trực tiếp | AI chỉ **advisory (A1)**; con người tự quyết & thực thi; CAB; kiểm toán độc lập | A1 |

## 2. Quy tắc nâng hạng
- Dữ liệu D2 → tối thiểu T2; D3 → tối thiểu T3; D3 được dùng cho quyết định tự động ảnh hưởng con người → T4. (Mức dữ liệu chỉ đặt **sàn**; T4 được xác định bởi tính chất quyết định/thao tác, không chỉ bởi dữ liệu.)
- Thao tác trực tiếp trên production → T4.
- Chạm một trong: authentication, authorization, mã hoá, thanh toán, quyền admin → tối thiểu T3.
- Không chắc chắn → **chọn Tier cao hơn** và hỏi Security/Compliance.

## 3. Lưu ý với hệ thống AI do dự án xây dựng
Nếu sản phẩm *chứa* thành phần AI (không chỉ dùng AI để phát triển), cần phân loại thêm theo regulation áp dụng (ví dụ nhóm rủi ro của EU AI Act — `TODO(verify)` với Legal) và bổ sung `evals/` + giám sát drift tại giai đoạn 06.

## 4. Ghi nhận
Tier và lý do ghi trong: `project-profile.yaml` (mức dự án), AI Usage Record / PR (mức tác vụ).
