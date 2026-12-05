# Incident Report — INC-<YYYY>-<NNN>

- **Mức độ:** Sev1–Sev4 · **Liên quan AI?** Có/Không (AIS-xxx nếu là hệ thống AI trong sản phẩm) · **Có dữ liệu cá nhân bị ảnh hưởng?** Có/Không · **Phát hiện lúc:** · **Báo cáo nội bộ lúc (≤24h với sự cố AI, POL-109):** 
- **Incident Commander:** 

## 1. Tóm tắt & tác động
## 2. Dòng thời gian
## 3. Nguyên nhân gốc (5-Why)
Có yếu tố AI? (hallucination, rò rỉ dữ liệu, agent vượt phạm vi, drift…) 
## 4. Khắc phục & phục hồi
## 5. Hành động phòng ngừa
| Hành động | Owner | Hạn | Cập nhật risk register / policy? |
|---|---|---|---|
## 6. Thông báo pháp lý (CTL-019 — đề xuất [ADR-0005](../docs/adr/0005-close-priority-compliance-gaps.md))
Legal/DPO đánh giá **ngay khi** sự cố có thể liên quan DLCN hoặc hệ thống AI thuộc phạm vi luật. Đồng hồ thời hạn tính **từ lúc phát hiện**, không phải từ lúc báo nội bộ. Việc gửi thông báo do **con người** thực hiện; AI chỉ hỗ trợ soạn nháp.

| Nghĩa vụ | Điều kiện kích hoạt | Thời hạn | Gửi tới | Cần thông báo? (Legal) | Gửi lúc · người gửi · bằng chứng |
|---|---|---|---|---|---|
| Luật 91/2025/QH15 Đ23.1 | Vi phạm quy định bảo vệ DLCN có thể gây tổn hại | **Chậm nhất 72 giờ** từ khi phát hiện; bên xử lý báo ngay cho bên kiểm soát | Cơ quan chuyên trách bảo vệ DLCN (`TODO(verify)` kênh/mẫu theo Nghị định 356/2025) | | |
| Luật 91/2025/QH15 Đ23.2 | Như trên | — | Lập biên bản xác nhận vi phạm, phối hợp xử lý | | |
| EU AI Act Art. 73 | Sự cố nghiêm trọng của hệ thống AI high-risk (tổ chức là provider; deployer báo provider) | Theo Art. 73 — `TODO(verify)` (thường 15 ngày; ngắn hơn với một số loại sự cố) | Cơ quan giám sát thị trường của quốc gia thành viên nơi xảy ra sự cố | | |
| Hợp đồng / chuyên ngành / luật khác (GDPR, ngân hàng, y tế…) | Theo hợp đồng / domain pack | | Khách hàng, cơ quan chuyên ngành | | |

Nếu quá thời hạn: ghi lý do chậm trễ (Legal xác nhận cách xử lý).
