# Đánh giá tác động — AIA-<YYYY>-<NNN>

- **Hệ thống:** AIS-xxx (xem [AI System Inventory](ai-system-inventory.template.md)) · **Dự án:** · **Version đánh giá:** · **Ngày:**
- **Người thực hiện:** · **Reviewer (Legal/DPO, Security):** · **Người phê duyệt (con người, vai trò A):**
- Control: **CTL-017** (đề xuất [ADR-0005](../docs/adr/0005-close-priority-compliance-gaps.md)). AI có thể hỗ trợ soạn; kết luận và phê duyệt là của con người (POL-006).

## 0. Khi nào phải làm và làm những phần nào

| Điều kiện | Phần bắt buộc |
|---|---|
| Sản phẩm có AI tác động tới con người (quyết định, xếp hạng, nội dung, tương tác) | §1–§4, §8 |
| Xử lý dữ liệu cá nhân (DLCN) tại Việt Nam | §5 — hồ sơ ĐGTĐ xử lý DLCN, Luật 91/2025 Đ21–Đ22 |
| DLCN thu thập tại VN được xử lý ở nước ngoài (kể cả gửi vào dịch vụ AI đặt ở nước ngoài) | §6 — Luật 91/2025 Đ20 |
| Hệ thống high-risk theo EU AI Act, tổ chức là deployer thuộc diện Art. 27 | §7 — FRIA |

Thời hạn (Legal xác nhận; nội dung hồ sơ theo Nghị định 356/2025 — `TODO(verify)`):
- Hồ sơ §5 và §6 gửi cơ quan chuyên trách **trong 60 ngày** kể từ lần xử lý/chuyển đầu tiên (Luật 91 Đ21, Đ20.2).
- Cập nhật **định kỳ 6 tháng khi có thay đổi** (Đ22).
- FRIA làm **trước khi** đưa hệ thống vào sử dụng (EU AI Act Art. 27).

## 1. Mô tả hệ thống
Mục đích · bối cảnh sử dụng · người dùng · người bị ảnh hưởng (gồm nhóm dễ tổn thương) · mức tự động hoá · giới hạn đã biết · cách dùng sai có thể lường trước

## 2. Tác động

| Khía cạnh | Tác động có thể xảy ra | Khả năng (1–5) | Mức độ (1–5) | Biện pháp | Rủi ro còn lại |
|---|---|---|---|---|---|
| Quyền & lợi ích của cá nhân (quyết định sai, không giải thích được, không khiếu nại được) | | | | | |
| Công bằng / thiên lệch với nhóm người (RSK-009) | | | | | |
| Riêng tư & DLCN | | | | | |
| An toàn (sức khoẻ, tài sản) | | | | | |
| Xã hội (thông tin sai, lao động, phụ thuộc) | | | | | |
| Môi trường (tuỳ chọn — GAP-008) | | | | | |

## 3. Giám sát con người & minh bạch (CTL-015)
Ai giám sát, can thiệp, dừng hệ thống như thế nào · người dùng được báo đang tương tác với AI ra sao · kênh khiếu nại/yêu cầu giải thích

## 4. Dữ liệu
Các tập dữ liệu và data card (CTL-018) · mức dữ liệu · nơi xử lý

## 5. Hồ sơ ĐGTĐ xử lý DLCN (Luật 91/2025 Đ21–Đ22)
Mục này **chỉ là khung thu thập thông tin**; mẫu hồ sơ chính thức theo văn bản hướng dẫn (`TODO(verify)` Nghị định 356/2025):

| Mục | Nội dung |
|---|---|
| Bên kiểm soát / bên xử lý / bên kiểm soát và xử lý DLCN | |
| Mục đích xử lý; loại DLCN (cơ bản / nhạy cảm) | |
| Chủ thể dữ liệu; số lượng ước tính | |
| Cơ sở pháp lý (sự đồng ý hoặc trường hợp không cần đồng ý) | |
| Thời gian lưu trữ; xoá/huỷ | |
| Rủi ro và biện pháp bảo vệ | |
| Ngày xử lý đầu tiên · hạn gửi (60 ngày) · ngày đã gửi · người gửi (con người) | |
| Lần cập nhật gần nhất (Đ22) | |

## 6. Chuyển DLCN xuyên biên giới (Luật 91/2025 Đ20)

| Bên nhận / dịch vụ (AIT-xxx, AIS-xxx) | Quốc gia xử lý | Loại DLCN | Mục đích | Biện pháp bảo vệ (hợp đồng, mã hoá…) | Ngày chuyển đầu tiên | Hạn gửi hồ sơ (60 ngày) · ngày gửi | Ngoại lệ (Đ20.6) nếu áp dụng — Legal xác nhận |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## 7. FRIA — EU AI Act Art. 27 (nếu áp dụng)
Quy trình sử dụng · thời gian và tần suất dùng · nhóm người bị ảnh hưởng · rủi ro tổn hại cụ thể · biện pháp giám sát con người · biện pháp khi rủi ro xảy ra (khiếu nại, quản trị). Thông báo kết quả cho cơ quan giám sát thị trường theo Art. 27 — `TODO(verify)` mẫu và thủ tục.

## 8. Kết luận & phê duyệt
- [ ] Rủi ro còn lại chấp nhận được · [ ] Cần thay đổi thiết kế: … · [ ] Không triển khai
- Người phê duyệt (tên, vai trò, ngày):
- Đánh giá lại khi: đổi model/nhà cung cấp, đổi mục đích hoặc nhóm người dùng, sự cố nghiêm trọng, hoặc tối đa 6 tháng.
