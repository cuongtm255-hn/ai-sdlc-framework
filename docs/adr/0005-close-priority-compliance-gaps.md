# ADR-0005: Đóng các khoảng trống tuân thủ ưu tiên (CTL-016..019, mở rộng CTL-001)

- **Trạng thái:** Proposed
- **Ngày:** 2026-12-05
- **Người quyết định:** AI Governance Board (chờ duyệt) · Legal/Compliance cho phần pháp lý
- **AI có tham gia soạn?** Có (Claude Code soạn nháp ADR, template, tiêu chí gate; con người review trước khi chấp nhận)

## Bối cảnh
Ma trận tuân thủ v0.7–v0.8 ([governance/compliance/](../../governance/compliance/README.md)) ghi nhận 19 khoảng trống (GAP). Một số khoảng trống là **nghĩa vụ pháp lý đã có hiệu lực**, mà dự án sẽ gặp ngay khi pilot:
- Luật 91/2025/QH15 (hiệu lực 01/01/2026):
  - Đ20: đưa DLCN vào dịch vụ AI ở nước ngoài là chuyển DLCN xuyên biên giới (GAP-001).
  - Đ21–22: hồ sơ đánh giá tác động xử lý DLCN (GAP-003).
  - Đ23: báo vi phạm cho cơ quan chuyên trách trong 72 giờ (GAP-002).
- EU AI Act (khi phục vụ thị trường EU):
  - Art. 27: FRIA (GAP-017).
  - Art. 72–73: giám sát sau thị trường và báo sự cố nghiêm trọng (GAP-016).
- Các khung tự nguyện NIST AI RMF, ISO/IEC 42001 và OWASP chỉ ra thiếu:
  - danh mục hệ thống AI trong sản phẩm (GAP-005);
  - quản trị dữ liệu cho AI (GAP-018);
  - kế hoạch thoát nhà cung cấp (GAP-007);
  - giới hạn tiêu thụ LLM (GAP-013).

## Phương án
| Phương án | Ưu | Nhược |
|---|---|---|
| A. Ghi nhận các GAP là trách nhiệm ngoài framework | Không thêm việc | Dự án tự xoay xở với nghĩa vụ pháp lý; bằng chứng không thống nhất |
| B. Thêm control + template, tiêu chí gate **bắt buộc ngay** | Đóng GAP nhanh nhất | Thay đổi yêu cầu gate với dự án đang chạy khi Board chưa duyệt |
| **C. Thêm control + template; tiêu chí gate gắn nhãn "đề xuất ADR-0005" — khuyến nghị cho tới khi Board duyệt, sau đó bắt buộc** | Dự án có công cụ dùng ngay; quyết định ràng buộc vẫn thuộc con người | Giai đoạn chuyển tiếp có hai trạng thái tiêu chí |

## Quyết định (đề xuất)
Chọn **C**:

| Control mới | Nội dung | Đóng GAP | Template |
|---|---|---|---|
| CTL-016 | Danh mục hệ thống AI trong sản phẩm, gồm phân loại rủi ro theo luật áp dụng | GAP-005, một phần GAP-004 | [ai-system-inventory](../../templates/ai-system-inventory.template.md) |
| CTL-017 | Đánh giá tác động: hệ thống AI tới cá nhân/nhóm/xã hội + hồ sơ ĐGTĐ xử lý DLCN và chuyển DLCN xuyên biên giới + FRIA khi EU AI Act yêu cầu | GAP-017, GAP-003, GAP-001 | [ai-impact-assessment](../../templates/ai-impact-assessment.template.md) |
| CTL-018 | Data card cho mỗi tập dữ liệu dùng cho AI (huấn luyện, tinh chỉnh, eval, RAG, bộ nhớ agent): nguồn, cơ sở pháp lý, chất lượng, nguồn gốc, chống đầu độc | GAP-018 | [ai-data-card](../../templates/ai-data-card.template.md) |
| CTL-019 | Thông báo pháp lý khi có sự cố: Legal đánh giá và gửi cơ quan/chủ thể dữ liệu theo thời hạn luật (Luật 91 Đ23: 72h; EU AI Act Art. 73) — **con người** gửi | GAP-002, GAP-016 | Mục 6 của [incident-report](../../templates/incident-report.template.md) |
| CTL-001 (mở rộng) | Approved AI Tools Register thêm: DLCN & chuyển xuyên biên giới, kế hoạch thoát, trần chi phí/quota | GAP-001, GAP-007, GAP-013 (phần Q) | [approved-ai-tools-register](../../templates/approved-ai-tools-register.template.md) |

GAP-013 phần sản phẩm: thêm NFR giới hạn tiêu thụ (rate limit, quota, trần chi phí) vào tiêu chí G1 cho sản phẩm có AI (bổ sung CTL-015).

Tiêu chí gate tương ứng ở G0, G1, G2, G6 ([quality-gates](../../quality-gates/README.md)) được đánh dấu **[Đề xuất ADR-0005]**.

## Hệ quả
- **Không hạ kiểm soát nào.** Khi Board duyệt, đây là thay đổi **thêm yêu cầu** cho:
  - dự án có `contains_ai_component: true`;
  - dự án xử lý DLCN;
  - dự án phục vụ thị trường EU.
- Khi Board duyệt:
  1. Đổi trạng thái ADR → Accepted.
  2. Bỏ nhãn đề xuất ở quality-gates.
  3. Cập nhật các dòng ma trận tuân thủ liên quan (GAP → control mới, mức theo đánh giá của Legal).
  4. Cân nhắc RULE tự động, ví dụ: có `docs/ai-system-inventory.md` khi `contains_ai_component: true`.
- Ma trận tuân thủ **chưa** được đổi theo ADR này: các dòng vẫn ghi GAP cho tới khi ADR được chấp nhận và Legal xác nhận.
- Thời hạn và nội dung hồ sơ theo Nghị định 356/2025 và EU AI Act Art. 73 còn `TODO(verify)` — template ghi rõ Legal phải xác nhận.
- Chưa xử lý trong ADR này:
  - GAP-006 (kênh phản hồi);
  - GAP-008, GAP-009;
  - GAP-010..012 (SSDF);
  - GAP-014, GAP-015, GAP-019.
