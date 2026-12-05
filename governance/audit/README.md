# Audit & Evidence

**Owner:** Compliance / Legal · **Trạng thái:** Draft · **Version:** 0.2.0

## Nguyên tắc
Bằng chứng sinh ra trong quá trình làm việc (P6) và truy vết được tới control (CTL-xxx) và gate (G0–G7).

## Evidence Index
Mỗi dự án duy trì `docs/evidence-index.md` (`install.sh` tạo từ [templates/evidence-index.template.md](../../templates/evidence-index.template.md)).

## Vị trí bằng chứng chuẩn tại dự án

| Bằng chứng | Vị trí |
|---|---|
| Hồ sơ dự án | `project-profile.yaml` |
| Gate records | `docs/gates/<Gx>-<ngày>.md` |
| AI Usage Records (T3/T4) | `docs/ai-usage/AUR-<năm>-<số>.md` (tạo bằng `/ai-record`) |
| AI Disclosure & AUR rút gọn (T1/T2) | Mô tả PR (CI `check-pr-disclosure.sh` kiểm tra) |
| Risk register | `docs/risk-register.md` |
| Waivers | `docs/waivers/WVR-<năm>-<số>.md` |
| Scan/test/eval reports | Artifact CI (link trong evidence index) |

## Các loại bằng chứng chính
- Gate record (kết quả + người duyệt + ngày)
- AI Usage Record và PR disclosure
- Kết quả scan (SAST, secret, license), test & eval report
- Threat model, ADR, risk assessment
- Release/Change record, incident report
- Waiver, training log

## Checklist cho kiểm toán viên
- [ ] Mỗi gate đã qua có record với người duyệt là con người, có tên và ngày.
- [ ] Mẫu ngẫu nhiên các PR: disclosure khớp thực tế (lịch sử commit, AUR); PR T3+ có AI đều có file AUR.
- [ ] CI `check-pr-disclosure.sh` bật và được yêu cầu (required check) trước khi merge.
- [ ] Không có waiver quá hạn đang được dựa vào.
- [ ] Risk register soát xét trong 90 ngày gần nhất.
- [ ] Danh sách công cụ AI đang dùng ⊆ danh mục được duyệt.

## Lưu giữ
Theo POL-111. Log thô cục bộ (`.ai-audit/`) không commit; chỉ commit evidence đã rà soát và loại bỏ dữ liệu nhạy cảm.
