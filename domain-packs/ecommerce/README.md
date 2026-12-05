# Domain Pack: E-commerce

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Sàn: profile `standard`, project Tier ≥ T2, giả định dữ liệu D2 ([pack.yaml](pack.yaml)). Ưu tiên: **delivery nhanh nhưng an toàn** — tăng tốc bằng tự động hoá và giảm bán kính ảnh hưởng, **không** bằng bỏ gate.

## Control bổ sung

| ID | Control | Gate |
|---|---|---|
| DP-ECM-001 | Thay đổi T1/T2 đi "đường nhanh": PR nhỏ, CI đầy đủ, 1 reviewer, merge trong ngày | G3 |
| DP-ECM-002 | Release qua **feature flag** và/hoặc canary; rollback trong vài phút (đo MTTR) | G5 |
| DP-ECM-003 | Checkout, thanh toán, khuyến mãi/giá, tồn kho là vùng **T3** (sai sót = mất tiền trực tiếp) | G2, G3 |
| DP-ECM-004 | Không tự lưu/xử lý dữ liệu thẻ; dùng cổng thanh toán để giữ phạm vi PCI tối thiểu | G2 |
| DP-ECM-005 | Tính năng AI hướng khách hàng (gợi ý, chatbot, mô tả sản phẩm sinh tự động): eval prompt injection, nội dung sai/độc hại; ghi rõ nội dung do AI tạo nếu luật yêu cầu | G4, G6 |
| DP-ECM-006 | Load test trước sự kiện cao điểm (sale) | G4 |

## Rủi ro bổ sung
- Lỗi giá/khuyến mãi do code AI sinh lan nhanh khi release liên tục
- Chatbot bị prompt injection lộ dữ liệu đơn hàng/khách hàng
- Đánh đổi chất lượng lấy tốc độ (theo dõi change failure rate, rework)

## Văn bản tham chiếu (`TODO(verify)` với Legal)
- PCI DSS (giới hạn phạm vi qua cổng thanh toán)
- Quy định về thương mại điện tử và bảo vệ quyền lợi người tiêu dùng tại thị trường mục tiêu
- Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (thay Nghị định 13/2023/NĐ-CP từ 01/01/2026) — xem [ma trận điều khoản](../../governance/compliance/vn-bvdlcn-2025.md)
