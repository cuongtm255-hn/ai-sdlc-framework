# Ma trận NIST SSDF (SP 800-218 v1.1) ↔ AI-SDLC Framework

**Owner:** Security Champion / Compliance · **Trạng thái:** Draft — *chưa được Legal/Security xác nhận* · **Version:** 0.8.0

<!-- completeness: nist-ssdf-1.1 -->

- **Văn bản:** NIST SP 800-218, *Secure Software Development Framework (SSDF) Version 1.1*, 02/2022. Gồm 4 nhóm: PO Prepare the Organization, PS Protect the Software, PW Produce Well-Secured Software, RV Respond to Vulnerabilities.
- **Phạm vi ma trận:** 19 practice / 42 task đang hiệu lực. Các task PW.3.1, PW.3.2, PW.4.3, PW.4.5 và PW.5.2 được bản v1.1 ghi "Moved to" (đã chuyển sang task khác), nên không có dòng riêng.
- **Nguồn đã đối chiếu (2026-12-05):** bản PDF chính thức https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf (Table 1), trích văn bản trực tiếp từ PDF. Trang https://csrc.nist.gov/pubs/sp/800/218/final chưa có bản sửa đổi mới hơn v1.1.
- **Chưa ánh xạ:** SP 800-218A (*SSDF Community Profile* cho Generative AI và dual-use foundation model, bản final 07/2024). SP 800-218A bổ sung task cho sản phẩm **phát triển model**; đây là việc kế tiếp nếu dự án tự huấn luyện hoặc tinh chỉnh model.
- **Đối tượng:** SSDF chủ yếu áp dụng cho **Q** (quy trình phát triển). Ma trận cho biết framework (vốn tập trung vào việc dùng AI trong SDLC) đáp ứng SSDF tới đâu. Phần bảo mật hạ tầng chung (môi trường, endpoint) thuộc ISMS của tổ chức (ISO/IEC 27001).
- Cột "Yêu cầu" là **tóm tắt của người soạn**. Định dạng và quy trình xác nhận: [README](README.md).

## PO — Prepare the Organization

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| PO.1.1 | Xác định và duy trì yêu cầu bảo mật cho hạ tầng và quy trình phát triển | Q | POL-001, POL-007, CTL-003, RULE-011 | `governance/policies/`; policy rules trong CI; guard hook — mới phủ phần liên quan AI | Một phần | Draft |
| PO.1.2 | Xác định và duy trì yêu cầu bảo mật cho phần mềm do tổ chức phát triển | Q | G1, CTL-004, CTL-005 | NFR bảo mật trong PRD; traceability; threat model | Đủ | Draft |
| PO.1.3 | Truyền đạt yêu cầu bảo mật tới bên thứ ba cung cấp thành phần thương mại | Q | CTL-001 | Approved AI Tools Register (chỉ công cụ AI) — chưa có yêu cầu với nhà cung cấp thành phần khác | Một phần | Draft |
| PO.2.1 | Định nghĩa và định kỳ rà soát vai trò, trách nhiệm cho mọi phần của SDLC | Q | POL-006, RULE-010, AC-1 | roles-raci.md; `project.owners` (CI RULE-010); agent contract | Đủ | Draft |
| PO.2.2 | Đào tạo theo vai trò cho người tham gia phát triển an toàn; rà soát năng lực định kỳ | Q | POL-110, CTL-014 | Training log — nội dung tập trung vào dùng AI an toàn, chưa phủ lập trình an toàn nói chung | Một phần | Draft |
| PO.2.3 | Cam kết của lãnh đạo với phát triển an toàn và truyền đạt tới mọi người | Q | G0, POL-001 | G0 record (Sponsor là A); AI policy | Đủ | Draft |
| PO.3.1 | Chỉ định công cụ bắt buộc/khuyến nghị trong toolchain để giảm rủi ro | Q | CTL-008, RULE-008 | `adapters/<id>/adapter.yaml` (SAST, SCA, secret scan theo stack) | Đủ | Draft |
| PO.3.2 | Triển khai, vận hành, bảo trì công cụ và toolchain an toàn | Q | CTL-001, POL-101 | Approved AI Tools Register — chỉ phủ công cụ AI | Một phần | Draft |
| PO.3.3 | Cấu hình công cụ sinh artifact chứng minh việc thực hiện phát triển an toàn | Q | CTL-006, CTL-011, RULE-012 | Audit log hook; artifact CI; evidence index | Đủ | Draft |
| PO.4.1 | Định nghĩa tiêu chí kiểm tra bảo mật và theo dõi trong suốt SDLC | Q | POL-007, G3, G4 | Tiêu chí G3/G4 theo Tier; policy rules | Đủ | Draft |
| PO.4.2 | Thu thập và bảo vệ thông tin phục vụ tiêu chí | Q | CTL-011, POL-111 | `automation/metrics.py` → `docs/metrics/`; lưu giữ bằng chứng | Đủ | Draft |
| PO.5.1 | Tách biệt và bảo vệ từng môi trường phát triển | Q | — | Thuộc ISMS của tổ chức | Ngoài phạm vi | Draft |
| PO.5.2 | Bảo vệ và gia cố endpoint của người phát triển | Q | RULE-011, POL-103 | Guard hook trên máy chạy agent — phần còn lại thuộc ISMS | Một phần | Draft |

## PS — Protect the Software

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| PS.1.1 | Lưu trữ mọi dạng mã theo nguyên tắc tối thiểu quyền, chống sửa đổi trái phép | Q | POL-004, AC-9 | Agent không push/force-push khi chưa được duyệt; branch protection (ADOPTION-GUIDE) | Một phần | Draft |
| PS.2.1 | Cung cấp thông tin kiểm tra toàn vẹn (hash, chữ ký) cho bên nhận phần mềm | S | GAP-011 | — | Khoảng trống | Draft |
| PS.3.1 | Lưu trữ an toàn tệp và dữ liệu hỗ trợ của từng bản phát hành | Q | CTL-010, POL-111, GAP-011 | Release record; lưu giữ bằng chứng — chưa yêu cầu lưu trữ bản phát hành | Một phần | Draft |
| PS.3.2 | Thu thập, bảo vệ, chia sẻ dữ liệu nguồn gốc của mọi thành phần (vd. SBOM) | Q | G5, GAP-011 | SBOM là tiêu chí G5 — chưa có provenance/ký | Một phần | Draft |

## PW — Produce Well-Secured Software

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| PW.1.1 | Mô hình hoá rủi ro (threat/attack modeling, bề mặt tấn công) | Q | CTL-005, G2 | Threat model (bắt buộc T3+, có mối đe doạ LLM) | Đủ | Draft |
| PW.1.2 | Theo dõi yêu cầu bảo mật, rủi ro và quyết định thiết kế | Q | CTL-004, G2, RSK-002 | Traceability matrix; ADR; risk register | Đủ | Draft |
| PW.1.3 | Dùng tính năng/dịch vụ bảo mật chuẩn hoá thay vì tự xây | Q | G2 | Review thiết kế; `claude-rules.md` của adapter — chưa là tiêu chí rõ | Một phần | Draft |
| PW.2.1 | Người đủ năng lực, độc lập với thiết kế (và/hoặc công cụ tự động) review thiết kế | Q | G2, CTL-005, GAP-009 | G2 record — chưa yêu cầu reviewer độc lập | Một phần | Draft |
| PW.4.1 | Lấy và duy trì thành phần bên thứ ba an toàn | Q | CTL-008, POL-108, RSK-003 | SCA/license scan; kiểm tra dependency có tồn tại (chống package do AI bịa) | Đủ | Draft |
| PW.4.2 | Tự xây thành phần dùng chung an toàn khi bên thứ ba không đáp ứng | Q | CTL-007, CTL-008 | Review và scan như mã thường — chưa có quy định riêng cho thư viện nội bộ | Một phần | Draft |
| PW.4.4 | Kiểm tra thành phần mua/nguồn mở đáp ứng yêu cầu trong suốt vòng đời | Q | CTL-008, G3 | SCA trong CI (G3) | Đủ | Draft |
| PW.5.1 | Tuân thủ thực hành lập trình an toàn phù hợp ngôn ngữ và môi trường | Q | CTL-007, CTL-008, RSK-002 | `claude-rules.md` theo adapter; SAST; review | Đủ | Draft |
| PW.6.1 | Dùng compiler/interpreter/build tool có tính năng tăng bảo mật | Q | CTL-008, GAP-012 | Công cụ theo adapter — chưa có cấu hình build an toàn bắt buộc | Một phần | Draft |
| PW.6.2 | Xác định và áp dụng cấu hình build tool đã duyệt | Q | GAP-012 | — | Khoảng trống | Draft |
| PW.7.1 | Quyết định dùng code review và/hoặc code analysis, theo rủi ro | Q | CTL-007, G3 | Bảng review theo Tier ở G3 | Đủ | Draft |
| PW.7.2 | Thực hiện review/analysis theo chuẩn lập trình an toàn; ghi và phân loại vấn đề | Q | CTL-007, CTL-008, POL-105 | PR review; SAST report; `code-reviewer`/`security-reviewer` | Đủ | Draft |
| PW.8.1 | Quyết định có kiểm thử mã thực thi và loại kiểm thử nào | Q | CTL-009, G4 | Test plan; DAST cho T2+ | Đủ | Draft |
| PW.8.2 | Thiết kế, thực hiện, ghi nhận kiểm thử; phân loại phát hiện | Q | CTL-009, G4 | Test/eval report; G4 record | Đủ | Draft |
| PW.9.1 | Định nghĩa baseline cấu hình an toàn mặc định | S | GAP-012 | — | Khoảng trống | Draft |
| PW.9.2 | Áp dụng và tài liệu hoá cấu hình mặc định cho người quản trị | S | GAP-012 | — | Khoảng trống | Draft |

## RV — Respond to Vulnerabilities

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| RV.1.1 | Thu thập thông tin lỗ hổng từ người dùng, bên mua và nguồn công khai; điều tra báo cáo đáng tin | Q+S | CTL-008, CTL-011, GAP-010 | SCA theo dõi CVE của dependency — chưa có kênh tiếp nhận báo cáo bên ngoài | Một phần | Draft |
| RV.1.2 | Review/phân tích/kiểm thử mã để tìm lỗ hổng chưa phát hiện | Q | CTL-008 | SAST trong CI | Đủ | Draft |
| RV.1.3 | Chính sách công bố và khắc phục lỗ hổng; vai trò và quy trình kèm theo | S | GAP-010 | — | Khoảng trống | Draft |
| RV.2.1 | Phân tích từng lỗ hổng đủ để lập kế hoạch xử lý | Q | POL-109, CTL-011 | Incident report — chưa có quy trình riêng cho lỗ hổng | Một phần | Draft |
| RV.2.2 | Lập và thực hiện phương án xử lý rủi ro lỗ hổng | Q | CTL-010, CTL-013, POL-112 | Release/hotfix qua G5; waiver cho rủi ro được chấp nhận | Một phần | Draft |
| RV.3.1 | Phân tích nguyên nhân gốc của lỗ hổng | Q | CTL-011 | Mục nguyên nhân gốc trong incident report | Đủ | Draft |
| RV.3.2 | Phân tích nguyên nhân gốc theo thời gian để tìm khuôn mẫu | Q | CTL-011, G6 | Dashboard metrics; review G6 — chưa có chỉ số theo nhóm nguyên nhân | Một phần | Draft |
| RV.3.3 | Rà soát lỗ hổng tương tự để xoá cả lớp lỗ hổng | Q | CTL-008 | Có thể thêm luật SAST — chưa là bước bắt buộc sau sự cố | Một phần | Draft |
| RV.3.4 | Cập nhật quy trình SDLC để ngăn nguyên nhân gốc lặp lại | Q | G6, POL-001 | Review G6; thay đổi framework qua ADR + CHANGELOG | Một phần | Draft |
