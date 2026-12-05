# Ma trận tuân thủ theo điều khoản

**Owner:** Compliance / Legal · **Trạng thái:** Draft — *chưa được Legal xác nhận* · **Version:** 0.7.0

Thư mục này ánh xạ **từng điều khoản** của chuẩn/văn bản pháp luật tới control của framework, bổ sung cho bảng mức chủ đề ở [compliance-mapping.md](../compliance-mapping.md). Mọi dòng do người soạn (kể cả AI) tạo ra đều ở trạng thái **Draft** cho tới khi Legal/Compliance xác nhận bằng biên bản ([compliance-review template](../../templates/compliance-review.template.md)). Ma trận là **chỉ dẫn**, không phải ý kiến pháp lý.

## 1. Danh sách ma trận

| Ma trận | Văn bản | Nguồn đã đối chiếu | Trạng thái |
|---|---|---|---|
| [nist-ai-rmf.md](nist-ai-rmf.md) | NIST AI RMF 1.0 (NIST AI 100-1), 72 subcategory | Bản PDF chính thức NIST AI 100-1 + AI RMF Playbook | Draft |
| [vn-bvdlcn-2025.md](vn-bvdlcn-2025.md) | Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 (39 điều); Nghị định 356/2025/NĐ-CP | Luật: bản PDF chính thức trên Cổng TTĐT Chính phủ. Nghị định: **chưa** đối chiếu bản chính thức — `TODO(verify)` | Draft |

Kế tiếp (chưa làm): ISO/IEC 42001 Annex A, EU AI Act, OWASP LLM Top 10, NIST SSDF, Luật An ninh mạng, Luật Công nghiệp công nghệ số.

## 2. Định dạng dòng

Mỗi ma trận có bảng với đúng 7 cột:

| Cột | Giá trị hợp lệ |
|---|---|
| **Mã** | Mã điều khoản theo văn bản gốc (vd. `GOVERN 1.1`, `Đ20.1.c`); duy nhất trong file |
| **Yêu cầu (tóm tắt)** | Tóm tắt bằng lời của người soạn — **không chép nguyên văn** văn bản có bản quyền |
| **Q/S** | `Q` (quy trình dùng AI để phát triển) · `S` (sản phẩm có AI / xử lý dữ liệu) · `Q+S` · `—` (không áp dụng cho dự án) |
| **Control** | ID có thật trong framework: `CTL-`, `POL-`, `RULE-`, `DP-`, `AC-`, `RSK-`, `G0..G7`, `GAP-` |
| **Bằng chứng** | Artifact chứng minh (file, record, CI job) |
| **Mức** | `Đủ` · `Một phần` · `Khoảng trống` (bắt buộc có `GAP-xxx`) · `Ngoài phạm vi` (nghĩa vụ của tổ chức/Nhà nước, framework không thay thế) |
| **Xác nhận** | `Draft` hoặc `Legal-reviewed (REV-YYYY-NNN)` — chỉ con người (Legal/Compliance) được đổi sang `Legal-reviewed`, kèm biên bản trong `reviews/` |

Kiểm tra tự động: `python automation/compliance-check.py` (chạy trong `validate-framework.sh`) — ID tồn tại, giá trị cột hợp lệ, `Khoảng trống` có GAP, `Legal-reviewed` có biên bản, ma trận NIST đủ 72 subcategory, ma trận Luật 91 đủ Điều 1–39.

## 3. Quy trình xác nhận
1. Người soạn (Compliance analyst, có thể dùng AI hỗ trợ — POL-104) cập nhật ma trận, giữ `Draft`, ghi `TODO(verify)` ở chỗ chưa chắc.
2. Legal/Compliance review theo [template](../../templates/compliance-review.template.md), lưu biên bản `reviews/REV-YYYY-NNN.md`, đổi cột Xác nhận của các dòng đã duyệt.
3. **Review lại** khi: văn bản được sửa đổi/thay thế, control của framework đổi ID/nội dung, hoặc tối thiểu 12 tháng/lần.
4. Dự án dùng ma trận đã `Legal-reviewed` làm chỉ dẫn; Legal của dự án vẫn quyết định văn bản nào áp dụng cho dự án (`project-profile.yaml` → `standards`).

## 4. Khoảng trống (GAP)

Điều khoản chưa có control nào đáp ứng đầy đủ. Mỗi GAP cần AI Governance Board quyết định: thêm control (ADR + CHANGELOG), hoặc ghi nhận là trách nhiệm ngoài framework.

| ID | Khoảng trống | Nguồn | Đề xuất (chưa quyết định) |
|---|---|---|---|
| GAP-001 | Đưa dữ liệu cá nhân vào dịch vụ AI đặt ở nước ngoài là **chuyển dữ liệu cá nhân xuyên biên giới** → cần hồ sơ đánh giá tác động chuyển DLCN xuyên biên giới gửi cơ quan chuyên trách trong 60 ngày. Framework chưa buộc kiểm tra điều này khi duyệt công cụ AI | Luật 91 Đ20.1.c, Đ20.2 | Thêm cột "có DLCN / vị trí xử lý / hồ sơ ĐGTĐ xuyên biên giới" vào Approved AI Tools Register; tiêu chí G0 |
| GAP-002 | Thông báo vi phạm cho cơ quan chuyên trách chậm nhất **72 giờ**; POL-109 chỉ quy định báo nội bộ 24 giờ, incident template để `TODO(verify)` | Luật 91 Đ23.1 | Bổ sung bước thông báo pháp lý 72h vào incident report và POL-109 |
| GAP-003 | Hồ sơ **đánh giá tác động xử lý DLCN** (60 ngày, cập nhật 6 tháng khi thay đổi) chưa là tiêu chí gate | Luật 91 Đ21, Đ22 | Thêm vào tiêu chí G0/G2 khi `max_data_class` ≥ D2 có dữ liệu cá nhân; nhắc review 6 tháng ở G6 |
| GAP-004 | Xử lý DLCN bằng AI phải **phân loại theo mức độ rủi ro** — framework có Risk Tier cho thay đổi phần mềm và CTL-015 cho sản phẩm AI, nhưng chưa có thang phân loại riêng cho xử lý DLCN bằng AI | Luật 91 Đ30.4 | Mở rộng risk-tiering §3 (sản phẩm AI) với tiêu chí DLCN; chờ quy định chi tiết của Chính phủ (`TODO(verify)` Nghị định 356) |
| GAP-005 | Chưa có **danh mục hệ thống AI trong sản phẩm** (chỉ có danh mục công cụ AI dùng trong SDLC) | NIST GOVERN 1.6 | Thêm template AI system inventory cho dự án `contains_ai_component: true` |
| GAP-006 | Chưa có **kênh phản hồi/khiếu nại** của người dùng cuối và cộng đồng bị ảnh hưởng về sản phẩm AI, và cơ chế đưa phản hồi vào đánh giá | NIST GOVERN 5.1, 5.2, MEASURE 3.3 | Yêu cầu NFR ở G1 và chỉ số ở G6 cho sản phẩm có AI |
| GAP-007 | Chưa bắt buộc **kế hoạch dự phòng/thoát** khi công cụ, model hoặc dữ liệu AI bên thứ ba lỗi hoặc ngừng | NIST GOVERN 6.2 | Thêm mục exit/contingency plan vào Approved AI Tools Register và risk assessment |
| GAP-008 | Chưa đánh giá **tác động môi trường** của huấn luyện/vận hành AI | NIST MEASURE 2.12 | Tuỳ chọn; ghi nhận là ngoài phạm vi nếu tổ chức không có yêu cầu |
| GAP-009 | Chưa có hướng dẫn **người được kiểm tra độc lập** (ngoài đội dự án) tham gia đánh giá rủi ro định kỳ | NIST MEASURE 1.3 | Cho T3/T4: reviewer độc lập ở G2/G4 (có thể là `security-reviewer` + người ngoài nhóm) |
