# Metrics — đo lường việc áp dụng AI trong SDLC

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.3.0

Mục đích: biết AI giúp hay hại chất lượng/tốc độ/an toàn, và cung cấp bằng chứng cho CTL-011 (G6) và nguyên tắc P9. AI Steward thu thập; review ở G6 (mỗi quý; profile `lite`: 6 tháng).

## 1. Bộ chỉ số

| Nhóm | Chỉ số | Cách đo | Nguồn | Ngưỡng cảnh báo (mặc định) |
|---|---|---|---|---|
| Tốc độ (DORA) | Deployment frequency | Số lần deploy production / kỳ | CI/CD | Giảm > 30% so với kỳ trước |
| | Lead time for changes | Commit → production (median) | CI/CD, VCS | Tăng > 30% |
| Ổn định (DORA) | Change failure rate | % deploy gây sự cố/rollback | Incident, CI/CD | > 15% |
| | MTTR | Thời gian khôi phục (median) | Incident | Tăng > 30% |
| Mức áp dụng AI | % PR có dùng AI | PR đánh dấu "Có dùng AI" / tổng PR | PR disclosure | (theo dõi xu hướng) |
| | % PR có AI đáng kể | PR đánh dấu "đáng kể" / tổng PR | PR disclosure | (theo dõi xu hướng) |
| Chất lượng code AI | Rework sau review | Số vòng review / PR, so sánh AI vs không AI | VCS | AI cao hơn > 50% |
| | Defect escape | Defect production truy vết về PR có AI / tổng PR có AI | Defect tracker, traceability | Cao hơn nhóm không AI |
| | Phát hiện bảo mật | Số finding SAST High+ trên PR có AI vs không AI | Scan reports | Cao hơn nhóm không AI |
| Tuân thủ | Disclosure compliance | % PR pass `check-pr-disclosure.sh` lần đầu | CI | < 95% |
| | AUR completeness | % PR T3+ có AUR đầy đủ (lấy mẫu) | Audit | < 100% |
| | Waiver quá hạn | Số waiver hết hạn còn được dựa vào | Waiver records | > 0 |
| | Đào tạo | % nhân sự dùng AI có training "Đạt" còn hiệu lực | Training log | < 100% |
| An toàn | Sự cố liên quan AI | Số incident có yếu tố AI; % báo trong 24h | Incident | Bất kỳ sự cố Sev1–2; báo đúng hạn < 100% |
| | Hook/permission chặn | Số lần guard chặn agent | `audit-summary.sh` (audit log) | Tăng đột biến → điều tra |
| Chất lượng test | Mutation score của test do AI sinh | `evals/test-effectiveness` | Eval results | < ngưỡng test plan |
| An toàn sản phẩm AI | Injection resistance | `evals/prompt-injection` | Eval results | < 100% |
| Chi phí | Chi phí AI | Chi phí công cụ/token / kỳ, / PR | Hoá đơn nhà cung cấp | Vượt ngân sách |

## 2. Quy tắc
- So sánh **nhóm có AI vs không AI** trong cùng dự án và kỳ; không kết luận từ một chỉ số đơn lẻ.
- Không dùng metrics để đánh giá cá nhân (tránh khuyến khích khai báo sai disclosure).
- Ngưỡng là mặc định; dự án điều chỉnh trong `project-profile.yaml` (chỉ chặt hơn hoặc có lý do ghi nhận ở G0).
