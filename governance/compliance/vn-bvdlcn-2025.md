# Ma trận Luật Bảo vệ dữ liệu cá nhân 2025 ↔ AI-SDLC Framework

**Owner:** Compliance / Legal · **Trạng thái:** Draft — *chưa được Legal xác nhận* · **Version:** 0.7.0

<!-- completeness: vn-91-2025 -->

- **Văn bản chính:** Luật Bảo vệ dữ liệu cá nhân số **91/2025/QH15**, Quốc hội thông qua 26/06/2025, **hiệu lực 01/01/2026** (Điều 38); 5 chương, 39 điều.
- **Văn bản hướng dẫn:** Nghị định **356/2025/NĐ-CP** (theo các nguồn thứ cấp: ban hành 31/12/2025, hiệu lực 01/01/2026, **thay thế Nghị định 13/2023/NĐ-CP**). Chưa đối chiếu được bản chính thức → mọi dòng của Nghị định ở §3 là `TODO(verify)`.
- **Nguồn đã đối chiếu (2026-12-05):** toàn văn Luật từ bản PDF chính thức trên Cổng TTĐT Chính phủ — https://vanban.chinhphu.vn/?pageid=27160&docid=214590&classid=1&typegroupid=3 (file đính kèm `91qh.signed.pdf`). Nghị định 356: chỉ đọc được bài phân tích thứ cấp (luatvietnam.vn) — chưa dùng làm căn cứ.
- **Đối tượng:** tổ chức phát triển/vận hành phần mềm là *bên kiểm soát* hoặc *bên xử lý* dữ liệu cá nhân. Với framework, hai điểm chạm chính: **(Q)** đội dự án đưa dữ liệu cá nhân vào công cụ AI khi phát triển — đó là một hoạt động *xử lý* (Đ2.6), có thể là *chuyển giao* cho bên xử lý (Đ17) và *chuyển xuyên biên giới* (Đ20.1.c); **(S)** sản phẩm xử lý dữ liệu cá nhân, đặc biệt bằng AI (Đ30).
- Cột "Yêu cầu" là tóm tắt của người soạn, **không thay thế văn bản**. Định dạng và quy trình xác nhận: [README](README.md).

## 1. Luật 91/2025/QH15

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| Đ1 | Phạm vi: cả tổ chức nước ngoài trực tiếp xử lý DLCN của công dân Việt Nam | Q+S | G0 | G0 record: Legal xác định văn bản áp dụng (`standards`) | Một phần | Draft |
| Đ2 | Định nghĩa DLCN cơ bản/nhạy cảm (danh mục do Chính phủ ban hành); DLCN đã khử nhận dạng không còn là DLCN; xử lý gồm cả thu thập, phân tích, chuyển giao | Q+S | POL-002 | data-classification: PII thường → D2, PII nhạy cảm → D3 (cần đối chiếu danh mục của Nghị định — §3) | Một phần | Draft |
| Đ3 | Nguyên tắc: đúng phạm vi, mục đích; chính xác; lưu trữ trong thời gian phù hợp; biện pháp thể chế–kỹ thuật–con người đồng bộ | Q+S | POL-002, POL-103, CTL-003, CTL-012 | Data classification record; decommission checklist | Một phần | Draft |
| Đ4 | Quyền của chủ thể (biết, đồng ý/rút, xem, sửa, xoá, hạn chế, phản đối, khiếu nại); bên kiểm soát thực hiện yêu cầu trong thời hạn luật định | S | G1 | NFR Privacy trong PRD | Một phần | Draft |
| Đ5 | Quan hệ với luật khác; đánh giá tác động theo Luật này thay cho đánh giá rủi ro theo pháp luật về dữ liệu | — | — | — | Ngoài phạm vi | Draft |
| Đ6 | Hợp tác quốc tế về bảo vệ DLCN | — | — | — | Ngoài phạm vi | Draft |
| Đ7 | Hành vi bị cấm: xử lý trái pháp luật, mua bán DLCN, chiếm đoạt, cố ý làm lộ/mất DLCN | Q+S | POL-103, CTL-003, RSK-001 | Hook `guard.sh` chặn đọc secrets; data classification theo kênh AI; secret scan | Một phần | Draft |
| Đ8 | Chế tài: phạt tối đa 5% doanh thu năm trước với vi phạm chuyển DLCN xuyên biên giới; 10 lần khoản thu với mua bán DLCN; 3 tỷ đồng với vi phạm khác (tổ chức) | Q+S | RSK-012 | Risk register: dùng làm căn cứ chấm Impact | Ngoài phạm vi | Draft |
| Đ9 | Đồng ý chỉ hiệu lực khi tự nguyện, biết rõ loại dữ liệu, mục đích, bên xử lý; từng mục đích; im lặng không phải đồng ý; kiểm chứng được | S | G1 | NFR Privacy (luồng đồng ý) | Một phần | Draft |
| Đ10 | Chủ thể được rút đồng ý, yêu cầu hạn chế xử lý; bên kiểm soát thực hiện và buộc bên xử lý thực hiện | S | G1 | NFR Privacy | Một phần | Draft |
| Đ11 | Thu thập DLCN phải có đồng ý trước, trừ trường hợp luật định | S | G1 | NFR Privacy | Một phần | Draft |
| Đ12 | Dữ liệu đã mã hoá vẫn là DLCN; bên xử lý quyết định mã hoá phù hợp | Q+S | POL-002, CTL-005 | Threat model (mã hoá khi lưu/truyền) | Một phần | Draft |
| Đ13 | Chỉnh sửa DLCN theo yêu cầu, bảo đảm chính xác; thông báo nếu không sửa được | S | G1 | NFR Privacy | Một phần | Draft |
| Đ14 | Xoá/huỷ an toàn, chống khôi phục trái phép; khử nhận dạng phải giám sát chặt, không tái nhận dạng | Q+S | POL-002, CTL-012, DP-HLT-002 | Quy tắc 3 data-classification (dữ liệu test cho AI phải khử định danh/tổng hợp); decommission checklist | Một phần | Draft |
| Đ15 | Cung cấp DLCN cho chủ thể hoặc bên khác khi có đồng ý | S | G1 | NFR Privacy | Một phần | Draft |
| Đ16 | Công khai DLCN chỉ khi có căn cứ, đúng mục đích, kiểm soát việc công khai | S | G1 | NFR Privacy | Một phần | Draft |
| Đ17 | Chuyển giao DLCN (kể cả cho bên xử lý) chỉ trong các trường hợp luật định | Q+S | CTL-001, POL-002 | Approved AI Tools Register (cột Hợp đồng/DPA); kênh AI theo mức dữ liệu | Một phần | Draft |
| Đ18 | Lưu trữ, truy cập, kết nối DLCN phải có biện pháp bảo vệ | Q+S | CTL-003, CTL-005, AC-4 | Data classification; threat model; trần dữ liệu của agent | Một phần | Draft |
| Đ19 | Các trường hợp xử lý không cần đồng ý; phải có cơ chế giám sát | S | — | — | Ngoài phạm vi | Draft |
| Đ20.1.c | Dùng nền tảng đặt ngoài Việt Nam để xử lý DLCN thu thập tại Việt Nam là **chuyển DLCN xuyên biên giới** — áp dụng khi đưa DLCN vào dịch vụ AI ở nước ngoài | Q+S | CTL-001, GAP-001 | Register có cột "Vị trí xử lý dữ liệu" nhưng chưa buộc đánh giá xuyên biên giới | Khoảng trống | Draft |
| Đ20.2 | Lập hồ sơ đánh giá tác động chuyển DLCN xuyên biên giới, gửi cơ quan chuyên trách trong 60 ngày kể từ lần chuyển đầu tiên; ngoại lệ tại khoản 6 | Q+S | GAP-001 | — | Khoảng trống | Draft |
| Đ21 | Lập, lưu hồ sơ đánh giá tác động xử lý DLCN, gửi cơ quan chuyên trách trong 60 ngày kể từ lần xử lý đầu tiên | Q+S | GAP-003 | — | Khoảng trống | Draft |
| Đ22 | Cập nhật hồ sơ đánh giá tác động định kỳ 6 tháng khi có thay đổi, hoặc ngay khi tổ chức lại/đổi ngành nghề | Q+S | GAP-003 | — | Khoảng trống | Draft |
| Đ23.1 | Thông báo vi phạm có thể gây tổn hại cho cơ quan chuyên trách **chậm nhất 72 giờ** từ khi phát hiện; bên xử lý báo ngay cho bên kiểm soát | Q+S | POL-109, GAP-002 | Incident report (báo nội bộ 24h; bước báo cơ quan chuyên trách còn `TODO(verify)`) | Một phần | Draft |
| Đ23.2 | Lập biên bản xác nhận vi phạm, phối hợp xử lý | Q+S | POL-109 | Incident report | Một phần | Draft |
| Đ24 | DLCN trẻ em, người mất/hạn chế năng lực hành vi: người đại diện thực hiện quyền; trẻ từ đủ 7 tuổi cần đồng ý của trẻ và người đại diện khi công bố đời tư | S | G1 | NFR Privacy (khi sản phẩm có đối tượng này) | Một phần | Draft |
| Đ25 | Tuyển dụng, quản lý người lao động: chỉ dùng biện pháp công nghệ giám sát khi hợp pháp và người lao động biết rõ — áp dụng cho **audit log của agent AI ghi danh tính người khởi chạy** | Q | CTL-006, CTL-014 | `.ai-audit/` (ghi actor); metrics §2 cấm đánh giá cá nhân; cần nêu trong nội dung đào tạo | Một phần | Draft |
| Đ26 | Thông tin sức khoẻ, bảo hiểm: cần đồng ý; không cung cấp cho bên thứ ba khi chưa có yêu cầu bằng văn bản | S | DP-HLT-002, DP-HLT-005, G1 | Domain pack healthcare | Một phần | Draft |
| Đ27 | Tài chính, ngân hàng, thông tin tín dụng: bảo vệ DLCN nhạy cảm; không chấm điểm tín dụng khi chưa có đồng ý; báo khách hàng khi lộ thông tin tài khoản | S | G1, CTL-015 | Domain pack banking + NFR Privacy | Một phần | Draft |
| Đ28 | Quảng cáo: cần đồng ý; cho phép từ chối; quảng cáo theo hành vi chỉ khi đồng ý theo dõi | S | G1 | NFR Privacy | Một phần | Draft |
| Đ29 | Mạng xã hội, truyền thông trực tuyến: thông báo dữ liệu thu thập; lựa chọn từ chối cookies, "không theo dõi"; công khai chính sách bảo mật | S | G1 | NFR Privacy | Một phần | Draft |
| Đ30.1 | DLCN trong môi trường dữ liệu lớn, **AI**, chuỗi khối, điện toán đám mây chỉ xử lý đúng mục đích, giới hạn trong phạm vi cần thiết | Q+S | POL-002, POL-103, AC-4 | Kênh AI theo mức dữ liệu; trần dữ liệu của agent; `max_data_class` | Một phần | Draft |
| Đ30.3 | Hệ thống dùng AI phải tích hợp biện pháp bảo mật phù hợp, xác thực, định danh, phân quyền truy cập | Q+S | CTL-001, CTL-005, POL-006 | Tiêu chí duyệt công cụ (SSO, audit log); threat model; agent contract AC-2 | Một phần | Draft |
| Đ30.4 | Xử lý DLCN bằng AI phải **phân loại theo mức độ rủi ro** để có biện pháp bảo vệ phù hợp | Q+S | POL-003, CTL-015, GAP-004 | Risk Tier (Q); phân loại rủi ro hệ thống AI của sản phẩm (CTL-015) | Một phần | Draft |
| Đ30.5 | Không dùng AI có DLCN để gây tổn hại quốc phòng, an ninh, trật tự hoặc tính mạng, sức khoẻ, danh dự, tài sản người khác | S | POL-107, CTL-015 | T4 chỉ advisory; threat model; eval an toàn | Một phần | Draft |
| Đ30.6 | Chính phủ quy định chi tiết Điều 30 | Q+S | GAP-004 | Theo dõi văn bản hướng dẫn (`TODO(verify)` Nghị định 356) | Khoảng trống | Draft |
| Đ31 | Dữ liệu vị trí và sinh trắc học: thông báo, tuỳ chọn theo dõi; bảo vệ vật lý, hạn chế truy cập, giám sát; báo chủ thể khi gây thiệt hại | S | G1, CTL-005 | NFR Privacy; threat model | Một phần | Draft |
| Đ32 | Ghi âm, ghi hình nơi công cộng: thông báo, đúng mục đích, xoá khi hết hạn lưu | S | G1 | NFR Privacy (khi sản phẩm có chức năng này) | Một phần | Draft |
| Đ33 | Cơ quan, tổ chức chỉ định bộ phận/nhân sự đủ năng lực bảo vệ DLCN hoặc thuê dịch vụ | Q+S | G0 | Data classification có Owner DPO; `project.owners` chưa có vai trò DPO riêng | Một phần | Draft |
| Đ34 | Tiêu chuẩn, quy chuẩn kỹ thuật về bảo vệ DLCN | — | — | — | Ngoài phạm vi | Draft |
| Đ35 | Kiểm tra hoạt động bảo vệ DLCN | — | — | — | Ngoài phạm vi | Draft |
| Đ36 | Trách nhiệm quản lý nhà nước (Bộ Công an là đầu mối) | — | — | — | Ngoài phạm vi | Draft |
| Đ37.1 | Bên kiểm soát: biện pháp quản lý–kỹ thuật, chọn bên xử lý phù hợp, bảo đảm quyền chủ thể, ngăn thu thập trái phép, chịu trách nhiệm về thiệt hại | Q+S | CTL-001, CTL-003, CTL-005, CTL-008 | Register; data classification; threat model; scan reports | Một phần | Draft |
| Đ37.2 | Bên xử lý chỉ nhận DLCN khi có thoả thuận/hợp đồng và xử lý đúng thoả thuận — áp dụng với nhà cung cấp dịch vụ AI | Q+S | CTL-001 | Register: cột "Hợp đồng / DPA"; tiêu chí không dùng dữ liệu để huấn luyện | Một phần | Draft |
| Đ38 | Hiệu lực 01/01/2026; doanh nghiệp nhỏ, khởi nghiệp được lựa chọn không áp dụng Đ21, Đ22, Đ33.2 trong 5 năm (trừ khi kinh doanh dịch vụ xử lý DLCN, xử lý DLCN nhạy cảm hoặc số lượng lớn chủ thể) | Q+S | G0 | G0 record: Legal xác định có thuộc diện miễn trừ | Ngoài phạm vi | Draft |
| Đ39 | Chuyển tiếp: đồng ý và hồ sơ đánh giá tác động lập theo Nghị định 13/2023 trước 01/01/2026 tiếp tục được dùng; cập nhật theo Luật này | — | — | — | Ngoài phạm vi | Draft |

## 2. Hệ quả cho cách dùng AI trong SDLC (tóm tắt cho đội dự án)

1. Đưa DLCN (D2/D3) vào công cụ AI = **xử lý DLCN**; nếu nhà cung cấp AI là bên xử lý → cần **hợp đồng** (Đ37.2); nếu dịch vụ đặt ngoài Việt Nam → là **chuyển xuyên biên giới** (Đ20.1.c) với hồ sơ đánh giá tác động trong 60 ngày (GAP-001).
2. Ưu tiên dữ liệu **đã khử nhận dạng hoặc tổng hợp** — DLCN đã khử nhận dạng không còn là DLCN (Đ2.1), nhưng quá trình khử phải được kiểm soát (Đ14.6).
3. Rò rỉ DLCN qua AI là sự cố phải báo nội bộ ≤ 24h (POL-109) **và** có thể phải báo cơ quan chuyên trách ≤ 72h (Đ23.1, GAP-002).
4. Audit log của agent ghi danh tính người dùng → là dữ liệu người lao động thu bằng biện pháp kỹ thuật (Đ25.3): người lao động phải được biết; không dùng để đánh giá cá nhân.

## 3. Nghị định 356/2025/NĐ-CP — `TODO(verify)` toàn bộ

Chưa đối chiếu được văn bản chính thức. Các dòng dưới tóm tắt từ nguồn thứ cấp chỉ để định hướng; **không dùng làm căn cứ** cho tới khi Legal đối chiếu bản trên Công báo và sửa số điều nếu cần.

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| NĐ356 | `TODO(verify)` Hiệu lực 01/01/2026, thay thế Nghị định 13/2023/NĐ-CP; có các biểu mẫu hồ sơ đánh giá tác động | Q+S | G0 | — | Ngoài phạm vi | Draft |
| NĐ356-DMNC | `TODO(verify)` Danh mục DLCN nhạy cảm mở rộng (vd. thông tin đăng nhập, giao dịch ngân hàng, theo dõi hành vi trên mạng) — cần đối chiếu với định nghĩa D3 của framework | Q+S | POL-002 | data-classification (D3) | Một phần | Draft |
| NĐ356-Đ5 | `TODO(verify)` Thời hạn xử lý từng loại yêu cầu của chủ thể dữ liệu (phản hồi, sửa, xoá, rút đồng ý) thay cho mốc chung trước đây | S | G1 | NFR Privacy (SLA xử lý yêu cầu chủ thể) | Một phần | Draft |
| NĐ356-Đ13 | `TODO(verify)` Điều kiện năng lực của nhân sự bảo vệ DLCN | Q+S | G0 | — | Ngoài phạm vi | Draft |
| NĐ356-Đ30 | `TODO(verify)` Quy định chi tiết Đ30 Luật (AI, dữ liệu lớn, điện toán đám mây) — nguồn thứ cấp nêu có điều riêng về AI; chưa xác định nội dung | Q+S | GAP-004 | — | Khoảng trống | Draft |
