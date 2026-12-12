# Hướng dẫn áp dụng framework vào dự án

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.12.0

## 1. Bố cục chuẩn tại dự án đích

```
<project>/
├── .ai-sdlc/                  # TOÀN BỘ framework (không sửa tại chỗ; pin theo version)
├── .claude/                   # agents, commands, hooks, settings — do install.sh copy từ .ai-sdlc/.claude
├── .github/                   # PR template + workflow ai-sdlc.yml — do install.sh copy
├── CLAUDE.md                  # từ .ai-sdlc/adoption/templates/CLAUDE.project.md
├── project-profile.yaml       # hồ sơ dự án
└── docs/
    ├── evidence-index.md  risk-register.md
    ├── gates/  ai-usage/  waivers/  evals/
.ai-audit/                     # audit log thô của agent — gitignore, không commit
```

Framework luôn nằm ở **`.ai-sdlc/`** để mọi đường dẫn trong agents, commands, CI và CLAUDE.md đều nhất quán. `.claude/` và `.github/` phải ở gốc vì công cụ chỉ đọc ở đó.

## 2. Chọn cách đưa framework vào `.ai-sdlc/`

| Cách | Lệnh | Khi nào dùng | Cập nhật |
|---|---|---|---|
| **Git subtree** (khuyến nghị) | `git subtree add --prefix=.ai-sdlc <repo-url> <tag> --squash` | Đa số dự án | `git subtree pull --prefix=.ai-sdlc <repo-url> <tag> --squash` |
| **Git submodule** | `git submodule add <repo-url> .ai-sdlc` rồi checkout tag | Nhiều dự án, pin nghiêm ngặt | Checkout tag mới; CI cần `submodules: true` |
| **Copy** | Giải nén bản release vào `.ai-sdlc/` | Không dùng git subtree/submodule | Thay thư mục theo bản mới |

Luôn **pin theo tag**; `project-profile.yaml` → `framework.version` phải khớp `.ai-sdlc/VERSION` (CI kiểm tra).
Dùng gói release (cách Copy): xác minh trước khi giải nén — `sha256sum -c SHA256SUMS` và, từ v0.12.0, `gh attestation verify ai-sdlc-framework-X.Y.Z.tar.gz -R <owner>/<repo>` ([quy trình phát hành](../docs/framework-governance.md#phát-hành)).

## 3. Các bước (dự án mới)
1. Đưa framework vào `.ai-sdlc/` (mục 2).
2. Chạy tại gốc dự án: `bash .ai-sdlc/automation/install.sh` — copy `.claude/`, `.github/`, tạo `CLAUDE.md`, `project-profile.yaml`, `docs/…`. **Không ghi đè** file có sẵn; file bị bỏ qua được liệt kê để hợp nhất thủ công.
3. Điền `project-profile.yaml`: Risk Tier, **profile** ([tailoring](../governance/policies/tailoring.md)), dữ liệu, công cụ, owners.
4. Hoàn thiện `CLAUDE.md` (lệnh build/test, quy ước, vùng nhạy cảm).
5. Chỉ định AI Steward và owners theo [roles-raci.md](../governance/roles-raci.md); đào tạo nhân sự ([training-log](../templates/training-log.template.md)).
6. Bổ sung rủi ro riêng vào `docs/risk-register.md`.
   Tạo tài liệu từ template bằng `python .ai-sdlc/automation/new-doc.py <template> <đích>` (vd. `risk-assessment docs/risk-assessment.md`, `training-log docs/training-log.md`) — link tới tài liệu framework được viết lại cho đúng, không phải sửa tay.
7. Bật branch protection: job `compliance` và `ai-disclosure` là **required checks**.
8. Chạy `bash .ai-sdlc/automation/validate-framework.sh --project` → pass. Máy có [Conftest](../governance/policies/policy-rules.md#3-engine-thi-hành) thì luật chạy bằng Rego, không thì bằng bash; CI (workflow mẫu) luôn dùng Conftest.
9. **Vượt Gate G0** (Sponsor + Compliance) → bắt đầu delivery.

## 4. Dự án đang chạy (brownfield)
1. **Đánh giá hiện trạng**: công cụ AI đang dùng, dữ liệu đã đưa vào AI, các PR có AI.
2. Lập risk assessment & G0 "hồi tố"; xử lý rò rỉ/vi phạm phát hiện được.
3. Áp dụng gate theo **phase hiện tại**; các phase đã qua ghi "legacy – không áp dụng hồi tố" kèm kế hoạch bù.
4. Bật PR template & CI disclosure ngay (hiệu quả nhanh nhất).
5. Hợp nhất `.claude/settings.json` sẵn có với bản của framework (giữ toàn bộ deny + hook).

## 5. Tuỳ biến (customization)
- **Được phép:** siết chặt thêm; thêm control, template, agent; điều chỉnh ngưỡng chặt hơn.
- **Không được phép nếu không có waiver:** nới lỏng policy/gate/Tier; bỏ review người; nâng Autonomy quá giới hạn Tier.
- **Không sửa trong `.ai-sdlc/`** (sẽ mất khi nâng cấp). Ghi tuỳ biến trong `project-profile.yaml` → `framework.customizations` và tài liệu của dự án (`docs/`).

## 6. Nâng cấp framework
Từ v1.0, giao diện công khai của Core (schema profile, ID POL/CTL/RULE/gate, bố cục `.ai-sdlc/`, hợp đồng adapter/pack v1) chỉ thay đổi breaking ở bản MAJOR ([ADR-0006](../docs/adr/0006-stable-contracts-v1.md)). Dự án tham gia pilot: xem [pilot/](pilot/README.md).

1. Đọc CHANGELOG từ version hiện tại tới version mới; xác định breaking change (MAJOR).
2. Trên branch: cập nhật `.ai-sdlc/` (mục 2) → chạy lại `install.sh` (chỉ thêm file mới) → so sánh `.claude/`, `.github/` với bản trong `.ai-sdlc/` và hợp nhất.
3. Cập nhật `framework.version` trong profile; chạy validate `--project`.
4. AI Steward duyệt PR nâng cấp.

## 7. Checklist "sẵn sàng áp dụng"
- [ ] Framework ở `.ai-sdlc/`, pin theo tag
- [ ] `install.sh` đã chạy; file bị bỏ qua đã hợp nhất
- [ ] `project-profile.yaml` đầy đủ, profile đã chọn
- [ ] `CLAUDE.md` dự án hoàn thiện
- [ ] AI Steward được chỉ định; nhân sự đã đào tạo
- [ ] Công cụ AI thuộc danh mục duyệt
- [ ] `.claude/settings.json` có deny-list + hook `guard.sh` + hook `audit-log.sh`; `.ai-audit/` trong `.gitignore`
- [ ] CI `compliance` + `ai-disclosure` là required checks
- [ ] G0 đã được duyệt
