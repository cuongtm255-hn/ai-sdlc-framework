# ADR-0007: Đóng các khoảng trống bảo mật kỹ thuật (GAP-010, 011, 012, 014, 019)

- **Trạng thái:** Proposed
- **Ngày:** 2026-12-05
- **Người quyết định:** AI Governance Board (chờ duyệt) · Security Champion
- **AI có tham gia soạn?** Có (Claude Code soạn nháp ADR, template, nội dung adapter; con người review trước khi chấp nhận)

## Bối cảnh
Ma trận NIST SSDF và OWASP LLM/Agentic (v0.8) chỉ ra 5 khoảng trống mang tính kỹ thuật, không phụ thuộc ý kiến pháp lý:

| GAP | Thiếu | Nguồn |
|---|---|---|
| GAP-010 | Chính sách tiếp nhận và công bố lỗ hổng (VDP) | SSDF RV.1.1, RV.1.3 |
| GAP-011 | Toàn vẹn bản phát hành: checksum/ký số, lưu trữ, provenance | SSDF PS.2.1, PS.3.1, PS.3.2 |
| GAP-012 | Cấu hình an toàn mặc định và cấu hình build an toàn | SSDF PW.6, PW.9 |
| GAP-014 | Mối đe doạ của RAG/vector store | OWASP LLM08 |
| GAP-019 | Danh tính và quyền riêng của agent | OWASP ASI03, ASI07 |

Framework đã tự áp dụng một phần GAP-011 cho chính mình từ v0.11.0: tag annotated, GitHub Release kèm `SHA256SUMS` và SBOM (`automation/release.py`).

## Phương án
Giống ADR-0005: (A) ghi nhận ngoài phạm vi · (B) bắt buộc ngay · **(C) thêm control, template, nội dung adapter; tiêu chí gate gắn nhãn "[Đề xuất ADR-0007]" — khuyến nghị cho tới khi Board duyệt.**

## Quyết định (đề xuất)
Chọn **C**:

| GAP | Thay đổi | Nơi |
|---|---|---|
| GAP-010 | **CTL-020** — VDP: `SECURITY.md` của dự án (kênh báo cáo, thời hạn phản hồi, phối hợp công bố, nhận cả báo cáo về hành vi AI như prompt injection); quy trình phân loại → incident/waiver | [security-policy template](../../templates/security-policy.template.md); G5, G6 |
| GAP-011 | Mở rộng **CTL-010**: bản phát hành có checksum hoặc chữ ký, SBOM, được lưu trữ; khoá ký không nằm trong repo | Khoá tuỳ chọn `release_integrity` trong adapter.yaml; G5 |
| GAP-012 | **CTL-021** — cấu hình an toàn mặc định theo stack, kiểm tra ở review thiết kế và trước release | Khoá tuỳ chọn `secure_defaults` trong adapter.yaml; G2, G5 |
| GAP-014 | Mở rộng **CTL-005**: threat model thêm TM-006 (RAG/vector store) và TM-007 (đầu độc bộ nhớ/ngữ cảnh agent) | [threat-model template](../../templates/threat-model.template.md); G2 |
| GAP-019 | Mở rộng **POL-006** (Agent Contract §6): danh tính riêng cho agent chạy ngoài máy người dùng, token ngắn hạn tối thiểu quyền, danh sách MCP server/plugin được duyệt, output giữa agent là dữ liệu chưa tin cậy | [agent-contract](../../governance/policies/agent-contract.md); G0 |

`release_integrity` và `secure_defaults` là **khoá tuỳ chọn** của hợp đồng adapter v1 (ADR-0006 §1), nên không đổi `contract_version`. Adapter đổi nội dung thì tăng version lên 0.3.0.

## Hệ quả
- Không hạ kiểm soát nào. Khi Board duyệt, đây là thay đổi **thêm yêu cầu**:
  - VDP chỉ áp dụng cho sản phẩm phát hành ra ngoài tổ chức.
  - TM-006/TM-007 chỉ áp dụng khi dùng RAG hoặc agent có bộ nhớ lâu dài.
  - Danh tính agent chỉ áp dụng khi agent chạy trên CI hoặc môi trường từ xa.
- Nội dung `secure_defaults` và `release_integrity` là **gợi ý theo stack**. Dự án được thay bằng biện pháp tương đương (ghi vào `framework.customizations`), như quy tắc 2 của adapters.
- Khi Board chấp nhận:
  1. Đổi trạng thái ADR → Accepted.
  2. Bỏ nhãn đề xuất ở quality-gates.
  3. Cập nhật các dòng ma trận SSDF/OWASP liên quan.
- Thời hạn phản hồi trong template VDP là giá trị khởi điểm do tổ chức hiệu chỉnh, không phải chuẩn bắt buộc.
