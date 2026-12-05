# AI Policy — Sử dụng AI trong SDLC

**Mã:** POL-001 · **Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.9.0

## 1. Phạm vi
Áp dụng cho mọi hoạt động trong SDLC (từ Initiation tới Retirement) có sử dụng công cụ AI/LLM/agent, bởi nhân sự nội bộ, nhà thầu và đối tác.

## 2. Chính sách

| ID | Chính sách | Kiểm chứng bằng |
|----|-----------|-----------------|
| POL-101 | Chỉ dùng công cụ/model nằm trong **danh mục được phê duyệt** ([Approved AI Tools Register](../../templates/approved-ai-tools-register.template.md)). | Registry + review Compliance |
| POL-102 | Mỗi dự án xác định **Risk Tier** (T1–T4) và **profile** áp dụng ([tailoring.md](tailoring.md)) tại Gate G0, ghi vào `project-profile.yaml`. | G0 record; `validate-framework.sh --project` |
| POL-103 | Dữ liệu đưa vào AI phải tuân thủ [data-classification.md](data-classification.md). Secrets/credentials **không bao giờ** được đưa vào. | Secret scan, hook `guard.sh`, DLP, review |
| POL-104 | Mọi PR khai báo **AI Disclosure**; ghi nhận **AI Usage Record** theo bảng ở §3. | CI `check-pr-disclosure.sh` (chặn merge khi thiếu); review mẫu khi audit |
| POL-105 | Output AI phải được **con người review** trước khi vào baseline; mức review theo Risk Tier. | Review records |
| POL-106 | Agent hoạt động trong **Autonomy Level** được cấp, tối đa A3; A4 chỉ khi có waiver hợp lệ ([autonomy-levels.md](autonomy-levels.md)). | `.claude/settings.json`, hook, waiver |
| POL-107 | Không dùng AI để đưa ra **quyết định tự động có hiệu lực pháp lý/an toàn** về con người nếu không có con người thẩm định (T4). | Risk assessment |
| POL-108 | Rủi ro bản quyền/license của code do AI sinh phải được kiểm tra (SCA/license scan). | Scan report |
| POL-109 | Sự cố liên quan AI (rò rỉ dữ liệu, output độc hại, hành vi agent ngoài phạm vi) báo cáo nội bộ trong **24 giờ**. Báo nội bộ **không** thay thế nghĩa vụ thông báo cơ quan nhà nước/chủ thể dữ liệu theo luật (vd. Luật 91/2025 Đ23: 72 giờ từ khi phát hiện) — Legal đánh giá ngay theo mục 6 incident report (CTL-019, đề xuất ADR-0005). | Incident record |
| POL-110 | Nhân sự được **đào tạo** về dùng AI an toàn trước khi được cấp quyền. | [Training log](../../templates/training-log.template.md) |
| POL-111 | Bằng chứng được **lưu giữ** theo thời hạn của tổ chức (mặc định tối thiểu 3 năm — `TODO(verify)` theo pháp luật/hợp đồng). | Retention schedule |
| POL-112 | Ngoại lệ chỉ hợp lệ khi có **waiver** có thời hạn, người duyệt và biện pháp bù trừ. | [exceptions](../exceptions/README.md) |

## 3. Mức ghi nhận sử dụng AI (POL-104)

### Đóng góp "đáng kể" của AI
Đóng góp của AI là **đáng kể** khi thoả **ít nhất một** điều kiện:
1. Nội dung do AI sinh được giữ lại (kể cả sau chỉnh sửa) chiếm **≥ 30%** thay đổi hoặc **≥ 50 dòng**;
2. Agent ở mức **A2 trở lên** trực tiếp sửa file hoặc chạy lệnh tạo ra thay đổi;
3. Output AI được dùng làm **căn cứ cho quyết định** về yêu cầu, thiết kế, bảo mật hoặc test (ADR, threat model, acceptance criteria, kết luận review);
4. AI tham gia **bất kỳ mức nào** vào thay đổi T3/T4.

**Không đáng kể:** autocomplete từng dòng, sửa chính tả, tra cứu cú pháp, giải thích code không dẫn tới thay đổi.
Ngưỡng 30% / 50 dòng là mặc định; dự án được siết chặt hơn.

### Hình thức ghi nhận

| Risk Tier | Không dùng AI / không đáng kể | Đáng kể |
|---|---|---|
| T1 | AI Disclosure trong PR | AI Disclosure trong PR |
| T2 | AI Disclosure trong PR | Disclosure + **AUR rút gọn** trong mô tả PR (công cụ/model, phần AI sinh, cách xác minh) |
| T3, T4 | AI Disclosure trong PR | Disclosure + **AUR đầy đủ** tại `docs/ai-usage/AUR-<năm>-<số>.md` ([template](../../templates/ai-usage-record.template.md)), ghi vào evidence index |

Với hoạt động ngoài PR (tài liệu yêu cầu, thiết kế, phân tích sự cố): áp dụng cùng bảng, ghi chú disclosure ngay trong tài liệu.

## 4. Vi phạm
Vi phạm được xử lý theo quy chế kỷ luật/hợp đồng của tổ chức; sự cố ghi nhận trong risk register và retrospective.

## 5. Soát xét
Hàng năm hoặc khi: đổi luật/chuẩn, đổi nhà cung cấp model, xảy ra sự cố nghiêm trọng.
