# Pilot — chạy thử framework trước v1.0

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.11.0

Roadmap v1.0 yêu cầu chạy thử trên **ít nhất 2 dự án khác stack và khác ngành**, đồng thời ổn định hợp đồng Core/Adapter ([ADR-0006](../../docs/adr/0006-stable-contracts-v1.md)). Tài liệu này là kế hoạch chung cho các pilot. Mỗi pilot ghi kết quả vào [pilot report](../../templates/pilot-report.template.md).

AI (kể cả agent trong framework) chỉ hỗ trợ thu thập số liệu và soạn nháp báo cáo. Kết luận pilot và quyết định phát hành v1.0 là của **con người** (AI Governance Board).

## 1. Chọn dự án pilot

| Tiêu chí | Bắt buộc | Ghi chú |
|---|---|---|
| ≥ 2 dự án; **khác adapter** (stack) **và** khác domain pack (ngành) | ✔ | Ví dụ: `python` + `healthcare` và `node-typescript` + `ecommerce` |
| Ít nhất 1 dự án `standard`/T2 và 1 dự án `regulated`/T3 | ✔ | Thử cả hai mức kiểm soát |
| Ít nhất 1 dự án có `contains_ai_component: true` | ✔ | Thử CTL-015..018 và eval prompt-injection |
| Ít nhất 1 dự án brownfield | Nên | Thử [ADOPTION-GUIDE §4](../ADOPTION-GUIDE.md#4-dự-án-đang-chạy-brownfield) |
| Có Sponsor, AI Steward và Legal/Compliance tham gia | ✔ | Owners điền trong `project-profile.yaml` (RULE-010) |
| Không phải dự án T4 | ✔ | T4 chỉ advisory (A1); không phù hợp để đo lợi ích |

## 2. Thời gian & các mốc

| Mốc | Thời điểm | Việc | Bằng chứng |
|---|---|---|---|
| P0 Chuẩn bị | Tuần 0 | Chọn dự án; thống nhất tiêu chí §3; đo **baseline** (4–8 tuần trước pilot) cho DORA, rework, chi phí → `docs/metrics/inputs-baseline.json`; pin framework theo **tag** | Pilot report §1–§2 |
| P1 Cài đặt | Tuần 1 | `install.sh`; điền profile; `validate-framework.sh --project` pass; đào tạo; `pilot-readiness.py` → SẴN SÀNG; G0 | G0 record; training log; output readiness |
| P2 Vận hành | Tuần 2–9 | Làm việc thật qua G1→G5 (ít nhất 1 release); ghi **friction log** hằng tuần | Gate records; PR disclosure; AUR; dashboard metrics |
| P3 Đánh giá | Tuần 10 | `pilot-compare.py --baseline <kỳ> --pilot <kỳ>` (điền sẵn S2–S5); phỏng vấn đội; hoàn thiện báo cáo | Pilot report đầy đủ; `docs/pilot/pilot-metrics-*.md` |
| P4 Quyết định | Sau khi đủ ≥ 2 báo cáo | Board xét tiêu chí §5 | Biên bản họp Board |

Độ dài tối thiểu: **8 tuần vận hành** và **≥ 1 release** mỗi dự án (để có số liệu G5–G6).

## 3. Tiêu chí thành công (đo được)

Số liệu lấy từ `python .ai-sdlc/automation/metrics.py --since <đầu pilot> --until <cuối pilot>` ([metrics](../../governance/metrics.md)) và từ pilot report.

| # | Tiêu chí | Đạt khi |
|---|---|---|
| S1 | Cài đặt | Từ lúc bắt đầu tới khi `validate-framework.sh --project` pass ≤ 1 ngày công; không phải sửa file trong `.ai-sdlc/` |
| S2 | Tuân thủ quy trình | Disclosure compliance ≥ 95%; AUR completeness (T3/T4) = 100%; đào tạo = 100%; waiver quá hạn = 0 |
| S3 | Không làm xấu delivery | Lead time và deployment frequency không xấu hơn baseline quá 30% (ngưỡng mặc định của dashboard) |
| S4 | Không làm xấu chất lượng | Change failure rate ≤ 15% và không cao hơn baseline; tỷ lệ revert của commit AI không cao hơn nhóm không AI quá 50% |
| S5 | An toàn | 0 sự cố AI Sev1–2 do thiếu kiểm soát của framework; 100% sự cố AI báo nội bộ trong 24h; thông báo pháp lý đúng hạn (nếu có) |
| S6 | Bằng chứng | Auditor (người, không thuộc đội dự án) truy được bằng chứng cho mọi gate đã qua trong ≤ 30 phút mỗi gate |
| S7 | Chấp nhận của đội | Khảo sát cuối pilot: ≥ 70% thành viên đánh giá "đáng dùng tiếp" (thang 1–5, ≥ 4) |
| S8 | Hợp đồng ổn định | Không cần sửa Core hay thêm khoá **bắt buộc** mới vào hợp đồng adapter/pack để pilot chạy được |

Không đạt một tiêu chí **không** tự động là thất bại. Báo cáo phải nêu nguyên căn: do framework, do dự án, hay do đo lường. Board quyết định.

## 4. Thu thập phản hồi
- **Friction log** hằng tuần (pilot report §4): bước nào tốn thời gian, template/tiêu chí nào thừa hoặc thiếu, CI báo sai.
- Mỗi friction được phân loại: *Core* (sửa framework) · *Adapter/Pack* · *Tài liệu* · *Dự án* (không sửa framework).
- Thay đổi framework phát sinh từ pilot đi qua PR như bình thường. Thay đổi breaking cần ADR, và được ghi ở pilot report §6.
- Không đưa dữ liệu thật của dự án (secrets, PII, mã nguồn mật) vào báo cáo pilot. Chỉ ghi số tổng hợp và mô tả đã làm sạch.

## 5. Tiêu chí thoát để phát hành v1.0
Board **chỉ** phát hành v1.0 khi tất cả các điều sau đúng:
1. ≥ 2 pilot report hoàn chỉnh từ các dự án thoả §1.
2. Tiêu chí S1–S8 đạt, hoặc phần không đạt đã có nguyên nhân và hành động được Board chấp nhận.
3. Hợp đồng adapter/pack v1 không có thay đổi breaking trong thời gian pilot (CI `contract-check.py --baseline-ref` xanh, không dùng `Allow-Loosening`), hoặc mọi thay đổi đã có ADR được chấp nhận.
4. ADR-0002, ADR-0004, ADR-0005, ADR-0006 đã được Board quyết định (Accepted hoặc Rejected, không còn Proposed).
5. Không còn friction loại *Core* mức "chặn" chưa xử lý.
6. CHANGELOG mục 1.0.0 liệt kê **giao diện công khai** theo ADR-0006 §3 và chính sách SemVer từ đây.
