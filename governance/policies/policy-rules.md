# Policy Rules — luật kiểm tra tự động

**Mã:** POL-007 · **Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.5.0

Đây là phần **Policy Engine** của Core: các luật được thi hành bằng `automation/validate-framework.sh --project` và `automation/check-pr-disclosure.sh` trong CI của dự án. Từ v0.5, RULE-002..010 có bản Rego chạy bằng OPA/Conftest (§3). Luật vi phạm → CI fail → không merge được (khi đặt làm required check).

## 1. Luật trên `project-profile.yaml` (validate `--project`)

| ID | Luật | Nguồn policy |
|---|---|---|
| RULE-001 | `framework.version` khớp `.ai-sdlc/VERSION` | ADOPTION-GUIDE §2 |
| RULE-002 | `project_tier` ∈ T1–T4 | POL-003 |
| RULE-003 | `profile` ∈ lite / standard / regulated | POL-005 |
| RULE-004 | `max_data_class` ∈ D0–D3 (D4 không bao giờ) | POL-002 |
| RULE-005 | `lite` chỉ khi Tier ≤ T2, dữ liệu ≤ D1, không có thành phần AI, `regulated_domain` rỗng | POL-005 |
| RULE-006 | Tier ≥ T3, hoặc dữ liệu D3, hoặc `regulated_domain` khác rỗng ⇒ `regulated` | POL-005 |
| RULE-007 | Mỗi `ai_tools[].max_autonomy` ≤ A3 và ≤ trần theo Tier dự án (T1/T2: A3 · T3: A2 · T4: A1) | POL-003, POL-004 |
| RULE-008 | Khai báo ≥ 1 adapter; mỗi adapter tồn tại trong `.ai-sdlc/adapters/` | Adapter contract |
| RULE-009 | Nếu có `domain_pack`: pack tồn tại; profile ≥ `min_profile`; Tier ≥ `min_project_tier`; `max_data_class` ≥ `min_data_class_assumed` của pack | Domain pack contract |
| RULE-010 | Owners bắt buộc (sponsor, tech_lead, security, ai_steward) đã điền | RACI, G0 |
| RULE-011 | Có `.claude/hooks/guard.sh` và `settings.json` khai báo hook | POL-004 |
| RULE-012 | Có `.claude/hooks/audit-log.sh`, `settings.json` khai báo hook, và `.gitignore` loại trừ `.ai-audit/` | POL-104, CTL-006 |

## 2. Luật trên mô tả PR (`check-pr-disclosure.sh`)
Đúng một ô disclosure; có Risk Tier; xác nhận hiểu thay đổi; AUR theo POL-104 §3; T3+ có xác nhận threat model/security review.

## 3. Engine thi hành
Quyết định thiết kế: [ADR-0004](../../docs/adr/0004-policy-engine-conftest.md).

| Luật | Engine chính | Fallback |
|---|---|---|
| RULE-002..010 (nội dung khai báo) | Rego — [`rego/ai_sdlc.rego`](rego/ai_sdlc.rego), package `ai_sdlc.rules`, chạy bằng Conftest | bash trong `validate-framework.sh` |
| RULE-001, 011, 012 (file trong dự án) | bash | — |

- Chọn engine bằng biến `AI_SDLC_POLICY_ENGINE`: `auto` (mặc định — dùng Conftest nếu có trong PATH, không thì bash) · `conftest` (bắt buộc; thiếu binary là lỗi) · `bash`. Đường dẫn binary đổi bằng `CONFTEST=<path>`.
- CI của dự án (workflow mẫu) cài Conftest bằng `automation/install-conftest.sh` (phiên bản ghim, kiểm tra SHA-256) và chạy với `AI_SDLC_POLICY_ENGINE=conftest`.
- **Hai bản phải cho cùng kết quả**, thông điệp lỗi giống hệt và bắt đầu bằng ID luật. Unit test Rego: [`rego/ai_sdlc_test.rego`](rego/ai_sdlc_test.rego) (`conftest verify`). CI của framework chạy cùng bộ ca kiểm tra trên cả hai engine (`automation/tests/run-tests.sh`).
- Sửa/thêm luật: sửa **cả hai** bản + thêm test, giữ nguyên ID; luật mới lấy ID kế tiếp.
- Luật riêng của dự án: đặt trong thư mục của dự án (vd. `policy/`), chạy thành bước CI riêng; chỉ được **thêm** điều kiện từ chối (P10), không sửa file Rego của Core.

## 4. Định dạng để luật đọc được
- Nên viết giá trị trên **một dòng** `key: value`; danh sách dạng inline: `adapters: ["java-spring", "node-typescript"]`, `regulated_domain: []`. Engine bash **bắt buộc** định dạng này; Conftest đọc YAML đầy đủ (và báo lỗi nếu YAML sai cú pháp).

## 5. Giới hạn
Luật kiểm tra **khai báo**, không chứng minh khai báo đúng sự thật. Tính trung thực của khai báo được kiểm tra bằng review con người và audit mẫu (governance/audit).
