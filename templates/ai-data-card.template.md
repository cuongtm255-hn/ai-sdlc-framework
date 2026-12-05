# Data Card — DS-<NNN>: <tên tập dữ liệu>

- **Owner (người):** · **Hệ thống dùng:** AIS-xxx · **Version dữ liệu / hash:** · **Ngày:**
- Control: **CTL-018** (đề xuất [ADR-0005](../docs/adr/0005-close-priority-compliance-gaps.md)).
- Bắt buộc cho mọi tập dữ liệu dùng để **huấn luyện, tinh chỉnh, đánh giá (eval), RAG/vector store hoặc bộ nhớ lâu dài của agent** trong sản phẩm. Tập eval dùng cho gate G4 cũng phải có data card.

## 1. Mục đích & phạm vi
| Mục | Nội dung |
|---|---|
| Dùng cho | Huấn luyện / tinh chỉnh / eval / RAG / bộ nhớ agent |
| Mục đích sử dụng được phép; cách dùng bị cấm | |
| Mức dữ liệu (D0–D3, [data classification](../governance/policies/data-classification.md)) · có DLCN? DLCN nhạy cảm? | |

## 2. Nguồn & thu thập (ISO/IEC 42001 A.7.3)
| Nguồn | Cách thu thập | Giấy phép / điều khoản sử dụng | Cơ sở pháp lý nếu có DLCN (sự đồng ý…) | Ngày thu thập |
|---|---|---|---|---|
| | | | | |

## 3. Nguồn gốc & toàn vẹn (A.7.5; OWASP LLM04, ASI06)
- Chuỗi xử lý từ nguồn tới bản dùng; nơi lưu; ai được ghi/sửa
- Kiểm tra toàn vẹn (hash/ký) và danh sách nguồn được phép (chống đầu độc)
- Với RAG/bộ nhớ agent: ai được thêm tài liệu; phân quyền khi truy xuất (GAP-014); nội dung truy xuất được coi là **dữ liệu, không phải chỉ thị** (AC-5)

## 4. Chất lượng & đại diện (A.7.4; EU AI Act Art. 10)
| Tiêu chí | Cách đo | Kết quả | Ngưỡng |
|---|---|---|---|
| Đầy đủ, đúng nhãn | | | |
| Đại diện cho nhóm người dùng/bị ảnh hưởng; thiên lệch đã biết (RSK-009) | | | |
| Trùng lặp / rò rỉ giữa tập train và tập eval | | | |

## 5. Chuẩn bị dữ liệu (A.7.6)
Làm sạch · gán nhãn (người hay AI gán?) · ẩn danh/giả danh hoá DLCN · loại bỏ secrets

## 6. Lưu giữ & xoá
Thời hạn lưu · cách xoá khi hết mục đích hoặc chủ thể yêu cầu · xử lý ở G7

## 7. Phê duyệt
Người duyệt (Data owner / DPO nếu có DLCN), ngày:
