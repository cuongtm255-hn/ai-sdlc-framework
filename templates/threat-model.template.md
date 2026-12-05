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

## 4. Rủi ro còn lại & người chấp nhận
## 5. Phê duyệt
