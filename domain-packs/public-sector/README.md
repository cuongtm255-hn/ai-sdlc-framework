# Domain Pack: Khu vực công (Public Sector)

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.4.0

Sàn: profile `regulated`, project Tier ≥ T3, giả định có dữ liệu D3 ([pack.yaml](pack.yaml)). Áp dụng cho hệ thống của cơ quan nhà nước, dịch vụ công trực tuyến, nền tảng chia sẻ dữ liệu, và nhà thầu phát triển cho các đơn vị này. Ưu tiên: **chủ quyền dữ liệu, trách nhiệm giải trình, minh bạch với công dân**.

## Control bổ sung

| ID | Control | Gate |
|---|---|---|
| DP-PUB-001 | Xác định **cấp độ an toàn hệ thống thông tin** và hồ sơ đề xuất cấp độ trước khi thiết kế; yêu cầu của cấp độ đưa vào NFR | G0, G1 |
| DP-PUB-002 | Chỉ dùng công cụ AI **self-hosted/on-prem** hoặc dịch vụ có vị trí xử lý dữ liệu tại Việt Nam được Legal và chủ quản hệ thống chấp thuận; không gửi dữ liệu công dân hay tài liệu nội bộ cơ quan ra dịch vụ AI nước ngoài | G0 |
| DP-PUB-003 | **Cấm tuyệt đối** đưa thông tin thuộc bí mật nhà nước vào bất kỳ công cụ AI nào; tài liệu có dấu mật không được nằm trong repo hay ngữ cảnh agent | G0, G3 |
| DP-PUB-004 | Quyết định hành chính ảnh hưởng quyền lợi công dân (cấp/từ chối hồ sơ, xử phạt, xét duyệt chế độ) là **T4**: AI chỉ hỗ trợ (A1), cán bộ có thẩm quyền quyết định và chịu trách nhiệm; có kênh khiếu nại, xem xét lại | G1, G2 |
| DP-PUB-005 | Tính năng AI phục vụ công dân (chatbot, trợ lý thủ tục): thông báo rõ đang tương tác với AI; nội dung hướng dẫn pháp lý phải dẫn nguồn văn bản và được đơn vị chủ quản kiểm duyệt; eval prompt injection = 100% | G2, G4 |
| DP-PUB-006 | Nhân sự nhà thầu dùng AI phải ký cam kết bảo mật và có tên trong training log; tài khoản công cụ AI do bên chủ quản cấp/thu hồi | G0, G7 |
| DP-PUB-007 | Kiểm thử/đánh giá an toàn thông tin trước khi đưa vào vận hành và định kỳ theo cấp độ; lưu nhật ký hệ thống theo thời hạn quy định | G5, G6 |
| DP-PUB-008 | Mã nguồn, dữ liệu và tài liệu bàn giao đầy đủ cho đơn vị chủ quản; không phụ thuộc vào tài khoản AI cá nhân của nhà thầu | G5, G7 |

## Rủi ro bổ sung (thêm vào risk register)
- Dữ liệu công dân hoặc tài liệu nội bộ cơ quan bị chuyển ra dịch vụ AI nước ngoài
- AI đưa ra hướng dẫn thủ tục/pháp lý sai cho công dân
- Quyết định hành chính tự động thiếu căn cứ, không giải trình được
- Phụ thuộc nhà cung cấp AI làm mất chủ quyền vận hành hệ thống

## Văn bản tham chiếu (`TODO(verify)` với Legal — số hiệu, hiệu lực, văn bản thay thế)
- Luật An ninh mạng 2018 và Nghị định 53/2022/NĐ-CP (lưu trữ dữ liệu tại Việt Nam)
- Luật An toàn thông tin mạng 2015; Nghị định 85/2016/NĐ-CP về bảo đảm an toàn hệ thống thông tin theo cấp độ và Thông tư 12/2022/TT-BTTTT hướng dẫn
- Luật Bảo vệ bí mật nhà nước 2018
- Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (thay Nghị định 13/2023/NĐ-CP từ 01/01/2026) — xem [ma trận điều khoản](../../governance/compliance/vn-bvdlcn-2025.md)
- Các quy định về chuyển đổi số, dịch vụ công trực tuyến và quy định về trí tuệ nhân tạo hiện hành
