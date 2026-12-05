# Ma trận EU AI Act ↔ AI-SDLC Framework

**Owner:** Compliance / Legal · **Trạng thái:** Draft — *chưa được Legal xác nhận* · **Version:** 0.8.0

<!-- completeness: eu-ai-act -->

- **Văn bản:**
  - Regulation (EU) 2024/1689 (Artificial Intelligence Act), có hiệu lực 01/08/2024. Đã được sửa đổi bởi **Regulation (EU) 2026/1744** ("Digital Omnibus on AI"), có hiệu lực 27/07/2026.
  - Bản hợp nhất có 113 điều cùng các điều chèn 4a, 60a, 75a–75d, và 14 phụ lục.
- **Nguồn đã đối chiếu (2026-12-05):**
  - Danh mục điều và tên điều từ AI Act Explorer: https://artificialintelligenceact.eu/ai-act-explorer/ và https://artificialintelligenceact.eu/ai-act-explorer/digital-omnibus/ .
  - Mốc áp dụng: Art. 113 trên explorer, cùng trang của Ủy ban châu Âu https://transition-pathways.europa.eu/adv-man/legislation/ai-act-digital-omnibus-high-risk-deadlines-postponed-machinery-carved-out .
  - **Chưa** đối chiếu bản Official Journal trên EUR-Lex (không tải được) → toàn bộ ma trận `TODO(verify)`, nhất là các điều do Omnibus thêm hoặc sửa.
- **Áp dụng khi nào:** khi dự án đưa hệ thống AI ra thị trường EU, hoặc output của hệ thống được dùng tại EU (Art. 2). Legal xác định trong `project-profile.yaml` → `standards`.
- **Vai trò:** phải xác định vai trò của tổ chức — provider, deployer, importer hay distributor.
  - Hầu hết nghĩa vụ thuộc nhóm **S** (sản phẩm có AI).
  - Với **Q**: công cụ AI lập trình (coding assistant) thường không phải hệ thống high-risk. Tổ chức dùng chúng là deployer và vẫn chịu nghĩa vụ AI literacy (Art. 4).

**Mốc áp dụng (sau Omnibus — `TODO(verify)` với Official Journal):**

| Nội dung | Từ ngày |
|---|---|
| Chương I–II (định nghĩa, AI literacy, thực hành bị cấm) | 02/02/2025 |
| Các điểm cấm mới do Omnibus thêm vào Art. 5 | 02/12/2026 |
| GPAI (Chương V), quản trị (Chương VII), chế tài (Chương XII), notified bodies (Chương III Mục 4) | 02/08/2025 |
| Quy định chung, kể cả nghĩa vụ minh bạch Art. 50 | 02/08/2026 |
| High-risk thuộc Annex III (Art. 6(2)) | 02/12/2027 |
| High-risk gắn với sản phẩm thuộc Annex I (Art. 6(1)) | 02/08/2028 |
| High-risk do cơ quan công quyền sử dụng (theo nguồn thứ cấp) | 02/08/2030 |

Cột "Yêu cầu" là **tóm tắt của người soạn**, không phải bản dịch chính thức. Các điều chỉ quy định nhiệm vụ của cơ quan EU hoặc quốc gia được gộp thành dải và ghi `Ngoài phạm vi`. Định dạng và quy trình xác nhận: [README](README.md).

## Chương I–II — Quy định chung, thực hành bị cấm

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| Art. 1 | Mục tiêu và đối tượng điều chỉnh của Đạo luật | — | — | — | Ngoài phạm vi | Draft |
| Art. 2 | Phạm vi: provider/deployer trong và ngoài EU khi output dùng tại EU; các loại trừ (quốc phòng, nghiên cứu…) | S | G0, CTL-015, POL-001 | `project-profile.yaml` → `standards` do Legal xác định ở G0 | Một phần | Draft |
| Art. 3 | Định nghĩa (hệ thống AI, provider, deployer, đưa ra thị trường, sửa đổi đáng kể…) | S | G0, CTL-015 | Risk assessment §3 (sản phẩm có AI) — glossary chưa có định nghĩa của Act | Một phần | Draft |
| Art. 4 | AI literacy: provider và deployer bảo đảm nhân sự liên quan có hiểu biết đủ về AI | Q+S | POL-110, CTL-014 | Training log — phủ người dùng AI trong SDLC; chưa phủ người vận hành hệ thống AI của sản phẩm | Một phần | Draft |
| Art. 4a | Điều kiện xử lý dữ liệu đặc biệt để phát hiện và sửa thiên lệch (do Omnibus thêm — `TODO(verify)`) | S | POL-002, RSK-009 | Data classification D3; eval bias | Một phần | Draft |
| Art. 5 | Cấm một số thực hành AI (thao túng, khai thác điểm yếu, chấm điểm xã hội, nhận dạng sinh trắc từ xa thời gian thực… và các điểm Omnibus thêm từ 02/12/2026) | S | CTL-015, POL-107, G0 | Risk assessment §3 — chưa có checklist loại trừ thực hành bị cấm ở G0 | Một phần | Draft |

## Chương III — Hệ thống AI rủi ro cao

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| Art. 6 | Quy tắc phân loại high-risk (Annex I sản phẩm; Annex III lĩnh vực) và ngoại lệ có ghi nhận | S | CTL-015, CTL-002 | Risk tiering §3 — phân loại theo Act còn `TODO(verify)` với Legal | Một phần | Draft |
| Art. 7 | Ủy ban sửa đổi Annex III | — | — | — | Ngoài phạm vi | Draft |
| Art. 8 | Hệ thống high-risk phải đáp ứng các yêu cầu Mục 2 | S | CTL-015, GAP-015 | — | Một phần | Draft |
| Art. 9 | Hệ thống quản lý rủi ro lặp lại suốt vòng đời, kiểm thử theo mục đích sử dụng | S | CTL-002, CTL-005, CTL-009, G2, G6 | Risk register; threat model; eval; review G6 | Một phần | Draft |
| Art. 10 | Quản trị dữ liệu huấn luyện/kiểm định/kiểm thử: chất lượng, đại diện, thiên lệch | S | CTL-003, RSK-009, GAP-018 | Data classification; eval bias — chưa quản trị dữ liệu huấn luyện | Một phần | Draft |
| Art. 11 | Tài liệu kỹ thuật theo Annex IV, lập trước khi đưa ra thị trường | S | G2, GAP-015 | ADR, thiết kế — chưa theo cấu trúc Annex IV | Một phần | Draft |
| Art. 12 | Tự động ghi log sự kiện suốt vòng đời để truy vết | S | CTL-015, CTL-011 | NFR ghi log (CTL-015) | Một phần | Draft |
| Art. 13 | Minh bạch và hướng dẫn sử dụng cho deployer | S | CTL-015, GAP-015 | — | Một phần | Draft |
| Art. 14 | Thiết kế để con người giám sát hiệu quả, có thể can thiệp/dừng | S | CTL-015, POL-107 | NFR "Minh bạch & giám sát con người" (G1); thiết kế (G2) | Một phần | Draft |
| Art. 15 | Độ chính xác, bền vững, an ninh mạng (kể cả tấn công riêng cho AI) | S | CTL-005, CTL-008, CTL-009 | Threat model mối đe doạ LLM; eval accuracy/safety; SAST/DAST | Một phần | Draft |
| Art. 16 | Nghĩa vụ của provider high-risk (tổng hợp: đáp ứng yêu cầu, QMS, tài liệu, log, đánh giá sự phù hợp, đăng ký, khắc phục) | S | CTL-015, GAP-015 | — | Một phần | Draft |
| Art. 17 | Hệ thống quản lý chất lượng (QMS) bằng văn bản | S | POL-001, POL-007, GAP-015 | Framework này là một phần QMS — chưa phủ các mục riêng của Art. 17 | Một phần | Draft |
| Art. 18 | Lưu tài liệu 10 năm sau khi đưa ra thị trường | S | POL-111, GAP-015 | POL-111 mặc định tối thiểu 3 năm — **phải nâng lên** khi Act áp dụng (`TODO(verify)` thời hạn) | Một phần | Draft |
| Art. 19 | Lưu log tự động trong thời hạn phù hợp (tối thiểu 6 tháng — `TODO(verify)`) | S | CTL-011, POL-111 | Giám sát vận hành (G6) | Một phần | Draft |
| Art. 20 | Hành động khắc phục khi không phù hợp; thông báo cho bên liên quan | S | CTL-010, POL-109, GAP-016 | Rollback, incident report — chưa có bước thông báo theo Act | Một phần | Draft |
| Art. 21 | Hợp tác, cung cấp thông tin cho cơ quan có thẩm quyền | — | — | Nghĩa vụ của tổ chức (Legal) | Ngoài phạm vi | Draft |
| Art. 22–24 | Đại diện được ủy quyền; nghĩa vụ của importer, distributor | — | — | — | Ngoài phạm vi | Draft |
| Art. 25 | Trách nhiệm theo chuỗi giá trị: bên sửa đổi đáng kể hoặc gắn nhãn của mình trở thành provider | S | CTL-001, CTL-015 | Approved AI Tools Register (model bên thứ ba) — chưa có tiêu chí "sửa đổi đáng kể" | Một phần | Draft |
| Art. 26 | Nghĩa vụ deployer: dùng theo hướng dẫn, người giám sát đủ năng lực, giám sát vận hành, lưu log, thông báo người lao động | S | CTL-015, CTL-011, POL-107, POL-110 | NFR giám sát; G6; training | Một phần | Draft |
| Art. 27 | Đánh giá tác động tới quyền cơ bản (FRIA) cho một số deployer | S | GAP-017 | — | Khoảng trống | Draft |
| Art. 28–39 | Cơ quan thông báo và tổ chức đánh giá sự phù hợp (notified bodies) | — | — | — | Ngoài phạm vi | Draft |
| Art. 40–42 | Tiêu chuẩn hài hoà, đặc tả chung, giả định phù hợp | S | — | Dùng làm căn cứ khi có tiêu chuẩn hài hoà — Legal theo dõi | Ngoài phạm vi | Draft |
| Art. 43 | Thủ tục đánh giá sự phù hợp (kiểm soát nội bộ hoặc qua notified body) | S | GAP-015 | — | Khoảng trống | Draft |
| Art. 44–46 | Chứng chỉ, nghĩa vụ thông tin của notified body, miễn trừ thủ tục | — | — | — | Ngoài phạm vi | Draft |
| Art. 47–49 | Tuyên bố hợp quy EU, dấu CE, đăng ký vào cơ sở dữ liệu EU | S | GAP-015 | — | Khoảng trống | Draft |

## Chương IV–V — Minh bạch; mô hình AI đa dụng (GPAI)

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| Art. 50 | Minh bạch: báo người dùng đang tương tác với AI; đánh dấu nội dung tổng hợp (máy đọc được); công bố deepfake, văn bản AI về vấn đề công cộng | S | CTL-015, G1, G4 | NFR minh bạch (G1); kiểm thử (G4) — chưa có yêu cầu đánh dấu máy đọc được | Một phần | Draft |
| Art. 51–56 | Nghĩa vụ của provider mô hình GPAI (tài liệu kỹ thuật, bản quyền, tóm tắt dữ liệu huấn luyện, rủi ro hệ thống, codes of practice) | S | — | Chỉ áp dụng nếu tổ chức phát triển hoặc sửa đổi đáng kể GPAI model — Legal xác định | Ngoài phạm vi | Draft |

## Chương VI–XIII — Hỗ trợ đổi mới, quản trị, giám sát, chế tài, điều khoản cuối

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| Art. 57–63 | Sandbox quản lý; kiểm thử thực địa ngoài sandbox, đồng ý tham gia; hỗ trợ SME | — | — | Nếu dự án kiểm thử high-risk trong điều kiện thực tế: Legal xử lý riêng | Ngoài phạm vi | Draft |
| Art. 60a | Kiểm thử thực địa hệ thống high-risk thuộc Annex I Mục B (do Omnibus thêm — `TODO(verify)`) | — | — | — | Ngoài phạm vi | Draft |
| Art. 64–70 | Quản trị: AI Office, AI Board, diễn đàn tư vấn, hội đồng khoa học, cơ quan quốc gia | — | — | — | Ngoài phạm vi | Draft |
| Art. 71 | Cơ sở dữ liệu EU cho hệ thống high-risk thuộc Annex III | — | — | Nghĩa vụ đăng ký ở Art. 49 | Ngoài phạm vi | Draft |
| Art. 72 | Provider giám sát sau khi đưa ra thị trường theo kế hoạch bằng văn bản | S | CTL-011, G6, GAP-016 | Giám sát vận hành, drift (G6) — chưa có kế hoạch theo Act | Một phần | Draft |
| Art. 73 | Báo cáo sự cố nghiêm trọng cho cơ quan giám sát thị trường trong thời hạn luật định (15 ngày; ngắn hơn với một số trường hợp — `TODO(verify)`) | S | POL-109, GAP-016 | POL-109 chỉ quy định báo nội bộ 24h | Khoảng trống | Draft |
| Art. 74–84 | Giám sát thị trường, thủ tục với hệ thống có rủi ro, bảo vệ thông tin mật | — | — | — | Ngoài phạm vi | Draft |
| Art. 75a–75d | Quyền giám sát, cam kết, chế tài của AI Office (do Omnibus thêm — `TODO(verify)`) | — | — | — | Ngoài phạm vi | Draft |
| Art. 85 | Quyền khiếu nại với cơ quan giám sát thị trường | — | — | — | Ngoài phạm vi | Draft |
| Art. 86 | Quyền được giải thích quyết định cá nhân dựa trên output của hệ thống high-risk | S | POL-107, CTL-015, GAP-006 | Con người thẩm định quyết định có hiệu lực pháp lý (POL-107) — chưa có kênh yêu cầu giải thích | Một phần | Draft |
| Art. 87 | Báo cáo vi phạm và bảo vệ người tố giác | — | — | Áp dụng Directive (EU) 2019/1937 — tổ chức | Ngoài phạm vi | Draft |
| Art. 88–94 | Giám sát và thực thi đối với provider GPAI | — | — | — | Ngoài phạm vi | Draft |
| Art. 95–96 | Bộ quy tắc ứng xử tự nguyện; hướng dẫn của Ủy ban | — | — | Legal theo dõi hướng dẫn của Ủy ban | Ngoài phạm vi | Draft |
| Art. 97–98 | Ủy quyền lập pháp; thủ tục ủy ban | — | — | — | Ngoài phạm vi | Draft |
| Art. 99 | Chế tài: tối đa 35 triệu EUR/7% doanh thu (thực hành bị cấm), 15 triệu/3% (nghĩa vụ khác), 7,5 triệu/1% (thông tin sai) — `TODO(verify)` | — | — | Ghi vào risk assessment khi Act áp dụng | Ngoài phạm vi | Draft |
| Art. 100–101 | Phạt với cơ quan EU; phạt provider GPAI | — | — | — | Ngoài phạm vi | Draft |
| Art. 102–110 | Sửa đổi các văn bản EU khác | — | — | — | Ngoài phạm vi | Draft |
| Art. 111 | Hệ thống AI và GPAI đã đưa ra thị trường trước ngày áp dụng: điều kiện chuyển tiếp | S | CTL-015, G0 | Legal xác định hệ thống hiện có thuộc diện chuyển tiếp | Một phần | Draft |
| Art. 112 | Đánh giá và rà soát Đạo luật | — | — | — | Ngoài phạm vi | Draft |
| Art. 113 | Hiệu lực và các mốc áp dụng | — | — | Bảng mốc ở đầu file | Ngoài phạm vi | Draft |
