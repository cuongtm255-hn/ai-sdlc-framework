# Ma trận tuân thủ theo điều khoản

**Owner:** Compliance / Legal · **Trạng thái:** Draft — *chưa được Legal xác nhận* · **Version:** 0.11.0

Thư mục này ánh xạ **từng điều khoản** của chuẩn/văn bản pháp luật tới control của framework, bổ sung cho bảng mức chủ đề ở [compliance-mapping.md](../compliance-mapping.md). Mọi dòng do người soạn (kể cả AI) tạo ra đều ở trạng thái **Draft** cho tới khi Legal/Compliance xác nhận bằng biên bản ([compliance-review template](../../templates/compliance-review.template.md)). Ma trận là **chỉ dẫn**, không phải ý kiến pháp lý.

## 1. Danh sách ma trận

| Ma trận | Văn bản | Nguồn đã đối chiếu | Trạng thái |
|---|---|---|---|
| [nist-ai-rmf.md](nist-ai-rmf.md) | NIST AI RMF 1.0 (NIST AI 100-1), 72 subcategory | Bản PDF chính thức NIST AI 100-1 + AI RMF Playbook | Draft |
| [vn-bvdlcn-2025.md](vn-bvdlcn-2025.md) | Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 (39 điều); Nghị định 356/2025/NĐ-CP | Luật: bản PDF chính thức trên Cổng TTĐT Chính phủ. Nghị định: **chưa** đối chiếu bản chính thức — `TODO(verify)` | Draft |
| [nist-ssdf.md](nist-ssdf.md) | NIST SP 800-218 SSDF v1.1, 19 practice / 42 task | Bản PDF chính thức NIST SP 800-218 (Table 1) | Draft |
| [owasp-llm-agentic.md](owasp-llm-agentic.md) | OWASP Top 10 for LLM Applications 2025 + OWASP Top 10 for Agentic Applications 2026 | Trang chính thức genai.owasp.org (danh mục); nội dung từng mục: `TODO(verify)` | Draft |
| [eu-ai-act.md](eu-ai-act.md) | EU AI Act — Regulation (EU) 2024/1689, đã sửa bởi Regulation (EU) 2026/1744 (Digital Omnibus) | AI Act Explorer (artificialintelligenceact.eu) — **chưa** đối chiếu Official Journal: `TODO(verify)` | Draft |
| [iso-iec-42001.md](iso-iec-42001.md) | ISO/IEC 42001:2023 — điều 4–10 và Annex A (38 control) | **Nguồn thứ cấp** (bản chuẩn có bản quyền, chưa có bản chính thức để đối chiếu): `TODO(verify)` toàn bộ | Draft |

Kế tiếp (chưa làm): Luật An ninh mạng, Luật Công nghiệp công nghệ số, GDPR, SP 800-218A (hồ sơ GenAI của SSDF).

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

Kiểm tra tự động: `python automation/compliance-check.py` (chạy trong `validate-framework.sh`) — ID tồn tại, giá trị cột hợp lệ, `Khoảng trống` có GAP, `Legal-reviewed` có biên bản, mỗi ma trận khai báo `<!-- completeness: ... -->` phải đủ điều khoản của văn bản và không có mã lạ (NIST AI RMF 72 subcategory, Luật 91 Điều 1–39, SSDF 42 task, OWASP LLM/Agentic 10+10 mục, EU AI Act Art. 1–113 + điều chèn, ISO/IEC 42001 điều 4–10 + 38 control).

## 3. Quy trình xác nhận
1. Người soạn (Compliance analyst, có thể dùng AI hỗ trợ — POL-104) cập nhật ma trận, giữ `Draft`, ghi `TODO(verify)` ở chỗ chưa chắc.
2. Legal/Compliance review theo [template](../../templates/compliance-review.template.md), lưu biên bản `reviews/REV-YYYY-NNN.md`, đổi cột Xác nhận của các dòng đã duyệt.
3. **Review lại** khi: văn bản được sửa đổi/thay thế, control của framework đổi ID/nội dung, hoặc tối thiểu 12 tháng/lần.
4. Dự án dùng ma trận đã `Legal-reviewed` làm chỉ dẫn; Legal của dự án vẫn quyết định văn bản nào áp dụng cho dự án (`project-profile.yaml` → `standards`).

## 4. Khoảng trống (GAP)

Điều khoản chưa có control nào đáp ứng đầy đủ. Mỗi GAP cần AI Governance Board quyết định: thêm control (ADR + CHANGELOG), hoặc ghi nhận là trách nhiệm ngoài framework. GAP có đề xuất xử lý vẫn **mở** (các dòng ma trận giữ nguyên GAP) cho tới khi ADR được chấp nhận và Legal xác nhận lại các dòng liên quan.

| ID | Khoảng trống | Nguồn | Đề xuất (chưa quyết định) |
|---|---|---|---|
| GAP-001 | Đưa dữ liệu cá nhân vào dịch vụ AI đặt ở nước ngoài là **chuyển dữ liệu cá nhân xuyên biên giới** → cần hồ sơ đánh giá tác động chuyển DLCN xuyên biên giới gửi cơ quan chuyên trách trong 60 ngày. Framework chưa buộc kiểm tra điều này khi duyệt công cụ AI | Luật 91 Đ20.1.c, Đ20.2 | Thêm cột "có DLCN / vị trí xử lý / hồ sơ ĐGTĐ xuyên biên giới" vào Approved AI Tools Register; tiêu chí G0 **→ Đề xuất xử lý: [ADR-0005](../../docs/adr/0005-close-priority-compliance-gaps.md) (Proposed), CTL-017 §6 + CTL-001** |
| GAP-002 | Thông báo vi phạm cho cơ quan chuyên trách chậm nhất **72 giờ**; POL-109 chỉ quy định báo nội bộ 24 giờ, incident template để `TODO(verify)` | Luật 91 Đ23.1 | Bổ sung bước thông báo pháp lý 72h vào incident report và POL-109 **→ Đề xuất xử lý: [ADR-0005](../../docs/adr/0005-close-priority-compliance-gaps.md) (Proposed), CTL-019** |
| GAP-003 | Hồ sơ **đánh giá tác động xử lý DLCN** (60 ngày, cập nhật 6 tháng khi thay đổi) chưa là tiêu chí gate | Luật 91 Đ21, Đ22 | Thêm vào tiêu chí G0/G2 khi `max_data_class` ≥ D2 có dữ liệu cá nhân; nhắc review 6 tháng ở G6 **→ Đề xuất xử lý: [ADR-0005](../../docs/adr/0005-close-priority-compliance-gaps.md) (Proposed), CTL-017 §5** |
| GAP-004 | Xử lý DLCN bằng AI phải **phân loại theo mức độ rủi ro** — framework có Risk Tier cho thay đổi phần mềm và CTL-015 cho sản phẩm AI, nhưng chưa có thang phân loại riêng cho xử lý DLCN bằng AI | Luật 91 Đ30.4 | Mở rộng risk-tiering §3 (sản phẩm AI) với tiêu chí DLCN; chờ quy định chi tiết của Chính phủ (`TODO(verify)` Nghị định 356) |
| GAP-005 | Chưa có **danh mục hệ thống AI trong sản phẩm** (chỉ có danh mục công cụ AI dùng trong SDLC) | NIST GOVERN 1.6 | Thêm template AI system inventory cho dự án `contains_ai_component: true` **→ Đề xuất xử lý: [ADR-0005](../../docs/adr/0005-close-priority-compliance-gaps.md) (Proposed), CTL-016** |
| GAP-006 | Chưa có **kênh phản hồi/khiếu nại** của người dùng cuối và cộng đồng bị ảnh hưởng về sản phẩm AI, và cơ chế đưa phản hồi vào đánh giá | NIST GOVERN 5.1, 5.2, MEASURE 3.3 | Yêu cầu NFR ở G1 và chỉ số ở G6 cho sản phẩm có AI |
| GAP-007 | Chưa bắt buộc **kế hoạch dự phòng/thoát** khi công cụ, model hoặc dữ liệu AI bên thứ ba lỗi hoặc ngừng | NIST GOVERN 6.2 | Thêm mục exit/contingency plan vào Approved AI Tools Register và risk assessment **→ Đề xuất xử lý: [ADR-0005](../../docs/adr/0005-close-priority-compliance-gaps.md) (Proposed), CTL-001 (kế hoạch thoát)** |
| GAP-008 | Chưa đánh giá **tác động môi trường** của huấn luyện/vận hành AI | NIST MEASURE 2.12 | Tuỳ chọn; ghi nhận là ngoài phạm vi nếu tổ chức không có yêu cầu |
| GAP-009 | Chưa có hướng dẫn **người được kiểm tra độc lập** (ngoài đội dự án) tham gia đánh giá rủi ro định kỳ | NIST MEASURE 1.3 | Cho T3/T4: reviewer độc lập ở G2/G4 (có thể là `security-reviewer` + người ngoài nhóm) |
| GAP-010 | Chưa có **chính sách tiếp nhận và công bố lỗ hổng** (VDP, đầu mối bảo mật, quy trình xử lý báo cáo từ bên ngoài) cho phần mềm đã phát hành | SSDF RV.1.1, RV.1.3 | Thêm mục VDP vào lifecycle 06 và tiêu chí G5 cho sản phẩm phát hành ra ngoài **→ Đề xuất xử lý: [ADR-0007](../../docs/adr/0007-close-technical-security-gaps.md) (Proposed), CTL-020** |
| GAP-011 | Chưa bắt buộc **toàn vẹn bản phát hành**: ký số/hash cho người nhận kiểm tra, lưu trữ bản phát hành và dữ liệu nguồn gốc (provenance) — G5 mới có SBOM | SSDF PS.2.1, PS.3.1, PS.3.2 | Thêm tiêu chí ký/hash + lưu trữ release vào G5; adapter nêu công cụ ký theo stack **→ Đề xuất xử lý: [ADR-0007](../../docs/adr/0007-close-technical-security-gaps.md) (Proposed), CTL-010 (release_integrity) — framework tự áp dụng: tag + checksum + SBOM** |
| GAP-012 | Chưa có **cấu hình an toàn mặc định** (secure baseline) cho sản phẩm và cấu hình build/compiler an toàn được duyệt | SSDF PW.6.1, PW.6.2, PW.9.1, PW.9.2 | Adapter khai báo cờ build an toàn và baseline cấu hình; kiểm tra ở G2/G3 **→ Đề xuất xử lý: [ADR-0007](../../docs/adr/0007-close-technical-security-gaps.md) (Proposed), CTL-021 (secure_defaults)** |
| GAP-013 | Chưa giới hạn **tiêu thụ tài nguyên** của LLM: rate limit, quota, trần chi phí cho tính năng AI trong sản phẩm và cho agent trong SDLC | OWASP LLM10 | NFR bắt buộc ở G1 cho `contains_ai_component`; trần chi phí/phiên trong Approved AI Tools Register **→ Đề xuất xử lý: [ADR-0005](../../docs/adr/0005-close-priority-compliance-gaps.md) (Proposed), CTL-001 (trần chi phí) + NFR G1** |
| GAP-014 | Chưa có yêu cầu riêng cho **RAG / vector store**: phân quyền theo người dùng khi truy xuất, cô lập tenant, kiểm soát nguồn dữ liệu được nhúng | OWASP LLM08 | Thêm mối đe doạ TM-006 vào threat-model template; tiêu chí G2 khi dùng RAG **→ Đề xuất xử lý: [ADR-0007](../../docs/adr/0007-close-technical-security-gaps.md) (Proposed), CTL-005 (TM-006)** |
| GAP-015 | Chưa có **bộ hồ sơ tuân thủ cho hệ thống AI rủi ro cao** theo EU AI Act: hệ thống quản lý chất lượng, tài liệu kỹ thuật (Annex IV), đánh giá sự phù hợp, tuyên bố EU, CE, đăng ký | EU AI Act Art. 8, 11, 16–17, 43, 47–49; ISO/IEC 42001 A.6.2.7 | Domain/regulatory pack "eu-ai-act-high-risk" (chỉ thêm kiểm soát, P10) khi Legal xác định sản phẩm là high-risk |
| GAP-016 | Chưa có **kế hoạch giám sát sau khi đưa ra thị trường** và **báo cáo sự cố nghiêm trọng** cho cơ quan giám sát thị trường theo EU AI Act (khác báo nội bộ 24h của POL-109) | EU AI Act Art. 20, 72, 73; ISO/IEC 42001 A.8.4 | Gộp với GAP-002 thành một bước "thông báo pháp lý" trong incident report, thời hạn theo luật áp dụng (`TODO(verify)`) **→ Đề xuất xử lý: [ADR-0005](../../docs/adr/0005-close-priority-compliance-gaps.md) (Proposed), CTL-019 (phần báo sự cố; kế hoạch giám sát sau thị trường chưa xử lý)** |
| GAP-017 | Chưa có **đánh giá tác động của hệ thống AI** tới cá nhân, nhóm người và xã hội (khác risk assessment dự án và ĐGTĐ xử lý DLCN) | ISO/IEC 42001 6.1.4, 8.4, A.5.2–A.5.5; EU AI Act Art. 27 (FRIA) | Template AI impact assessment, bắt buộc ở G1/G2 cho sản phẩm có AI tác động tới con người **→ Đề xuất xử lý: [ADR-0005](../../docs/adr/0005-close-priority-compliance-gaps.md) (Proposed), CTL-017** |
| GAP-018 | Chưa quản trị **dữ liệu dùng cho AI** (huấn luyện, tinh chỉnh, đánh giá, RAG, bộ nhớ agent): nguồn thu thập, chất lượng, nguồn gốc, chuẩn bị, chống đầu độc | ISO/IEC 42001 A.7.2–A.7.6; EU AI Act Art. 10; OWASP LLM04, ASI06 | Thêm "data card" cho mỗi tập dữ liệu AI vào G2/G4; liên kết data classification **→ Đề xuất xử lý: [ADR-0005](../../docs/adr/0005-close-priority-compliance-gaps.md) (Proposed), CTL-018** |
| GAP-019 | Agent chưa có **danh tính và quyền riêng**: chạy bằng credential của người dùng, chưa có token ngắn hạn theo tác vụ, chưa kiểm soát trao đổi giữa các agent | OWASP ASI03, ASI07 | Mở rộng Agent Contract (AC-2/AC-9): credential riêng, tối thiểu quyền, hết hạn theo phiên; ghi vào audit log **→ Đề xuất xử lý: [ADR-0007](../../docs/adr/0007-close-technical-security-gaps.md) (Proposed), POL-006 §4** |
