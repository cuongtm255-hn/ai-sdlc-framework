# Domain Pack: Enterprise / Tích hợp hệ thống cũ

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Sàn: profile `standard`, project Tier ≥ T2 ([pack.yaml](pack.yaml)). Ưu tiên: **không phá vỡ hệ thống đang chạy**, bảo toàn tri thức ngầm.

## Control bổ sung

| ID | Control | Gate |
|---|---|---|
| DP-ENT-001 | **Characterization tests** cho vùng bị ảnh hưởng trước khi AI sửa/refactor code cũ | G3 |
| DP-ENT-002 | Hợp đồng tích hợp (API, file, queue, DB dùng chung) được ghi lại và có contract test; thay đổi hợp đồng là **T3** | G2, G4 |
| DP-ENT-003 | Hiện đại hoá theo strangler fig, mỗi bước có rollback; không "big bang" rewrite do AI sinh | G2, G5 |
| DP-ENT-004 | Dùng AI ở mức A1 để tài liệu hoá hệ thống cũ (luồng nghiệp vụ, phụ thuộc); tài liệu được chủ hệ thống xác nhận | G1, G2 |
| DP-ENT-005 | Kiểm kê hệ thống phụ thuộc và chủ sở hữu trước khi thay đổi (impact analysis) | G2 |
| DP-ENT-006 | Hệ thống cũ có thể chứa secret hard-code: chạy secret scan toàn bộ lịch sử trước khi cho agent đọc repo | G0 |

## Rủi ro bổ sung
- AI "sửa" hành vi cũ mà hệ thống khác đang dựa vào
- Tri thức ngầm bị mất khi refactor; tài liệu AI sinh ra sai nhưng không ai kiểm chứng
- Secret/credential cũ lộ qua ngữ cảnh agent

## Văn bản tham chiếu
Theo ngành của doanh nghiệp; kết hợp thêm pack ngành nếu có (vd. banking) bằng cách áp dụng pack có sàn cao hơn làm pack chính và ghi control bổ sung của pack còn lại vào `framework.customizations`.
