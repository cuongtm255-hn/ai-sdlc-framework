# Quản trị chính framework

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

## Versioning
SemVer: **MAJOR** = thay đổi policy/gate làm thay đổi nghĩa vụ của dự án (breaking) · **MINOR** = thêm control/template/agent tương thích · **PATCH** = sửa lỗi, làm rõ.

## Quy trình thay đổi
1. Mở issue/đề xuất; xác định tác động (breaking?).
2. PR: sửa tài liệu, cập nhật CHANGELOG & VERSION, chạy `automation/validate-framework.sh`.
3. Thay đổi làm **giảm** kiểm soát → bắt buộc ADR trong `docs/adr/` + AI Governance Board duyệt.
4. Gắn tag release; thông báo các dự án áp dụng kèm hướng dẫn nâng cấp.

## Soát xét định kỳ
Hàng năm hoặc khi đổi luật/chuẩn/nhà cung cấp/sau sự cố lớn. Ghi kết quả trong ADR hoặc CHANGELOG.

## Phản hồi từ dự án
Các dự án gửi bài học (retrospective G6/G7) về AI Governance Board để cải tiến framework.
