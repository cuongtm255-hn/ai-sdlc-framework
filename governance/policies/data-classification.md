# Phân loại dữ liệu & quy tắc với AI

**Mã:** POL-002 · **Owner:** CISO / Data Protection Officer · **Trạng thái:** Draft · **Version:** 0.2.0

| Mức | Mô tả | Ví dụ | Đưa vào AI công cộng (SaaS) | AI doanh nghiệp (có hợp đồng, không train) | AI self-hosted / on-prem |
|-----|-------|-------|:---:|:---:|:---:|
| **D0 Public** | Công khai | Docs công khai, OSS | ✅ | ✅ | ✅ |
| **D1 Internal** | Nội bộ, ảnh hưởng thấp | Source code không nhạy cảm, tài liệu thiết kế nội bộ | ❌ | ✅ | ✅ |
| **D2 Confidential** | Nhạy cảm kinh doanh, PII thường | Dữ liệu khách hàng đã khử định danh, thuật toán lõi | ❌ | ⚠️ cần phê duyệt | ✅ |
| **D3 Restricted** | Quy định chặt, PII nhạy cảm, tài chính, y tế, mật nhà nước | Số thẻ, hồ sơ y tế, dữ liệu mật | ❌ | ❌ | ⚠️ cần phê duyệt + kiểm soát bổ sung |
| **D4 Secrets** | Khoá, token, mật khẩu, chứng chỉ | API key, private key | ❌ | ❌ | ❌ |

## Quy tắc
1. Mức dữ liệu cao nhất xuất hiện trong ngữ cảnh (prompt + file đính kèm + repo được agent đọc) quyết định kênh AI được dùng.
2. **D4 không bao giờ** vào AI; agent bị chặn đọc `.env`, `secrets/`, `*.pem` (xem `.claude/settings.json`).
3. Dữ liệu thật dùng cho test với AI phải được **khử định danh / tổng hợp** trước.
4. Dữ liệu chủ quyền/địa lý (data residency) phải khớp vị trí xử lý của nhà cung cấp AI — `TODO(verify)` với Legal.
5. Dự án khai báo mức dữ liệu tối đa trong `project-profile.yaml`; Risk Tier tối thiểu bị nâng theo mức dữ liệu (xem [risk-tiering.md](risk-tiering.md)).

> Bảng trên là mặc định; tổ chức có thể siết chặt hơn nhưng không nới lỏng nếu không có waiver.
