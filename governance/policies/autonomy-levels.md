# Autonomy Levels — mức tự chủ của AI agent

**Mã:** POL-004 · **Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

| Level | Tên | Agent được làm | Kiểm soát con người | Cấu hình gợi ý |
|-------|-----|----------------|---------------------|----------------|
| **A0** | Không dùng | Không | — | Tắt công cụ |
| **A1** | Advisory | Đọc, phân tích, đề xuất bằng văn bản; **không** sửa file/chạy lệnh | Con người thực hiện mọi thay đổi | Chỉ cấp quyền đọc |
| **A2** | Supervised | Sửa file/chạy lệnh trong **sandbox/working copy**; **mỗi hành động** có tác động cần được duyệt | Duyệt từng bước | Permission mode: ask |
| **A3** | Branch-scoped | Tự chủ trên **feature branch**, chạy test/lint cục bộ; tạo PR | Merge chỉ qua PR + gate; push/force-push bị chặn hoặc hỏi | Allow-list lệnh an toàn; deny-list lệnh nguy hiểm |
| **A4** | Autonomous prod | Tác động trực tiếp môi trường production/dữ liệu thật | Giám sát thời gian thực | **Cấm mặc định**; chỉ khi có waiver + kill-switch + audit liên tục |

## Quy tắc
1. Autonomy tối đa của tác vụ bị giới hạn bởi Risk Tier ([risk-tiering.md](risk-tiering.md)).
2. Cấp quyền theo **least privilege**: token/credential của agent chỉ có phạm vi cần thiết, thời hạn ngắn, không dùng chung với người.
3. Hành động **không hoàn tác được** (xoá dữ liệu, force-push, deploy, gửi thông điệp ra ngoài, chi tiền) luôn cần con người phê duyệt, bất kể level.
4. Phải có **kill-switch**: con người dừng được agent bất kỳ lúc nào.
5. Agent không được tự nâng quyền hoặc sửa cấu hình giới hạn của chính nó.
6. Mọi lần chạy agent ở A2+ ghi vết (ai khởi chạy, mục tiêu, thay đổi tạo ra) vào AI Usage Record.
