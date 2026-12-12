# Chính sách bảo mật — <Sản phẩm>

<!-- Đặt tại gốc repo với tên SECURITY.md (GitHub hiển thị ở tab Security). Control: CTL-020, đề xuất ADR-0007.
     Thay mọi <…>; KHÔNG ghi email/điện thoại cá nhân — dùng hộp thư/biểu mẫu của nhóm bảo mật. -->

## Phiên bản được hỗ trợ
| Phiên bản | Nhận bản vá bảo mật |
|---|---|
| <x.y> | Có |
| < <x.y> | Không |

## Báo cáo lỗ hổng
- Gửi tới: `<security@example.com>` hoặc <biểu mẫu/kênh private vulnerability reporting>. **Không** mở issue công khai.
- Nên kèm: mô tả, bước tái hiện, phiên bản, tác động ước tính, thông tin liên hệ để phản hồi.
- Chúng tôi nhận cả báo cáo về **hành vi của thành phần AI**: prompt injection, lộ system prompt/dữ liệu, agent thực hiện hành động ngoài phạm vi, nội dung độc hại (OWASP LLM/Agentic Top 10).

## Cam kết phản hồi (giá trị khởi điểm — tổ chức hiệu chỉnh)
| Bước | Thời hạn |
|---|---|
| Xác nhận đã nhận | ≤ 3 ngày làm việc |
| Đánh giá sơ bộ & mức độ nghiêm trọng | ≤ 10 ngày làm việc |
| Bản vá hoặc biện pháp giảm thiểu (Critical/High) | Theo kế hoạch được thông báo cho người báo cáo |
| Công bố | Phối hợp với người báo cáo sau khi có bản vá (mặc định ≤ 90 ngày kể từ khi nhận) |

## Phạm vi & thiện chí
- Trong phạm vi: <domain, ứng dụng, API, ứng dụng di động>. Ngoài phạm vi: <tấn công từ chối dịch vụ, social engineering, dịch vụ bên thứ ba…>.
- Nghiên cứu thiện chí, không truy cập/huỷ dữ liệu của người khác và tuân thủ chính sách này sẽ không bị chúng tôi khởi kiện — `TODO(verify)` câu chữ với Legal.

---
## Quy trình nội bộ (không bắt buộc công bố)
1. Người trực bảo mật ghi nhận báo cáo vào tracker riêng tư; phân loại mức độ (CVSS hoặc thang nội bộ).
2. Lỗ hổng đang bị khai thác hoặc lộ dữ liệu → mở **incident** ([incident-report](incident-report.template.md)), kể cả mục 6 thông báo pháp lý.
3. Phân tích nguyên nhân gốc và lớp lỗ hổng tương tự (SSDF RV.2, RV.3); chấp nhận rủi ro tạm thời → **waiver** có thời hạn.
4. Bản vá đi qua G3–G5 như thay đổi thường; release notes ghi CVE/advisory nếu có.
5. Chỉ số: số báo cáo, thời gian xác nhận, thời gian khắc phục — review ở G6.
