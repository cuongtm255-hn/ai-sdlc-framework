# Domain Pack: Banking / Tài chính

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Sàn: profile `regulated`, project Tier ≥ T3, giả định có dữ liệu D3 ([pack.yaml](pack.yaml)). Ưu tiên: **an toàn & tuân thủ** hơn tốc độ.

## Control bổ sung

| ID | Control | Gate |
|---|---|---|
| DP-BNK-001 | Chỉ dùng công cụ AI kênh enterprise có DPA hoặc self-hosted; xác nhận vị trí xử lý dữ liệu với Legal | G0 |
| DP-BNK-002 | Không đưa dữ liệu khách hàng thật (kể cả đã che một phần) vào AI; dùng dữ liệu tổng hợp | G0, G3 |
| DP-BNK-003 | Logic tính toán tiền (lãi, phí, tỷ giá, làm tròn) là **T4**: AI chỉ A1, con người viết; test dựa trên bảng giá trị do nghiệp vụ cung cấp | G3, G4 |
| DP-BNK-004 | Mô hình AI dùng cho quyết định tín dụng/chống gian lận trong sản phẩm: giải thích được, kiểm tra thiên lệch, có kênh con người xem xét lại | G2, G4, G6 |
| DP-BNK-005 | Tách biệt nhiệm vụ nghiêm ngặt: người viết ≠ người duyệt ≠ người triển khai | G3, G5 |
| DP-BNK-006 | Phạm vi dữ liệu thẻ (nếu có): áp dụng yêu cầu PCI DSS cho môi trường phát triển và CI | G2, G5 |
| DP-BNK-007 | Kiểm toán độc lập trước release lớn; lưu bằng chứng theo thời hạn của cơ quan quản lý | G5, G7 |

## Rủi ro bổ sung (thêm vào risk register)
- Sai lệch làm tròn/tính toán do code AI sinh → thiệt hại tài chính
- Rò rỉ dữ liệu khách hàng qua prompt/log của dịch vụ AI
- Quyết định tự động thiên lệch đối với nhóm khách hàng

## Văn bản tham chiếu (`TODO(verify)` với Legal)
- PCI DSS (nếu xử lý dữ liệu thẻ)
- Quy định của Ngân hàng Nhà nước Việt Nam về an toàn hệ thống thông tin trong hoạt động ngân hàng (vd. Thông tư 09/2020/TT-NHNN và văn bản sửa đổi)
- Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (thay Nghị định 13/2023/NĐ-CP từ 01/01/2026) — xem [ma trận điều khoản](../../governance/compliance/vn-bvdlcn-2025.md)
