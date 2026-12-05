# Metrics — đo lường việc áp dụng AI trong SDLC

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.6.0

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

## 3. Thu thập tự động & dashboard (`automation/metrics.py`)

Chạy tại gốc dự án, chỉ cần Python 3 thư viện chuẩn; mặc định kỳ 90 ngày gần nhất:

```bash
python .ai-sdlc/automation/metrics.py --since 2026-10-01 --until 2026-12-31
```

Đầu ra trong `docs/metrics/`: `metrics-<since>_<until>.json` (snapshot), `dashboard.md`, `dashboard.html` (HTML tĩnh, không script). Exit `1` khi có chỉ số vượt ngưỡng — AI Steward phân tích và ghi hành động vào hồ sơ G6. Commit snapshot đã rà soát làm bằng chứng CTL-011 và ghi vào evidence index.

| Chỉ số | Nguồn script đọc | Khoá ngưỡng (`metrics.overrides`) | Mặc định |
|---|---|---|---|
| Deployment frequency | `docs/metrics/inputs.json` (nhập tay) | `deploy_freq_drop_max` | giảm ≤ 30% |
| Lead time | inputs.json | `lead_time_rise_max` | tăng ≤ 30% |
| Change failure rate | inputs.json | `change_failure_rate_max` | ≤ 15% |
| MTTR | inputs.json | `mttr_rise_max` | tăng ≤ 30% |
| % commit có AI | git log — trailer `Co-Authored-By` của công cụ AI, `AI-Assisted: yes`, hoặc ô disclosure "[x] Có dùng AI" trong commit squash | — | theo dõi xu hướng |
| Revert commit AI vs không AI | git log (`This reverts commit …`) — tín hiệu gần đúng cho "rework/defect" | `ai_revert_ratio_max` | ≤ 1,5× |
| Disclosure compliance | inputs.json | `disclosure_first_pass_min` | ≥ 95% |
| AUR completeness (T3/T4) | `docs/ai-usage/AUR-*.md`: đủ trường bảng, có người review, ≥ 3 ô cam kết | `aur_t3_completeness_min` | 100% |
| Waiver quá hạn | `docs/waivers/WVR-*.md`: quá ngày "Hết hạn" (hoặc thiếu) mà mục 5 chưa có ngày đóng | `waivers_expired_open_max` | 0 |
| Đào tạo | `docs/training-log.md`: người có dòng "Đạt" chưa hết hạn / tổng số người | `training_valid_min` | 100% |
| Sự cố AI Sev1–2; báo trong 24h | inputs.json | `ai_incidents_sev12_max`, `ai_incident_ontime_min` | 0; 100% |
| Guard chặn | `.ai-audit/*.jsonl` (chỉ có trên máy chạy agent) so với kỳ trước cùng độ dài | `guard_spike_ratio_max` | ≤ 2× |
| Mutation score, injection resistance | `docs/evals/**/*.json` — lần chạy mới nhất trong kỳ cho mỗi eval/subject; ngưỡng lấy từ chính kết quả eval | — | theo test plan |
| Chi phí AI | inputs.json (`current`, `budget`) | `ai_cost_budget_ratio_max` | ≤ 100% ngân sách |

- **Nhập tay:** `python .ai-sdlc/automation/metrics.py --example-inputs > docs/metrics/inputs.json`, điền số liệu kỳ hiện tại (và kỳ trước với chỉ số so sánh). Trường để `null` hiển thị "chưa có dữ liệu" — không bị coi là đạt.
- **Override:** viết inline `overrides: { change_failure_rate_max: 0.10 }`. Giá trị nới hơn mặc định hoặc khoá không tồn tại bị **bỏ qua kèm cảnh báo** trên dashboard (P10).
- **Chưa tự động:** rework sau review, defect escape, finding SAST theo nhóm AI/không AI — cần dữ liệu từ VCS server/tracker/scanner của dự án; tiếp tục đo thủ công theo bảng §1.
- **Riêng tư:** dashboard chỉ chứa số tổng hợp, không có tên người, email hay dữ liệu theo cá nhân (§2).
