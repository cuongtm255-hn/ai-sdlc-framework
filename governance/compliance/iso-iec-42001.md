# Ma trận ISO/IEC 42001:2023 ↔ AI-SDLC Framework

**Owner:** Compliance / Legal · **Trạng thái:** Draft — *chưa được xác nhận; danh mục điều khoản `TODO(verify)`* · **Version:** 0.8.0

<!-- completeness: iso-42001-clauses -->
<!-- completeness: iso-42001-annex-a -->

- **Văn bản:** ISO/IEC 42001:2023, *Information technology — Artificial intelligence — Management system* (AIMS).
  - Gồm điều 4–10 theo cấu trúc hài hoà (Harmonized Structure) của ISO và Annex A (control tham chiếu A.2–A.10).
- **⚠ Nguồn chưa đủ tin cậy:** bản chuẩn có bản quyền ISO; trang ISO (iso.org, OBP) từ chối truy cập tự động.
  - **Annex A:** số hiệu và tên 38 control lấy từ **nguồn thứ cấp** (ISMS.online, https://www.isms.online/iso-42001/annex-a-controls/).
  - **Điều 4–10:** theo cấu trúc hài hoà và hiểu biết của người soạn.
  - → **Toàn bộ danh mục `TODO(verify)`**: người có bản chuẩn hợp lệ phải đối chiếu số hiệu, tên và phạm vi từng mục trước khi dùng ma trận làm Statement of Applicability (SoA) hoặc bằng chứng chứng nhận. Chưa kiểm tra được có bản sửa đổi (Amd) hay không.
- **Không chép nội dung chuẩn:** cột "Yêu cầu" chỉ là tóm tắt rất ngắn của người soạn theo tên mục.
- **Phạm vi:** framework hỗ trợ một phần AIMS — chính sách, rủi ro, vòng đời, bằng chứng. Thiết lập AIMS ở cấp tổ chức (phạm vi, nguồn lực, đánh giá nội bộ, xem xét của lãnh đạo) vẫn là việc của tổ chức. Định dạng và quy trình xác nhận: [README](README.md).

## Điều 4–10 — Yêu cầu hệ thống quản lý

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| 4.1 | Hiểu tổ chức và bối cảnh, kể cả vai trò của tổ chức với hệ thống AI | Q+S | POL-001, G0 | AI policy; G0 record | Một phần | Draft |
| 4.2 | Nhu cầu và mong đợi của bên quan tâm | Q+S | G0, G1 | Risk assessment; PRD | Một phần | Draft |
| 4.3 | Xác định phạm vi AIMS | Q+S | POL-001, POL-005 | Profile/tailoring theo dự án — phạm vi cấp tổ chức chưa có | Một phần | Draft |
| 4.4 | Thiết lập, duy trì, cải tiến AIMS | Q+S | POL-001, POL-007 | Framework này + CHANGELOG/ADR | Một phần | Draft |
| 5.1 | Lãnh đạo và cam kết | Q+S | G0, POL-001 | Sponsor là A ở G0; AI Governance Board | Một phần | Draft |
| 5.2 | Chính sách AI | Q+S | POL-001 | `governance/policies/ai-policy.md` | Đủ | Draft |
| 5.3 | Vai trò, trách nhiệm, quyền hạn | Q+S | POL-006, RULE-010, AC-1 | roles-raci.md; agent contract | Đủ | Draft |
| 6.1.1 | Hành động giải quyết rủi ro và cơ hội — chung | Q+S | POL-003, CTL-002 | Risk tiering; risk assessment | Đủ | Draft |
| 6.1.2 | Đánh giá rủi ro AI | Q+S | CTL-002, CTL-005, RSK-001 | Risk assessment; threat model; risk register | Đủ | Draft |
| 6.1.3 | Xử lý rủi ro AI, đối chiếu Annex A, lập SoA | Q+S | RSK-001, POL-112 | Risk register (biện pháp); ma trận này có thể làm khung SoA — chưa có SoA chính thức | Một phần | Draft |
| 6.1.4 | Đánh giá tác động của hệ thống AI | S | GAP-017 | — | Khoảng trống | Draft |
| 6.2 | Mục tiêu AI và kế hoạch đạt mục tiêu | Q+S | CTL-011 | Ngưỡng metrics (`governance/metrics.md`) | Một phần | Draft |
| 6.3 | Hoạch định thay đổi | Q | CTL-010, POL-001 | ADR + CHANGELOG cho framework; change approval (G5) | Một phần | Draft |
| 7.1 | Nguồn lực | — | — | Trách nhiệm của tổ chức | Ngoài phạm vi | Draft |
| 7.2 | Năng lực | Q | POL-110, CTL-014 | Training log | Đủ | Draft |
| 7.3 | Nhận thức | Q | POL-110, CTL-014 | Training log; AI policy | Đủ | Draft |
| 7.4 | Trao đổi thông tin | Q+S | POL-109, G0 | Kênh báo sự cố; owners trong profile | Một phần | Draft |
| 7.5 | Thông tin dạng văn bản | Q+S | POL-111, CTL-006 | Evidence index; header Owner/Trạng thái/Version; lưu giữ | Đủ | Draft |
| 8.1 | Hoạch định và kiểm soát vận hành | Q+S | POL-007, G0 | Lifecycle 00–07 + gate G0–G7 | Đủ | Draft |
| 8.2 | Đánh giá rủi ro AI (định kỳ, khi thay đổi) | Q+S | CTL-002, G6 | Review G6 — chưa có tần suất đánh giá lại bắt buộc | Một phần | Draft |
| 8.3 | Thực hiện xử lý rủi ro AI | Q+S | RSK-001, CTL-013 | Risk register; waiver | Một phần | Draft |
| 8.4 | Thực hiện đánh giá tác động hệ thống AI | S | GAP-017 | — | Khoảng trống | Draft |
| 9.1 | Giám sát, đo lường, phân tích, đánh giá | Q+S | CTL-011, G6 | Dashboard metrics; hồ sơ G6 | Đủ | Draft |
| 9.2 | Đánh giá nội bộ (internal audit) | Q+S | POL-007, G6 | `compliance-auditor` hỗ trợ; CI policy rules — chưa có chương trình audit nội bộ độc lập | Một phần | Draft |
| 9.3 | Xem xét của lãnh đạo | Q+S | G6 | Review G6 hằng quý — chưa có biên bản xem xét lãnh đạo theo đầu vào chuẩn | Một phần | Draft |
| 10.1 | Cải tiến liên tục | Q+S | CTL-011, G6 | Metrics; CHANGELOG framework | Một phần | Draft |
| 10.2 | Sự không phù hợp và hành động khắc phục | Q+S | POL-109, POL-112, CTL-011 | Incident report (nguyên nhân gốc); waiver | Một phần | Draft |

## Annex A — Control tham chiếu

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| A.2.2 | Chính sách AI | Q+S | POL-001 | AI policy | Đủ | Draft |
| A.2.3 | Gắn kết với chính sách khác của tổ chức | Q+S | POL-001, POL-002 | Data classification, liên hệ ISO/IEC 27001 (compliance-mapping) | Một phần | Draft |
| A.2.4 | Rà soát chính sách AI | Q+S | POL-001, G6 | Version/CHANGELOG — chưa có chu kỳ rà soát bắt buộc | Một phần | Draft |
| A.3.2 | Vai trò và trách nhiệm về AI | Q+S | POL-006, RULE-010 | RACI; owners | Đủ | Draft |
| A.3.3 | Báo cáo quan ngại về AI | Q+S | POL-109 | Kênh báo sự cố — chưa có kênh báo quan ngại ẩn danh | Một phần | Draft |
| A.4.2 | Tài liệu hoá nguồn lực của hệ thống AI | Q+S | CTL-001, GAP-005 | Approved AI Tools Register — chưa có danh mục AI trong sản phẩm | Một phần | Draft |
| A.4.3 | Nguồn lực dữ liệu | S | CTL-003, GAP-018 | Data classification | Một phần | Draft |
| A.4.4 | Nguồn lực công cụ | Q | CTL-001 | Approved AI Tools Register | Đủ | Draft |
| A.4.5 | Nguồn lực hệ thống và tính toán | Q+S | CTL-001 | Register (vùng xử lý) — chưa ghi tài nguyên tính toán | Một phần | Draft |
| A.4.6 | Nguồn nhân lực | Q+S | RULE-010, POL-110 | Owners; training | Một phần | Draft |
| A.5.2 | Quy trình đánh giá tác động của hệ thống AI | S | GAP-017 | — | Khoảng trống | Draft |
| A.5.3 | Tài liệu hoá đánh giá tác động | S | GAP-017 | — | Khoảng trống | Draft |
| A.5.4 | Đánh giá tác động tới cá nhân hoặc nhóm người | S | RSK-009, GAP-017 | Eval bias — chưa có đánh giá tác động | Một phần | Draft |
| A.5.5 | Đánh giá tác động xã hội | S | GAP-017 | — | Khoảng trống | Draft |
| A.6.1.2 | Mục tiêu phát triển AI có trách nhiệm | Q+S | POL-001, CTL-015 | AI policy; NFR sản phẩm có AI | Một phần | Draft |
| A.6.1.3 | Quy trình thiết kế và phát triển AI có trách nhiệm | Q+S | POL-007, G1, G2 | Lifecycle + gates | Đủ | Draft |
| A.6.2.2 | Yêu cầu và đặc tả hệ thống AI | S | G1, CTL-004 | PRD; traceability | Đủ | Draft |
| A.6.2.3 | Tài liệu thiết kế và phát triển | S | G2, CTL-006 | ADR; thiết kế; AI Usage Record | Đủ | Draft |
| A.6.2.4 | Kiểm định và thẩm định (V&V) hệ thống AI | S | CTL-009, G4 | Test/eval report | Đủ | Draft |
| A.6.2.5 | Triển khai hệ thống AI | S | CTL-010, G5 | Release record; rollback | Đủ | Draft |
| A.6.2.6 | Vận hành và giám sát | S | CTL-011, G6 | Giám sát, drift, incident | Đủ | Draft |
| A.6.2.7 | Tài liệu kỹ thuật hệ thống AI | S | G2, GAP-015 | Thiết kế/ADR — chưa có bộ tài liệu kỹ thuật chuẩn | Một phần | Draft |
| A.6.2.8 | Ghi log sự kiện | S | CTL-015, CTL-011 | NFR ghi log | Một phần | Draft |
| A.7.2 | Dữ liệu cho phát triển và cải tiến hệ thống AI | S | CTL-003, GAP-018 | Data classification | Một phần | Draft |
| A.7.3 | Thu thập dữ liệu | S | GAP-018 | — | Khoảng trống | Draft |
| A.7.4 | Chất lượng dữ liệu | S | GAP-018 | — | Khoảng trống | Draft |
| A.7.5 | Nguồn gốc dữ liệu | S | GAP-018 | — | Khoảng trống | Draft |
| A.7.6 | Chuẩn bị dữ liệu | S | GAP-018 | — | Khoảng trống | Draft |
| A.8.2 | Tài liệu và thông tin cho người dùng | S | CTL-015 | NFR minh bạch | Một phần | Draft |
| A.8.3 | Báo cáo từ bên ngoài (kênh để bên ngoài báo tác động bất lợi) | S | GAP-006 | — | Khoảng trống | Draft |
| A.8.4 | Thông báo sự cố | Q+S | POL-109, GAP-002, GAP-016 | Báo nội bộ 24h — chưa có thông báo ra ngoài | Một phần | Draft |
| A.8.5 | Thông tin cho bên quan tâm | S | CTL-015 | — | Một phần | Draft |
| A.9.2 | Quy trình sử dụng AI có trách nhiệm | Q | POL-001, POL-101, POL-105 | AI policy; danh mục công cụ; review của con người | Đủ | Draft |
| A.9.3 | Mục tiêu sử dụng AI có trách nhiệm | Q | POL-001, CTL-011 | Ngưỡng metrics | Một phần | Draft |
| A.9.4 | Mục đích sử dụng dự kiến của hệ thống AI | Q | CTL-001, POL-004 | Register ghi mục đích và autonomy được phép | Đủ | Draft |
| A.10.2 | Phân bổ trách nhiệm với bên thứ ba | Q+S | POL-006, AC-1 | RACI — chưa có ma trận trách nhiệm với nhà cung cấp/khách hàng | Một phần | Draft |
| A.10.3 | Nhà cung cấp | Q+S | CTL-001, GAP-007 | Approved AI Tools Register — chưa có exit plan | Một phần | Draft |
| A.10.4 | Khách hàng | S | CTL-015 | — | Một phần | Draft |
