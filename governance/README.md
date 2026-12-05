# Governance (L1)

**Mục đích:** thiết lập chính sách, vai trò, phân loại rủi ro và ánh xạ tuân thủ cho việc dùng AI trong SDLC.
**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

| Tài liệu | Nội dung |
|---|---|
| [policies/ai-policy.md](policies/ai-policy.md) | Chính sách sử dụng AI trong SDLC (POL-001…) |
| [policies/data-classification.md](policies/data-classification.md) | Phân loại dữ liệu & quy tắc đưa vào AI |
| [policies/risk-tiering.md](policies/risk-tiering.md) | Risk Tier T1–T4 và kiểm soát tương ứng |
| [policies/autonomy-levels.md](policies/autonomy-levels.md) | Mức tự chủ của agent A0–A4 |
| [policies/tailoring.md](policies/tailoring.md) | Profile áp dụng lite / standard / regulated |
| [metrics.md](metrics.md) | Bộ chỉ số đo lường việc áp dụng AI |
| [roles-raci.md](roles-raci.md) | Vai trò & ma trận RACI |
| [risk-register.md](risk-register.md) | Sổ đăng ký rủi ro AI mẫu |
| [compliance-mapping.md](compliance-mapping.md) | Ánh xạ chuẩn/regulation → control |
| [exceptions/README.md](exceptions/README.md) | Quy trình ngoại lệ (waiver) |
| [audit/README.md](audit/README.md) | Bằng chứng & hướng dẫn audit |

## Nguyên tắc áp dụng cho dự án đích
- Dự án **kế thừa** toàn bộ policy; chỉ được **siết chặt thêm**, không được nới lỏng trừ khi có waiver được duyệt.
- Mỗi dự án có một `project-profile.yaml` xác định Risk Tier, profile, phân loại dữ liệu, chuẩn áp dụng.
- Waiver của dự án lưu tại `docs/waivers/` của dự án; thư mục `exceptions/` ở đây chỉ chứa quy trình.
