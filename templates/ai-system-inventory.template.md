# AI System Inventory — <Dự án / Sản phẩm>

- **Owner:** Product Owner · **AI Steward:** · **Cập nhật lần cuối:** · **Soát xét tiếp theo (tối đa 6 tháng, hoặc khi thêm/đổi hệ thống AI):**
- Control: **CTL-016** (đề xuất [ADR-0005](../docs/adr/0005-close-priority-compliance-gaps.md)).
- Bắt buộc khi `contains_ai_component: true`. Liệt kê **mọi** thành phần AI trong sản phẩm, gồm model tự huấn luyện, API model bên thứ ba, RAG, agent và tính năng AI nhúng từ thư viện/SaaS.
- Danh mục này **khác** Approved AI Tools Register: register ghi công cụ AI dùng *để phát triển* (Q); danh mục này ghi hệ thống AI *trong sản phẩm* (S).

## 1. Danh mục

| ID | Tên & mục đích | Model / nhà cung cấp (version; AIT-xxx nếu có) | Owner (người) | Người dùng & người bị ảnh hưởng | Mức dữ liệu (D0–D3) · có DLCN? | Vị trí xử lý | Mức tự động hoá quyết định | Giám sát con người | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|
| AIS-001 | | | | | | | Gợi ý / quyết định có người duyệt / tự động | | Thiết kế / Vận hành / Ngừng |

## 2. Phân loại rủi ro theo luật áp dụng (Legal điền)

| ID | Luật 91/2025 Đ30.4 — mức rủi ro xử lý DLCN bằng AI | EU AI Act — nhóm (cấm / high-risk Annex I/III / minh bạch Art. 50 / tối thiểu) và vai trò (provider/deployer) | Luật/quy định khác | Người phân loại (Legal) · ngày |
|---|---|---|---|---|
| AIS-001 | `TODO(verify)` tiêu chí theo Nghị định 356/2025 | | | |

## 3. Liên kết bằng chứng

| ID | Đánh giá tác động (CTL-017) | Data card (CTL-018) | Threat model | Eval report | Incident liên quan |
|---|---|---|---|---|---|
| AIS-001 | `docs/ai-impact/AIA-<năm>-<số>.md` | `docs/ai-data/DS-<số>.md` | | | |
