# Ma trận NIST AI RMF 1.0 ↔ AI-SDLC Framework

**Owner:** Compliance / Legal · **Trạng thái:** Draft — *chưa được Legal xác nhận* · **Version:** 0.7.0

<!-- completeness: nist-ai-rmf-1.0 -->

- **Văn bản:** NIST AI 100-1, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, 01/2023 — 4 function, 72 subcategory.
- **Nguồn đã đối chiếu (2026-12-05):** bản PDF chính thức https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf (Tables 1–4) và AI RMF Playbook https://airc.nist.gov/airmf-resources/playbook/ . Playbook ghi AI RMF đang được cập nhật — khi có bản mới phải review lại ma trận.
- Cột "Yêu cầu" là **tóm tắt của người soạn**, không phải bản dịch chính thức. Định dạng và quy trình xác nhận: [README](README.md).
- NIST AI RMF là khung **tự nguyện**; ma trận cho biết framework đáp ứng tới đâu, không phải nghĩa vụ pháp lý.

## GOVERN

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| GOVERN 1.1 | Xác định, quản lý và ghi nhận yêu cầu pháp lý áp dụng cho AI | Q+S | POL-001, CTL-015, G0 | `project-profile.yaml` → `standards`; compliance-mapping; ma trận này | Một phần | Draft |
| GOVERN 1.2 | Đưa đặc tính AI đáng tin cậy vào chính sách, quy trình, thủ tục | Q+S | POL-001, POL-105, CTL-015 | `governance/policies/`; NFR "Minh bạch & giám sát con người" trong PRD | Một phần | Draft |
| GOVERN 1.3 | Mức độ hoạt động quản lý rủi ro tương xứng khẩu vị rủi ro | Q+S | POL-003, POL-005, CTL-002, RULE-005, RULE-006 | `project-profile.yaml` (Tier, profile); CI `validate-framework.sh --project` | Đủ | Draft |
| GOVERN 1.4 | Quy trình quản lý rủi ro minh bạch qua chính sách và kiểm soát theo ưu tiên rủi ro | Q | POL-007, G0, G3, G5 | quality-gates; gate records; CI policy rules | Đủ | Draft |
| GOVERN 1.5 | Giám sát liên tục, review định kỳ có vai trò và tần suất rõ | Q+S | CTL-011, G6 | `docs/metrics/` (dashboard), hồ sơ G6 hằng quý | Đủ | Draft |
| GOVERN 1.6 | Duy trì danh mục hệ thống AI | Q+S | CTL-001, GAP-005 | Approved AI Tools Register (công cụ trong SDLC); chưa có danh mục AI trong sản phẩm | Một phần | Draft |
| GOVERN 1.7 | Ngừng/loại bỏ hệ thống AI an toàn, không làm tăng rủi ro | Q+S | CTL-012, G7 | Decommission checklist (lifecycle 07) | Đủ | Draft |
| GOVERN 2.1 | Vai trò, trách nhiệm, kênh liên lạc về rủi ro AI được ghi rõ | Q+S | POL-006, AC-1, RULE-010 | roles-raci.md; `project.owners`; agent-contract §2 | Đủ | Draft |
| GOVERN 2.2 | Nhân sự và đối tác được đào tạo về quản lý rủi ro AI | Q | POL-110, CTL-014 | Training log; metrics `training_valid` | Đủ | Draft |
| GOVERN 2.3 | Lãnh đạo chịu trách nhiệm quyết định về rủi ro AI | Q+S | G0, POL-112 | G0 record (Sponsor là A); waiver có người duyệt | Đủ | Draft |
| GOVERN 3.1 | Quyết định rủi ro AI do đội ngũ đa dạng (nhân khẩu, chuyên môn) đưa ra | Q+S | — | — | Ngoài phạm vi | Draft |
| GOVERN 3.2 | Phân định vai trò con người trong giám sát và cấu hình người–AI | Q+S | POL-004, POL-006, POL-105, CTL-015 | autonomy-levels; agent contract; NFR giám sát con người (S) | Đủ | Draft |
| GOVERN 4.1 | Văn hoá phản biện, ưu tiên an toàn khi thiết kế, phát triển, dùng AI | Q | POL-105, POL-110 | Training log; review records | Một phần | Draft |
| GOVERN 4.2 | Ghi nhận rủi ro, tác động của AI và truyền đạt rộng rãi | Q+S | CTL-005, RSK-001 | `docs/risk-register.md`; threat model | Đủ | Draft |
| GOVERN 4.3 | Cho phép kiểm thử AI, phát hiện sự cố, chia sẻ thông tin | Q+S | CTL-009, CTL-011, POL-109 | `docs/evals/`; incident report; audit log | Đủ | Draft |
| GOVERN 5.1 | Thu thập, ưu tiên phản hồi bên ngoài về tác động cá nhân và xã hội | S | GAP-006 | — | Khoảng trống | Draft |
| GOVERN 5.2 | Cơ chế thường xuyên đưa ý kiến bên liên quan vào thiết kế | S | G1, GAP-006 | PRD (G1) — chưa có cơ chế định kỳ | Một phần | Draft |
| GOVERN 6.1 | Chính sách cho rủi ro AI bên thứ ba, kể cả xâm phạm sở hữu trí tuệ | Q+S | CTL-001, CTL-008, POL-108 | Approved AI Tools Register; license/SCA scan | Đủ | Draft |
| GOVERN 6.2 | Kế hoạch dự phòng khi dữ liệu/hệ thống AI bên thứ ba rủi ro cao gặp sự cố | Q+S | RSK-010, RSK-011, GAP-007 | Risk register (chưa có exit plan bắt buộc) | Một phần | Draft |

## MAP

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| MAP 1.1 | Hiểu và ghi nhận mục đích, bối cảnh, người dùng, tác động, giới hạn | Q+S | G0, G1, CTL-002 | Risk assessment §1; PRD | Đủ | Draft |
| MAP 1.2 | Đội ngũ liên ngành tham gia xác lập bối cảnh | Q+S | G0 | G0 record (Sponsor, Compliance, Security) | Một phần | Draft |
| MAP 1.3 | Ghi nhận sứ mệnh, mục tiêu của tổ chức với công nghệ AI | Q | POL-001 | AI Policy §1 | Đủ | Draft |
| MAP 1.4 | Xác định giá trị kinh doanh và bối cảnh sử dụng | S | G0, G1 | PRD; G0 record | Đủ | Draft |
| MAP 1.5 | Xác định và ghi nhận khẩu vị rủi ro AI của tổ chức | Q+S | POL-003, POL-005, CTL-002 | Risk assessment §5 (chấp nhận rủi ro còn lại) | Đủ | Draft |
| MAP 1.6 | Thu thập yêu cầu hệ thống từ bên liên quan, xét yếu tố xã hội–kỹ thuật | S | G1, CTL-004 | PRD; traceability matrix | Đủ | Draft |
| MAP 2.1 | Xác định nhiệm vụ và phương pháp AI (phân loại, sinh nội dung…) | S | CTL-015, G2 | Thiết kế (G2), PRD | Một phần | Draft |
| MAP 2.2 | Ghi nhận giới hạn tri thức của hệ thống và cách con người giám sát output | Q+S | CTL-015, POL-105 | NFR minh bạch & giám sát con người; review records | Đủ | Draft |
| MAP 2.3 | Ghi nhận vấn đề TEVV, tính hợp lệ của dữ liệu và thiết kế | S | CTL-009, G4 | Test plan; eval reports | Đủ | Draft |
| MAP 3.1 | Xem xét lợi ích tiềm năng của chức năng dự kiến | S | G0 | G0 record; PRD | Đủ | Draft |
| MAP 3.2 | Xem xét chi phí của lỗi AI (cả phi tiền tệ) so với khẩu vị rủi ro | Q+S | CTL-002, CTL-005 | Risk assessment; threat model | Đủ | Draft |
| MAP 3.3 | Xác định phạm vi ứng dụng mục tiêu theo năng lực hệ thống | S | G1, CTL-015 | PRD (phạm vi, giới hạn) | Đủ | Draft |
| MAP 3.4 | Đánh giá năng lực người vận hành, người sử dụng hệ thống | Q | POL-110, CTL-014 | Training log | Đủ | Draft |
| MAP 3.5 | Quy trình giám sát của con người được xác định, đánh giá, ghi nhận | Q+S | POL-004, POL-105, CTL-007, CTL-015 | Autonomy level; PR approvals; NFR giám sát | Đủ | Draft |
| MAP 4.1 | Ánh xạ rủi ro công nghệ và pháp lý của thành phần, dữ liệu bên thứ ba, kể cả sở hữu trí tuệ | Q+S | CTL-001, CTL-008, POL-108 | Register; SCA/license scan | Đủ | Draft |
| MAP 4.2 | Ghi nhận kiểm soát rủi ro nội bộ cho thành phần AI, kể cả bên thứ ba | Q+S | CTL-001, CTL-005, POL-006 | Register; threat model; agent contract | Đủ | Draft |
| MAP 5.1 | Ghi nhận khả năng xảy ra và mức độ của từng tác động (có lợi và có hại) | Q+S | CTL-002, RSK-001 | Risk assessment (L×I); risk register | Đủ | Draft |
| MAP 5.2 | Duy trì hoạt động tiếp nhận phản hồi về tác động | S | GAP-006 | — | Khoảng trống | Draft |

## MEASURE

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| MEASURE 1.1 | Chọn chỉ số cho các rủi ro quan trọng nhất; ghi nhận rủi ro chưa đo được | Q+S | CTL-011 | governance/metrics.md; dashboard (chỉ số "chưa tự động" được ghi rõ) | Đủ | Draft |
| MEASURE 1.2 | Định kỳ đánh giá lại tính phù hợp của chỉ số và hiệu quả kiểm soát | Q+S | CTL-011, G6 | Hồ sơ G6; metrics overrides | Đủ | Draft |
| MEASURE 1.3 | Người đánh giá độc lập và bên bị ảnh hưởng tham gia đánh giá rủi ro định kỳ | Q+S | GAP-009 | — | Khoảng trống | Draft |
| MEASURE 2.1 | Ghi nhận bộ test, chỉ số, công cụ dùng cho TEVV | Q+S | CTL-009 | Test plan; `evals/` (định dạng kết quả chung) | Đủ | Draft |
| MEASURE 2.2 | Đánh giá có người tham gia tuân thủ quy định bảo vệ và đại diện đúng quần thể | S | CTL-009 | Test plan | Một phần | Draft |
| MEASURE 2.3 | Đo hiệu năng trong điều kiện giống triển khai | S | CTL-009, G4 | Eval/test reports | Đủ | Draft |
| MEASURE 2.4 | Giám sát chức năng và hành vi khi vận hành | Q+S | CTL-011, G6 | Monitoring; audit log (Q) | Đủ | Draft |
| MEASURE 2.5 | Chứng minh tính hợp lệ, độ tin cậy; ghi nhận giới hạn khái quát hoá | S | CTL-009 | Eval reports | Một phần | Draft |
| MEASURE 2.6 | Đánh giá an toàn định kỳ; rủi ro còn lại trong ngưỡng; lỗi an toàn | Q+S | CTL-009, CTL-005, POL-107 | Eval; threat model; T4 chỉ advisory | Đủ | Draft |
| MEASURE 2.7 | Đánh giá và ghi nhận bảo mật, khả năng phục hồi | Q+S | CTL-005, CTL-008 | Threat model; SAST/DAST; eval prompt-injection | Đủ | Draft |
| MEASURE 2.8 | Xem xét rủi ro về minh bạch và trách nhiệm giải trình | Q+S | CTL-006, CTL-015 | AI Disclosure; AUR; NFR minh bạch | Đủ | Draft |
| MEASURE 2.9 | Giải thích, kiểm chứng mô hình; diễn giải output trong bối cảnh | S | CTL-015 | NFR minh bạch (G1); eval (G4) | Một phần | Draft |
| MEASURE 2.10 | Xem xét và ghi nhận rủi ro quyền riêng tư | Q+S | POL-002, CTL-003 | Data classification record; risk assessment §2 | Đủ | Draft |
| MEASURE 2.11 | Đánh giá và ghi nhận công bằng, thiên lệch | S | RSK-009, CTL-009 | Eval fairness (khi có thành phần AI) | Một phần | Draft |
| MEASURE 2.12 | Đánh giá tác động môi trường của huấn luyện và vận hành | S | GAP-008 | — | Khoảng trống | Draft |
| MEASURE 2.13 | Đánh giá hiệu quả của chỉ số và quy trình TEVV | Q+S | CTL-009 | `evals/selftest.sh` (eval phải bắt được đầu vào xấu); mutation score | Đủ | Draft |
| MEASURE 3.1 | Định kỳ nhận diện, theo dõi rủi ro hiện có, bất ngờ và mới nổi | Q+S | CTL-011, RSK-001 | Risk register; G6 | Đủ | Draft |
| MEASURE 3.2 | Cách theo dõi rủi ro khó đo hoặc chưa có chỉ số | Q+S | CTL-011 | metrics.md §3 (chỉ số chưa tự động, đo thủ công) | Một phần | Draft |
| MEASURE 3.3 | Kênh để người dùng và cộng đồng báo vấn đề, khiếu nại kết quả, đưa vào đánh giá | S | GAP-006 | — | Khoảng trống | Draft |
| MEASURE 4.1 | Cách đo gắn với bối cảnh triển khai, có ý kiến chuyên gia và người dùng | S | CTL-009, G4 | Test plan | Một phần | Draft |
| MEASURE 4.2 | Kết quả về độ tin cậy khi triển khai được chuyên gia kiểm chứng | S | CTL-011, G6 | Hồ sơ G6 | Một phần | Draft |
| MEASURE 4.3 | Ghi nhận cải thiện hoặc suy giảm hiệu năng dựa trên phản hồi và dữ liệu thực tế | Q+S | CTL-011 | Dashboard metrics (so sánh kỳ) | Một phần | Draft |

## MANAGE

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| MANAGE 1.1 | Quyết định hệ thống có đạt mục đích và được triển khai tiếp hay không | Q+S | G4, G5 | Gate record G4/G5 | Đủ | Draft |
| MANAGE 1.2 | Ưu tiên xử lý rủi ro theo tác động, khả năng xảy ra, nguồn lực | Q+S | CTL-002 | Risk register (L×I) | Đủ | Draft |
| MANAGE 1.3 | Lập và ghi nhận phương án xử lý rủi ro ưu tiên cao | Q+S | CTL-002, POL-112 | Risk register (kiểm soát); waiver (chấp nhận) | Đủ | Draft |
| MANAGE 1.4 | Ghi nhận rủi ro còn lại và công bố cho bên mua, người dùng cuối | S | CTL-015, G5 | Risk assessment §5; release notes | Một phần | Draft |
| MANAGE 2.1 | Cân nhắc nguồn lực và phương án không dùng AI để giảm rủi ro | Q+S | G0 | G0 record | Một phần | Draft |
| MANAGE 2.2 | Duy trì giá trị và độ tin cậy của hệ thống đã triển khai | Q+S | CTL-011, RSK-010 | Monitoring; regression evals | Đủ | Draft |
| MANAGE 2.3 | Ứng phó và phục hồi khi phát hiện rủi ro chưa biết trước | Q+S | POL-109, CTL-011 | Incident report; postmortem | Đủ | Draft |
| MANAGE 2.4 | Có trách nhiệm và cơ chế ngắt/vô hiệu hoá hệ thống dùng ngoài mục đích | Q+S | AC-9, POL-006, CTL-015 | Kill-switch trong agent contract (Q); NFR can thiệp con người (S) | Đủ | Draft |
| MANAGE 3.1 | Định kỳ giám sát rủi ro, lợi ích của AI bên thứ ba và áp dụng kiểm soát | Q+S | CTL-001 | Register (hết hạn duyệt, soát xét định kỳ) | Đủ | Draft |
| MANAGE 3.2 | Giám sát mô hình huấn luyện sẵn dùng trong phát triển | Q+S | CTL-001, RSK-010 | Register (pin version); regression evals | Đủ | Draft |
| MANAGE 4.1 | Kế hoạch giám sát sau triển khai: phản hồi, khiếu nại, loại bỏ, sự cố, quản lý thay đổi | Q+S | CTL-010, CTL-011, CTL-012, GAP-006 | G5–G7 records; chưa có kênh khiếu nại người dùng | Một phần | Draft |
| MANAGE 4.2 | Hoạt động cải tiến liên tục đo được trong các bản cập nhật | Q+S | CTL-011 | Metrics; retrospective; CHANGELOG framework | Đủ | Draft |
| MANAGE 4.3 | Thông báo sự cố, lỗi cho bên liên quan và cộng đồng bị ảnh hưởng; theo dõi và phục hồi | Q+S | POL-109, GAP-002 | Incident report §6 (thông báo bên ngoài còn `TODO(verify)`) | Một phần | Draft |
