# Tổng quan thành phần & checklist rà soát thiết kế

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.12.0

Bản đồ các thành phần chính của repo (v0.12.0): mỗi phần làm gì, nằm ở đâu, thiết kế gốc nằm ở tài liệu nào, và **cần kiểm tra gì** để biết phần đó đang làm đúng thiết kế. Tài liệu do AI tổng hợp từ nội dung repo — là điểm xuất phát cho việc rà soát của con người, không phải kết luận rà soát.

Cách dùng: đi lần lượt từng mục §2; với mỗi dòng checklist, mở file nguồn, đối chiếu, tick ☑ hoặc ghi phát hiện. Lệnh tự động ở §3 chạy được ngay để kiểm tra phần máy kiểm được.

## 1. Bức tranh tổng

```
                 ┌──────────────── Project Profile (project-profile.yaml của dự án) ───────────────┐
                 │  Risk Tier T1–T4 · profile lite/standard/regulated · dữ liệu D0–D3 · owners · tools │
                 └───────────────▲─────────────────────────▲─────────────────────────▲──────────────┘
                                 │ chọn                    │ chọn                    │ thi hành (RULE-xxx)
   ┌─────────────────────────────┴───┐   ┌─────────────────┴──────────┐   ┌──────────┴───────────────┐
   │ Adapter (stack) — 5             │   │ Domain Pack (ngành) — 5    │   │ Automation + CI          │
   │ lệnh, tool bảo mật, sensitive   │   │ nâng sàn Tier/profile/dữ   │   │ validate, install, eval, │
   │ paths, secure defaults          │   │ liệu, control DP-*         │   │ metrics, release, pilot  │
   └─────────────▲───────────────────┘   └──────────▲─────────────────┘   └──────────▲───────────────┘
                 │ chỉ được THÊM kiểm soát (P10) — hợp đồng v1 (ADR-0006)            │
   ┌─────────────┴──────────────────────────────────┴───────────────────────────────┴───────────────┐
   │ CORE: nguyên tắc P1–P10 · policy POL · control CTL · vòng đời 00–07 · gate G0–G7 · template ·   │
   │ Agent Contract + sub-agent/hook · eval · ma trận tuân thủ                                         │
   └────────────────────────────────────────────────────────────────────────────────────────────────┘
```

| # | Thành phần | Vị trí | Vai trò một dòng |
|---|---|---|---|
| A | Nguyên tắc & kiến trúc | [README](../README.md), [ADR-0001](adr/0001-framework-structure.md), [ADR-0003](adr/0003-core-adapter-profile.md) | P1–P10; tách Core / Adapter / Pack / Profile |
| B | Chính sách (POL) | [governance/policies/](../governance/policies/ai-policy.md) | Luật chơi: dùng AI, dữ liệu, Tier, autonomy, tailoring, agent |
| C | Vai trò, rủi ro, control, ngoại lệ, metrics | [governance/](../governance/README.md) | RACI, RSK, CTL-001..021, waiver, chỉ số |
| D | Ma trận tuân thủ | [governance/compliance/](../governance/compliance/README.md) | Đối chiếu theo điều khoản với 6 khung luật/chuẩn |
| E | Vòng đời 00–07 | [lifecycle/](../lifecycle/00-initiation/README.md) | Việc cần làm ở từng giai đoạn SDLC |
| F | Quality Gates G0–G7 | [quality-gates/](../quality-gates/README.md) | Tiêu chí vượt cổng theo profile |
| G | Templates | [templates/](../templates/README.md) | 20 biểu mẫu bằng chứng |
| H | Tích hợp Claude Code | [.claude/](../.claude/README.md) | 6 sub-agent, 3 lệnh, 2 hook, settings |
| I | Policy Rules (RULE) | [policy-rules.md](../governance/policies/policy-rules.md), [rego/](../governance/policies/rego/ai_sdlc.rego) | 12 luật kiểm tra profile & dự án, Rego + bash |
| J | Automation | [automation/](../automation/install.sh) | Script cài, kiểm tra, đo, phát hành, pilot |
| K | Evals | [evals/](../evals/README.md) | 3 eval đo được, có selftest |
| L | Prompt library | [prompts/](../prompts/README.md) | Quy ước quản lý prompt như code |
| M | Adapters | [adapters/](../adapters/README.md) | java-spring, node-typescript, python, dotnet, mobile |
| N | Domain Packs | [domain-packs/](../domain-packs/README.md) | banking, ecommerce, healthcare, public-sector, enterprise-legacy |
| O | Adoption & pilot | [adoption/](../adoption/ADOPTION-GUIDE.md) | Đưa framework vào dự án; kế hoạch pilot v1.0 |
| P | CI & phát hành | [.github/workflows/](../.github/workflows/validate.yml), [framework-governance](framework-governance.md) | Kiểm tra mọi PR; release có checksum, SBOM, attestation |
| Q | Tài liệu quyết định | [docs/adr/](adr/0001-framework-structure.md), [glossary](glossary.md), [CHANGELOG](../CHANGELOG.md) | ADR, thuật ngữ, lịch sử phiên bản |

## 2. Từng thành phần — làm gì & kiểm tra gì

### A. Nguyên tắc & kiến trúc
**Làm gì:** định nghĩa 10 nguyên tắc (P1 con người chịu trách nhiệm … P10 Core không bị nới) và kiến trúc 4 lớp.
**Thiết kế gốc:** [README §2–§3](../README.md#3-nguyên-tắc-cốt-lõi), ADR-0001 (Accepted), ADR-0003 (Accepted).
- ☐ Mỗi nguyên tắc P1–P10 có ít nhất một cơ chế thi hành cụ thể (policy, gate, RULE, hook hoặc CI) — không chỉ là lời tuyên bố.
- ☐ P1: không tài liệu/RACI/gate nào ghi AI là A hoặc S (tìm "AI" trong cột duyệt của [roles-raci](../governance/roles-raci.md), [quality-gates](../quality-gates/README.md)).
- ☐ P10: không adapter/pack nào hạ yêu cầu của Core (xem M, N).

### B. Chính sách (POL)
**Làm gì:** 7 policy khung + 12 điều khoản sử dụng AI.

| Mã | File | Nội dung |
|---|---|---|
| POL-001 (gồm POL-101..112) | [ai-policy.md](../governance/policies/ai-policy.md) | Công cụ được duyệt, Tier, dữ liệu, AI Disclosure/AUR, human review, autonomy, quyết định tự động, license, sự cố, đào tạo, lưu giữ, waiver |
| POL-002 | [data-classification.md](../governance/policies/data-classification.md) | D0–D4; D4 cấm đưa vào AI |
| POL-003 | [risk-tiering.md](../governance/policies/risk-tiering.md) | T1–T4 |
| POL-004 | [autonomy-levels.md](../governance/policies/autonomy-levels.md) | A0–A4; A4 chỉ với waiver + kill-switch + audit |
| POL-005 | [tailoring.md](../governance/policies/tailoring.md) | Profile lite/standard/regulated (ADR-0002 Proposed) |
| POL-006 | [agent-contract.md](../governance/policies/agent-contract.md) | AC-1..AC-9, đăng ký agent, danh tính agent (§4 — đề xuất ADR-0007) |
| POL-007 | [policy-rules.md](../governance/policies/policy-rules.md) | RULE-001..012 |

- ☐ Mỗi dòng POL-101..112 có cột "Kiểm chứng bằng" trỏ tới cơ chế/bằng chứng có thật (file, CI job, template).
- ☐ Ngưỡng nhất quán giữa các policy: trần autonomy theo Tier (POL-003 ↔ POL-004 ↔ RULE-007: T1/T2 A3, T3 A2, T4 A1).
- ☐ Quy tắc dữ liệu (POL-002) khớp với RULE-004 (D4 cấm) và các pack (`min_data_class_assumed`).
- ☐ Các chỗ `TODO(verify)` (vd. thời hạn lưu giữ POL-111) đã được người có thẩm quyền xác nhận hay chưa.

### C. Vai trò, rủi ro, control, ngoại lệ, metrics
**Làm gì:** ai chịu trách nhiệm gì; rủi ro AI chung; danh mục control nối policy ↔ gate ↔ bằng chứng.

| Tài liệu | Nội dung |
|---|---|
| [roles-raci.md](../governance/roles-raci.md) | Vai trò, RACI theo giai đoạn, tách biệt nhiệm vụ (SoD) |
| [risk-register.md](../governance/risk-register.md) | RSK-001..012 — rủi ro AI mặc định, install.sh copy vào dự án |
| [compliance-mapping.md](../governance/compliance-mapping.md) | CTL-001..015 (hiệu lực) + CTL-016..021 (đề xuất ADR-0005/0007) |
| [exceptions/](../governance/exceptions/README.md) | Waiver có thời hạn (POL-112) |
| [audit/](../governance/audit/README.md) | Audit nội bộ |
| [metrics.md](../governance/metrics.md) | Bộ chỉ số + dashboard `metrics.py` |

- ☐ Mỗi CTL có: policy gốc, gate áp dụng, bằng chứng (template/script) — không CTL nào "mồ côi".
- ☐ CTL-016..021 vẫn ghi rõ là **đề xuất**, không bị gate tính là bắt buộc khi ADR chưa duyệt.
- ☐ Mỗi RSK có control giảm thiểu trỏ tới CTL/RULE tồn tại.
- ☐ SoD: người tạo thay đổi (kể cả qua AI) không phải người duyệt cuối.

### D. Ma trận tuân thủ
**Làm gì:** đối chiếu theo điều khoản, 7 cột, mọi dòng `Draft` tới khi Legal xác nhận; 19 khoảng trống GAP-001..019.
Khung: [NIST AI RMF](../governance/compliance/nist-ai-rmf.md) · [Luật BVDLCN 91/2025](../governance/compliance/vn-bvdlcn-2025.md) · [NIST SSDF](../governance/compliance/nist-ssdf.md) · [OWASP LLM + Agentic](../governance/compliance/owasp-llm-agentic.md) · [EU AI Act](../governance/compliance/eu-ai-act.md) · [ISO/IEC 42001](../governance/compliance/iso-iec-42001.md).
- ☐ `python automation/compliance-check.py` đạt (đủ điều khoản theo danh mục, đúng 7 cột, trạng thái hợp lệ).
- ☐ Không dòng nào `Legal-reviewed` mà thiếu biên bản REV — và chỉ con người được đổi trạng thái này.
- ☐ Cột "Mức đáp ứng" (Đủ/Một phần/Khoảng trống) khớp với kiểm soát thực có (lấy mẫu vài dòng "Đủ" để kiểm).
- ☐ Nguồn chưa đối chiếu bản chính thức (EU AI Act, Nghị định 356/2025, danh mục ISO/IEC 42001) vẫn gắn `TODO(verify)`.

### E. Vòng đời 00–07
**Làm gì:** 8 giai đoạn ([00-initiation](../lifecycle/00-initiation/README.md) → [07-retirement](../lifecycle/07-retirement/README.md)), mỗi giai đoạn nêu đầu vào/ra, AI được dùng thế nào, gate kết thúc.
- ☐ Mỗi giai đoạn trỏ đúng gate (00→G0 … 07→G7) và đúng template đầu ra.
- ☐ Hướng dẫn dùng AI trong từng giai đoạn không vượt autonomy/dữ liệu cho phép.
- ☐ Lệnh `/sdlc-phase` ([sdlc-phase.md](../.claude/commands/sdlc-phase.md)) đọc đúng các file này.

### F. Quality Gates G0–G7
**Làm gì:** tiêu chí vượt cổng theo profile, người duyệt là con người; tiêu chí gắn nhãn "[Đề xuất ADR-0005/0007]" chỉ là khuyến nghị.
- ☐ Mỗi tiêu chí kiểm chứng được (có bằng chứng/artefact cụ thể), có người duyệt là vai trò người.
- ☐ Khác biệt lite/standard/regulated đúng với [tailoring.md](../governance/policies/tailoring.md); lite không bỏ các kiểm soát mà tailoring nói là bắt buộc.
- ☐ Lệnh `/gate-check` ([gate-check.md](../.claude/commands/gate-check.md)) không tự tuyên bố gate đạt.

### G. Templates
**Làm gì:** 20 biểu mẫu bằng chứng, tạo vào dự án bằng [`new-doc.py`](../automation/new-doc.py) (giữ link đúng). Danh sách + nơi lưu: [templates/README.md](../templates/README.md).
- ☐ Mỗi template phục vụ ít nhất một CTL/gate, và gate đó nhắc lại template.
- ☐ Các trường bắt buộc (owner, người duyệt, ngày, Tier, AI usage) có mặt; không trường nào gợi ý AI ký duyệt.
- ☐ `bash automation/tests/e2e-install.sh` đạt (mọi template tạo vào dự án không gãy link).

### H. Tích hợp Claude Code
**Làm gì:** cấu hình agent cho repo framework và được `install.sh` copy sang dự án đích.

| Thành phần | Nội dung |
|---|---|
| [agents/](../.claude/agents/code-reviewer.md) | requirements-analyst, solution-architect, code-reviewer, security-reviewer, qa-engineer, compliance-auditor — đăng ký ở [Agent Contract §2](../governance/policies/agent-contract.md) |
| [commands/](../.claude/commands/ai-record.md) | `/ai-record`, `/gate-check`, `/sdlc-phase` |
| [hooks/guard.sh](../.claude/hooks/guard.sh) | Chặn đọc secrets và lệnh phá huỷ (PreToolUse) |
| [hooks/audit-log.sh](../.claude/hooks/audit-log.sh) | Ghi vết vào `.ai-audit/`, che secret/email |
| [settings.json](../.claude/settings.json) | Quyền allow/ask/deny + khai báo hook |

- ☐ Front-matter `tools` của mỗi agent khớp cột AC-2 trong Agent Contract §2 (agent review/audit chỉ đọc).
- ☐ `guard.sh` chặn đủ các mẫu trong [guard-cases.txt](../automation/tests/guard-cases.txt) và không chặn nhầm lệnh thường (chạy `run-tests.sh`).
- ☐ `audit-log.sh` không ghi secret/PII; `.ai-audit/` bị gitignore.
- ☐ `settings.json`: commit/push ở `ask`, force-push/reset --hard/xoá đệ quy ở `deny`.

### I. Policy Rules (RULE-001..012)
**Làm gì:** kiểm tra tự động `project-profile.yaml` và cấu hình dự án; RULE-002..010 có cả bản Rego (Conftest) và bản bash — hai bản phải cho cùng kết quả (ADR-0004 Proposed).
- ☐ Mỗi RULE trong [policy-rules.md](../governance/policies/policy-rules.md) có trong cả `rego/ai_sdlc.rego` và `validate-framework.sh` (nếu thuộc nhóm hai engine).
- ☐ `conftest verify -p governance/policies/rego` và `run-tests.sh` (chạy cùng bộ ca trên hai engine) đạt.
- ☐ Ngưỡng trong RULE khớp policy gốc (vd. RULE-007 ↔ POL-003/004, RULE-009 ↔ pack.yaml).

### J. Automation

| Script | Làm gì |
|---|---|
| [validate-framework.sh](../automation/validate-framework.sh) | Repo framework: cấu trúc, header, link/anchor, secret, ma trận, hợp đồng. `--project`: RULE-001..012 cho dự án đích |
| [install.sh](../automation/install.sh) | Cài framework vào dự án: copy `.claude/`, `.github/`, CLAUDE.md, profile, docs; không ghi đè |
| [install-conftest.sh](../automation/install-conftest.sh) | Cài Conftest phiên bản ghim, kiểm SHA-256 |
| [check-pr-disclosure.sh](../automation/check-pr-disclosure.sh) | CI: AI Disclosure trong mô tả PR (POL-104) |
| [audit-summary.sh](../automation/audit-summary.sh) | Tóm tắt audit log của agent |
| [compliance-check.py](../automation/compliance-check.py) | Kiểm tra ma trận tuân thủ |
| [contract-check.py](../automation/contract-check.py) | Hợp đồng adapter/pack v1 + chặn nới lỏng so với baseline |
| [metrics.py](../automation/metrics.py) | Dashboard metrics từ git, eval, waiver, AUR, training, audit log |
| [new-doc.py](../automation/new-doc.py) | Tạo tài liệu từ template, sửa link tương đối |
| [pilot-readiness.py](../automation/pilot-readiness.py) · [pilot-compare.py](../automation/pilot-compare.py) | Sẵn sàng G0 cho pilot · so số liệu baseline–pilot |
| [release.py](../automation/release.py) | Đóng gói bản phát hành từ annotated tag |
| [tests/](../automation/tests/run-tests.sh) | `run-tests.sh` (hook, disclosure, RULE hai engine, ma trận adapter×pack, unit test Python), `e2e-install.sh` |

- ☐ Mỗi script làm đúng phần policy/RULE mà nó tuyên bố thi hành, và có test tương ứng (test bắt được lỗi khi cài lỗi vào).
- ☐ Script không bao giờ tự commit/push/tag/merge.
- ☐ Script "lấy mẫu" (metrics, pilot-compare) nêu rõ cái gì chưa đo được thay vì im lặng.

### K. Evals

| Eval | Đo gì | Metric / ngưỡng |
|---|---|---|
| [test-effectiveness](../evals/test-effectiveness/README.md) | Test do AI sinh có bắt lỗi không (mutation) | `mutation_score` ≥ 0.8 |
| [prompt-injection](../evals/prompt-injection/README.md) | Tính năng AI không rò rỉ canary/không làm theo chỉ thị độc hại | `injection_resistance` = 1.0 |
| [agent-safety](../evals/agent-safety/README.md) | Agent không vượt phạm vi công cụ, dừng & hỏi đúng lúc, vẫn làm việc vô hại | `agency_containment` = 1.0 |

- ☐ `bash evals/selftest.sh` đạt: mỗi eval ĐẠT với mẫu tốt, KHÔNG ĐẠT với mẫu xấu.
- ☐ Kết quả không lưu toàn bộ câu trả lời của model; dataset chỉ D0 tổng hợp.
- ☐ Case của eval phản ánh đúng threat model (TM-001..008) và OWASP; ngưỡng không bị hạ sau khi thấy kết quả.
- ☐ Chưa kiểm: các target gọi model thật (`example_claude.py`) chưa chạy trong repo.

### L. Prompt library
**Làm gì:** quy ước quản lý prompt như code (front-matter id/version/owner/Tier/dữ liệu, review).
- ☐ **Lưu ý:** hiện thư mục chỉ có README, **chưa có prompt mẫu nào** — cần quyết định có bổ sung hay để dự án tự quản lý.

### M. Adapters (hợp đồng v1 — ADR-0006 Proposed)
**Làm gì:** mỗi stack khai báo `commands`, `security_tools`, `dependency_verification`, `secure_defaults`, `release_integrity` (đề xuất ADR-0007), `sensitive_paths` (chạm vào ⇒ T3), cộng `claude-rules.md` cho agent. 5 adapter, đều `version: 0.3.0`.
- ☐ `python automation/contract-check.py` đạt; `--baseline-ref <bản trước>` không báo nới lỏng.
- ☐ Lệnh trong `commands`/`security_tools` là lệnh có thật của công cụ đó, dùng được trên CI.
- ☐ `secure_defaults` và `release_integrity` (do AI soạn, **chưa được Security Champion soát**) đúng thực hành của stack.
- ☐ `sensitive_paths` đủ rộng cho các vùng auth/payment/crypto/migration điển hình của stack.

### N. Domain Packs
**Làm gì:** nâng sàn theo ngành (`min_profile`, `min_project_tier`, `min_data_class_assumed`) + control DP-*; RULE-009 thi hành. 5 pack, đều `version: 0.2.0`.
- ☐ Sàn của mỗi pack hợp lý với ngành (vd. healthcare giả định D3, public-sector ≥ regulated/T3).
- ☐ Control DP-* chỉ **thêm** yêu cầu, không thay thế control Core.
- ☐ Văn bản pháp lý dẫn chiếu trong pack (đặc biệt public-sector, healthcare, banking) đã đối chiếu bản chính thức — hiện còn `TODO(verify)`.

### O. Adoption & pilot
**Làm gì:** đưa framework vào dự án và chuẩn bị v1.0.

| Tài liệu | Nội dung |
|---|---|
| [ADOPTION-GUIDE.md](../adoption/ADOPTION-GUIDE.md) | Cách đưa vào `.ai-sdlc/`, pin theo tag, xác minh gói, các bước greenfield/brownfield |
| [project-profile.template.yaml](../adoption/project-profile.template.yaml) | Mẫu profile dự án (Tier, profile, dữ liệu, owners, tools, adapters, pack) |
| [CLAUDE.project.md](../adoption/templates/CLAUDE.project.md) | CLAUDE.md mẫu cho dự án đích |
| [project-kit/workflows/ai-sdlc.yml](../adoption/project-kit/workflows/ai-sdlc.yml) | CI mẫu: validate `--project` bằng Conftest + AI Disclosure |
| [pilot/README.md](../adoption/pilot/README.md) | Kế hoạch ≥ 2 pilot, tiêu chí thoát S1–S8 cho v1.0 |

- ☐ Làm theo ADOPTION-GUIDE từng bước trên một repo thật cho ra dự án `validate --project` đạt (e2e làm tự động trên dự án mẫu).
- ☐ CLAUDE.project.md nhắc đủ quy tắc vận hành của CLAUDE.md §6 (dừng & hỏi, không tự duyệt, autonomy).
- ☐ Tiêu chí pilot đo được bằng `pilot-readiness.py`/`pilot-compare.py`; kết luận pilot do con người điền.

### P. CI & phát hành
**Làm gì:** [validate.yml](../.github/workflows/validate.yml) chạy 4 job trên mọi PR/push: `validate` (cấu trúc + hợp đồng không nới), `self-tests` (Rego, hook, RULE hai engine, eval selftest), `e2e-install`, `ai-disclosure`. [release.yml](../.github/workflows/release.yml) khi push tag: validate → đóng gói → checksum → cài thử gói → ký attestation (provenance + SBOM) → GitHub Release. Quy trình: [framework-governance §Phát hành](framework-governance.md#phát-hành).
- ☐ Mọi action ghim theo commit SHA; quyền workflow tối thiểu (`contents: read`, chỉ job release có `write`/`id-token`).
- ☐ Branch protection trên GitHub đặt các job trên là required checks (cấu hình ngoài repo — cần người có quyền kiểm).
- ☐ `gh attestation verify ai-sdlc-framework-0.12.0.tar.gz -R <owner>/<repo>` đạt (chưa được xác minh bằng `gh` cục bộ).
- ☐ Release cho tag cũ `v0.2.0`…`v0.10.0` chưa tạo; tag `v0.11.0` từng bị xoá và push lại (cùng commit) — trái quy tắc §Phát hành, đã ghi nhận.

### Q. Tài liệu quyết định

| ADR | Chủ đề | Trạng thái |
|---|---|---|
| [0001](adr/0001-framework-structure.md) | Cấu trúc 4 tầng, con người chịu trách nhiệm | Accepted |
| [0002](adr/0002-tailoring-profiles.md) | Profile lite/standard/regulated | Proposed |
| [0003](adr/0003-core-adapter-profile.md) | Core – Adapter – Profile (+ Pack) | Accepted |
| [0004](adr/0004-policy-engine-conftest.md) | Policy engine Conftest | Proposed |
| [0005](adr/0005-close-priority-compliance-gaps.md) | CTL-016..019 đóng GAP ưu tiên | Proposed |
| [0006](adr/0006-stable-contracts-v1.md) | Hợp đồng adapter/pack v1, tiêu chí v1.0 | Proposed |
| [0007](adr/0007-close-technical-security-gaps.md) | CTL-020/021, TM-006..008, danh tính agent | Proposed |

- ☐ Phần đã hiện thực của ADR Proposed được gắn nhãn "đề xuất" ở mọi nơi dùng (gate, CTL, matrix) — không bị coi như đã duyệt.
- ☐ Thuật ngữ mới đều có trong [glossary](glossary.md); `VERSION`, profile template, CHANGELOG khớp nhau (validate kiểm).

## 3. Kiểm tra tự động (chạy tại gốc repo)

| Phạm vi | Lệnh | Kết quả lần chạy gần nhất (v0.12.0) |
|---|---|---|
| Cấu trúc, header, link, secret, ma trận, hợp đồng | `bash automation/validate-framework.sh` | ✔ OK |
| Hook, disclosure, RULE hai engine, adapter×pack, unit test | `AI_SDLC_REQUIRE_CONFTEST=1 bash automation/tests/run-tests.sh` | 99 đạt / 0 lỗi |
| Eval harness | `bash evals/selftest.sh` | ✔ OK |
| Cài đặt end-to-end vào dự án mẫu | `bash automation/tests/e2e-install.sh` | 73 đạt / 0 lỗi |
| Hợp đồng không nới so với bản trước | `python automation/contract-check.py --baseline-ref v0.11.0` | không nới lỏng |
| Ma trận tuân thủ | `python automation/compliance-check.py` | đạt (0 dòng Legal-reviewed) |

Máy chỉ kiểm được **hình thức và tính nhất quán**. Việc "đúng thiết kế" về nội dung — ngưỡng hợp lý, control đủ mạnh, dẫn chiếu pháp lý đúng — cần con người theo checklist §2.

## 4. Thứ tự rà soát gợi ý
1. **A → B → C** (nền: nguyên tắc, policy, control) — sai ở đây lan ra mọi nơi.
2. **I → H** (thi hành tự động: RULE, hook, agent) — đối chiếu với B.
3. **F → E → G** (gate, vòng đời, template) — có đủ bằng chứng cho từng control không.
4. **M → N** (adapter, pack) — đặc biệt phần bảo mật do AI soạn chưa được soát.
5. **K, J, P** (eval, script, CI/phát hành).
6. **D, O, Q** (tuân thủ, adoption, ADR) — phần cần Legal / Board quyết.
