# Threat Model — <Hệ thống/Thành phần>

- **Owner:** · **Reviewer (Security):** · **Ngày:** · **Risk Tier:** 

## 1. Phạm vi & tài sản
## 2. Sơ đồ luồng dữ liệu (DFD) & ranh giới tin cậy
<!-- Đánh dấu nơi dữ liệu đi vào/ra dịch vụ AI và mức dữ liệu (D0–D4) -->

## 3. Mối đe doạ (STRIDE + đặc thù LLM)
| ID | Mối đe doạ | Loại | Tài sản | Khả năng | Tác động | Biện pháp | Residual |
|---|---|---|---|---|---|---|---|
| TM-001 | Prompt injection qua nội dung bên thứ ba | LLM | | | | | |
| TM-002 | Rò rỉ dữ liệu vào model/log | LLM/Info disclosure | | | | | |
| TM-003 | Agent có quyền quá mức (excessive agency) | LLM/EoP | | | | | |
| TM-004 | Output không an toàn được thực thi/render | LLM/Tampering | | | | | |
| TM-005 | Dependency giả/độc hại do AI gợi ý | Supply chain | | | | | |
| TM-006 | RAG/vector store: truy xuất tài liệu trái quyền của người hỏi, rò rỉ giữa tenant, tài liệu độc hại được nhúng vào kho (đề xuất ADR-0007) | LLM/Info disclosure, Tampering | | | | | |
| TM-007 | Đầu độc bộ nhớ/ngữ cảnh lâu dài của agent hoặc chatbot, ảnh hưởng các phiên sau (đề xuất ADR-0007) | LLM/Tampering | | | | | |
| TM-008 | Tiêu thụ không giới hạn: chi phí/token, DoS, vòng lặp agent (GAP-013) | LLM/DoS | | | | | |

Biện pháp gợi ý cho TM-006: lọc theo quyền của người hỏi **trước** khi truy xuất (không chỉ lọc kết quả), tách index/namespace theo tenant, danh sách nguồn được phép nhúng, data card cho kho (CTL-018), coi nội dung truy xuất là dữ liệu (AC-5). TM-007: giới hạn ai được ghi vào bộ nhớ, hết hạn/kiểm duyệt mục nhớ, khả năng xoá theo phiên/người dùng.

## 4. Rủi ro còn lại & người chấp nhận
## 5. Phê duyệt
