# AI-SDLC Framework

> Bộ framework tái sử dụng để **quản trị, vận hành và kiểm toán việc dùng AI trong toàn bộ vòng đời phát triển phần mềm (SDLC)** — từ cấp chính sách (governance) cho tới từng hoạt động delivery hằng ngày — và **mang được sang mọi dự án** nhờ kiến trúc Core – Adapter – Project Profile.

- **Phiên bản:** xem [VERSION](VERSION) · **Lịch sử thay đổi:** [CHANGELOG.md](CHANGELOG.md)
- **Ngôn ngữ tài liệu:** Tiếng Việt (thuật ngữ kỹ thuật giữ nguyên tiếng Anh)
- **Hướng dẫn cho AI agent (Claude Code):** [CLAUDE.md](CLAUDE.md)

---

## 1. Mục tiêu

1. **Tuân thủ ở mức tổ chức/khu vực công** — chính sách, vai trò, phân loại rủi ro, ánh xạ chuẩn (ISO/IEC 42001, NIST AI RMF, EU AI Act, ISO 27001, NIST SSDF, văn bản pháp lý Việt Nam…).
2. **Phủ toàn bộ SDLC** — Initiation → Requirements → Design → Implementation → Verification → Release → Operations → Retirement.
3. **Con người chịu trách nhiệm cuối cùng** — AI hỗ trợ, không bao giờ là bên chịu trách nhiệm (accountable).
4. **Audit-ready by default** — mọi hoạt động có AI hỗ trợ để lại bằng chứng truy vết được; luật quan trọng được **CI thi hành**.
5. **Portable** — Core không phụ thuộc dự án, stack hay vendor; khác biệt giữa dự án nằm ở Adapter, Domain Pack và Project Profile.

## 2. Kiến trúc: Core – Adapter – Project Profile

```
┌───────────────────────────────── UNIVERSAL CORE ─────────────────────────────────┐
│ Governance · Policy Rules · Workflow (8 phase) · Agent Contract · Quality Gates  │
│ Evaluation · Audit · Metrics · Templates · Claude Code config · CI scripts       │
└───────────────┬───────────────────────────┬───────────────────────────┬──────────┘
                │ chỉ được THÊM kiểm soát, không nới Core                │
┌───────────────▼──────────┐ ┌──────────────▼───────────┐ ┌─────────────▼────────────┐
│ STACK ADAPTER            │ │ STACK ADAPTER            │ │ STACK ADAPTER            │
│ java-spring · python     │ │ node-typescript          │ │ dotnet (+ legacy)        │
│ lệnh, SAST/SCA, vùng T3  │ │ (React / NestJS)         │ │ mobile (Android/iOS/…)   │
└───────────────┬──────────┘ └──────────────┬───────────┘ └─────────────┬────────────┘
                └───────────── chọn 1..n ───┼──────────────────────────┘
                                            │        ┌────────────────────────────────┐
                                            │        │ DOMAIN PACK (tuỳ chọn, chọn 1) │
                                            │◄───────│ banking · ecommerce ·          │
                                            │        │ enterprise-legacy ·            │
                                            │        │ public-sector · healthcare     │
                                            │        └────────────────────────────────┘
                              ┌─────────────▼──────────────┐
                              │ PROJECT PROFILE            │  project-profile.yaml
                              │ Tier · profile · dữ liệu · │  (kiểm tra bằng RULE-001..011)
                              │ adapters · pack · owners   │
                              └────────────────────────────┘
```

| Thành phần | Nằm ở | Thay đổi khi nào |
|---|---|---|
| **Core** | `governance/` `lifecycle/` `quality-gates/` `templates/` `prompts/` `evals/` `.claude/` `automation/` `.github/` | Hiếm; có version, ADR khi giảm kiểm soát |
| **Stack Adapter** | `adapters/<id>/` | Khi thêm/đổi công nghệ |
| **Domain Pack** | `domain-packs/<id>/` | Khi có ngành/bối cảnh mới |
| **Project Profile** | `project-profile.yaml` tại dự án | Mỗi dự án; đánh giá lại ở G0 |

Stack và ngành là **hai trục độc lập**: dự án ngân hàng có thể dùng Java hoặc .NET; adapter mô tả *làm thế nào*, domain pack mô tả *phải chặt đến đâu*. Xem [ADR-0003](docs/adr/0003-core-adapter-profile.md).

## 3. Nguyên tắc cốt lõi

| # | Nguyên tắc | Ý nghĩa vận hành |
|---|-----------|------------------|
| P1 | **Human accountability** | Mỗi artifact có một người chịu trách nhiệm có tên; AI không ký duyệt. |
| P2 | **Risk-based** | Mức kiểm soát tỷ lệ với Risk Tier (T1–T4) và profile (lite/standard/regulated). |
| P3 | **Traceability** | Requirement ⇄ Design ⇄ Code ⇄ Test ⇄ Release ⇄ AI Usage Record. |
| P4 | **Data-aware** | Phân loại dữ liệu quyết định cái gì được đưa vào AI. Secrets không bao giờ. |
| P5 | **Least privilege** | Agent theo Agent Contract; mức tự chủ (A0–A4) được cấp tường minh. |
| P6 | **Evidence by default** | Bằng chứng sinh ra như một phần của công việc (audit log tự động, eval results), không làm bù sau. |
| P7 | **Verify, don't trust** | Output của AI là *đề xuất chưa tin cậy* cho tới khi qua review + test. |
| P8 | **Transparency** | AI Disclosure trong mọi PR (CI kiểm tra), tài liệu, release notes. |
| P9 | **Continuous improvement** | Metrics, retrospective, framework có version. |
| P10 | **Core không bị nới** | Adapter, pack, dự án chỉ được thêm kiểm soát; nới cần waiver. |

## 4. Cấu trúc thư mục

```
ai-sdlc-framework/
├── README.md · CLAUDE.md · VERSION · CHANGELOG.md
│
├── governance/                # CORE – Quản trị
│   ├── policies/              # POL-001 AI Policy · 002 Data Classification · 003 Risk Tiering
│   │                          # 004 Autonomy · 005 Tailoring · 006 Agent Contract · 007 Policy Rules
│   │   └── rego/              # RULE-002..010 bằng Rego (OPA/Conftest) + unit test
│   ├── roles-raci.md · risk-register.md · compliance-mapping.md · metrics.md (+ automation/metrics.py)
│   ├── compliance/            # Ma trận theo điều khoản (NIST AI RMF, Luật BVDLCN 2025, SSDF, OWASP LLM/Agentic, EU AI Act, ISO/IEC 42001), GAP, biên bản Legal review
│   ├── exceptions/            # Quy trình waiver
│   └── audit/                 # Bằng chứng & hướng dẫn audit
├── lifecycle/00..07/          # CORE – 8 giai đoạn SDLC
├── quality-gates/             # CORE – G0–G7
├── templates/                 # CORE – 14 biểu mẫu
├── prompts/                   # CORE – thư viện prompt
├── evals/                     # CORE – eval chạy được: test-effectiveness, prompt-injection (+ selftest)
├── .claude/                   # CORE – agents, commands, hooks (guard.sh, audit-log.sh), settings
├── automation/                # CORE – install, validate, check-pr-disclosure, audit-summary, tests/
├── .github/                   # CI của repo framework + PR template
│
├── adapters/                  # STACK ADAPTERS: java-spring, node-typescript, dotnet, python, mobile
├── domain-packs/              # DOMAIN PACKS: banking, ecommerce, enterprise-legacy, public-sector, healthcare
│
├── adoption/                  # Hướng dẫn áp dụng, project-profile template, CLAUDE.md mẫu, workflow dự án, pilot/ (kế hoạch pilot v1.0)
└── docs/                      # Tài liệu về chính framework, glossary, ADRs
```

## 5. Vòng đời & Quality Gates

| Giai đoạn | Gate | Câu hỏi then chốt | Người duyệt (A + S) |
|-----------|------|-------------------|---------------------|
| 00 Initiation | **G0** | Được dùng AI không, Tier/profile nào? | Sponsor + Compliance |
| 01 Requirements | **G1** | Yêu cầu đầy đủ, kiểm chứng được, có owner? | Product Owner + BA |
| 02 Design | **G2** | Kiến trúc & threat model đã duyệt? | Architect + Security |
| 03 Implementation | **G3** | Code đã review, có AI disclosure, scan sạch? | Tech Lead (+ Security T3+) |
| 04 Verification | **G4** | Test/eval đạt ngưỡng? | QA Lead |
| 05 Release | **G5** | Đủ evidence, rollback, change approval? | Release Manager (+ CAB T3+) |
| 06 Operations | **G6** | Giám sát, incident, drift, metrics trong ngưỡng? | DevOps/SRE Lead |
| 07 Retirement | **G7** | Quyền/dữ liệu thu hồi, evidence lưu trữ? | Sponsor + Compliance |

Profile `lite` gộp G1+G2 và G4+G5 (không gộp G3). Chi tiết: [quality-gates](quality-gates/README.md), [tailoring](governance/policies/tailoring.md).

## 6. Risk Tier & Autonomy Level (tóm tắt)

| Tier | Ví dụ | Kiểm soát tối thiểu | Autonomy tối đa |
|------|-------|---------------------|-----------------|
| T1 Low | Tài liệu, boilerplate | 1 reviewer | A3 |
| T2 Medium | Business logic, test | Review + test + SAST/SCA | A3 |
| T3 High | Auth, payment, PII, IaC, migration (+ `sensitive_paths` của adapter) | 2 reviewer gồm Security + threat model | A2 |
| T4 Critical | Quyết định pháp lý/an toàn tự động, production trực tiếp | AI chỉ advisory, con người viết & quyết | A1 |

A4 (tự chủ trên production) cấm mặc định. Chi tiết: [risk-tiering](governance/policies/risk-tiering.md), [autonomy-levels](governance/policies/autonomy-levels.md).

## 7. Bắt đầu nhanh

### Áp dụng cho một dự án
```bash
git subtree add --prefix=.ai-sdlc <repo-url-framework> <tag> --squash
bash .ai-sdlc/automation/install.sh            # copy .claude/, .github/, tạo CLAUDE.md, project-profile.yaml, docs/
# điền project-profile.yaml (tier, profile, adapters, domain_pack, owners) và CLAUDE.md
bash .ai-sdlc/automation/validate-framework.sh --project   # dùng Conftest nếu có, không thì bash
```
Sau đó đặt job `compliance` và `ai-disclosure` làm required checks, rồi vượt **G0**. Chi tiết: [adoption/ADOPTION-GUIDE.md](adoption/ADOPTION-GUIDE.md).

### Phát triển chính framework
```bash
bash automation/validate-framework.sh   # cấu trúc, link/anchor, header, agent contract, secrets
bash automation/tests/run-tests.sh      # self-test guard, disclosure check, audit log
bash evals/selftest.sh                  # self-test eval harness (không gọi model)
```
Mọi thay đổi đi qua PR, cập nhật CHANGELOG và VERSION (SemVer). Xem [docs/framework-governance.md](docs/framework-governance.md).

## 8. Lộ trình

- [x] v0.1 — Khung cấu trúc, governance cốt lõi, 8 giai đoạn, gates, templates, agents, CI cơ bản
- [x] v0.2 — Core – Adapter – Profile; Agent Contract; Policy Rules thi hành bằng CI; AI disclosure check; hook guard; profile lite/standard/regulated; luật VN
- [x] v0.3 (phần 1) — Hook audit-log tự động + `audit-summary.sh`; evals chạy được (mutation score, prompt injection); self-test trong CI
- [x] v0.4 (v0.3 phần 2) — Adapter python, mobile; domain pack public-sector, healthcare; guard chặn khoá ký ứng dụng
- [x] v0.5 (phần 1) — Policy Rules chạy bằng OPA/Conftest (Rego + unit test), giữ nguyên ID luật, bash làm fallback ([ADR-0004](docs/adr/0004-policy-engine-conftest.md))
- [x] v0.6 (v0.5 phần 2) — Dashboard metrics tĩnh (`automation/metrics.py`: git, evals, waiver, AUR, training, audit log + số liệu nhập tay)
- [x] v0.7 — Ma trận tuân thủ theo điều khoản (**Draft**) cho NIST AI RMF và Luật BVDLCN 91/2025 + kiểm tra tự động
- [x] v0.8 (v0.7 phần 2) — Ma trận **Draft** cho NIST SSDF, OWASP LLM 2025 + Agentic 2026, EU AI Act (sau Digital Omnibus), ISO/IEC 42001; GAP-010..019. Chờ Legal xác nhận; ISO/IEC 42001 cần đối chiếu bản chuẩn
- [x] v0.9 — Đề xuất đóng GAP ưu tiên ([ADR-0005](docs/adr/0005-close-priority-compliance-gaps.md), Proposed): CTL-016..019 + template AI System Inventory, AI Impact Assessment (gồm hồ sơ DLCN, chuyển xuyên biên giới, FRIA), Data Card; thông báo pháp lý trong incident report; register thêm DLCN/exit plan/trần chi phí
- [x] v0.10 (chuẩn bị v1.0) — Hợp đồng Adapter/Pack v1 có `contract_version` + `contract-check.py` chặn nới lỏng so với bản trước trong CI; ma trận tương thích mọi adapter × pack; [kế hoạch pilot](adoption/pilot/README.md) + pilot report ([ADR-0006](docs/adr/0006-stable-contracts-v1.md), Proposed)
- [x] v0.11 — Tag phiên bản + workflow GitHub Release (checksum, SBOM); công cụ pilot (`pilot-readiness.py`, `pilot-compare.py`); [ADR-0007](docs/adr/0007-close-technical-security-gaps.md) (Proposed) đề xuất đóng GAP-010/011/012/014/019
- [x] v0.12 — Kiểm thử cài đặt end-to-end (`e2e-install.sh`, cả từ gói release) + `new-doc.py` tạo tài liệu từ template không gãy link; eval [agent-safety](evals/agent-safety/README.md) (agency quá mức, OWASP Agentic); bản phát hành ký artifact attestation (provenance SLSA + SBOM, Sigstore)
- [ ] v1.0 — Pilot trên ≥ 2 dự án khác stack & ngành (cần dự án thật — tiêu chí thoát ở [adoption/pilot §5](adoption/pilot/README.md#5-tiêu-chí-thoát-để-phát-hành-v10))

## 9. Lưu ý quan trọng

- **Ánh xạ tuân thủ chỉ mang tính tham chiếu** (`TODO(verify)`), cần Legal/Compliance xác nhận theo luật áp dụng. Framework không thay thế tư vấn pháp lý.
- Ngưỡng mặc định (30%/50 dòng cho "đáng kể", 24h báo sự cố, 3 năm lưu bằng chứng, ngưỡng metrics) là đề xuất khởi điểm — tổ chức hiệu chỉnh khi áp dụng.
- Policy Rules kiểm tra **khai báo**; tính trung thực được kiểm chứng bằng review và audit mẫu.
