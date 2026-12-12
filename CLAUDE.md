# CLAUDE.md — AI-SDLC Framework

Tệp này hướng dẫn Claude Code (và các AI agent khác) khi làm việc **trong repo framework này**. Với dự án đích, dùng bản mẫu `adoption/templates/CLAUDE.project.md` (được `automation/install.sh` tạo sẵn).

## 1. Mục đích repo

Đây là **framework quản trị + vận hành AI cho SDLC**, tái sử dụng cho nhiều dự án theo kiến trúc **Core – Adapter – Project Profile** (+ Domain Pack). Sản phẩm của repo là *tài liệu, template, cấu hình, script kiểm tra* — không phải ứng dụng. Xem [README.md](README.md).

## 2. Quy tắc bất biến (không được vi phạm)

1. **Người chịu trách nhiệm cuối cùng là con người.** Không ghi AI là approver/owner (A hoặc S) trong bất kỳ tài liệu, gate hay RACI nào.
2. **Không đưa secrets, credentials, PII thật** vào repo, prompt, ví dụ hay log. Dùng placeholder (`<API_KEY>`, `user@example.com`).
3. **Không tự ý hạ thấp kiểm soát.** Mọi thay đổi làm giảm yêu cầu của gate/policy/Risk Tier phải đi kèm ADR trong `docs/adr/` và được người dùng xác nhận rõ ràng.
4. **Core không bị nới bởi Adapter/Domain Pack** (P10): adapter và pack chỉ được thêm kiểm soát hoặc nâng sàn.
5. **Không bịa dẫn chiếu pháp lý/chuẩn/công cụ.** Chỉ trích dẫn khi chắc chắn; nếu không chắc, ghi `TODO(verify)` và nói rõ với người dùng.
6. **Hành động khó hoàn tác hoặc hướng ra ngoài** (push, force-push, xoá file hàng loạt, publish, gọi dịch vụ ngoài) → hỏi trước.
7. **Output của AI là đề xuất chưa tin cậy** cho tới khi con người review (P7). Báo cáo trung thực: cái gì đã kiểm tra, cái gì chưa.

## 3. Cấu trúc & nơi đặt nội dung

| Cần thêm/sửa… | Đặt ở | Thuộc |
|---|---|---|
| Chính sách, vai trò, rủi ro, tuân thủ, metrics | `governance/` (policy: `governance/policies/`, mã POL-xxx) | Core |
| Ma trận tuân thủ theo điều khoản | `governance/compliance/<khung>.md` (7 cột, mọi dòng `Draft` tới khi Legal xác nhận) | Core |
| Luật kiểm tra tự động | `governance/policies/policy-rules.md` (RULE-xxx) + `governance/policies/rego/` (Rego + test) + fallback bash trong `automation/validate-framework.sh` — sửa cả hai bản | Core |
| Mô tả một giai đoạn SDLC | `lifecycle/NN-<phase>/README.md` | Core |
| Tiêu chí cổng chất lượng | `quality-gates/` | Core |
| Biểu mẫu | `templates/` (đuôi `.template.md`) | Core |
| Prompt / eval | `prompts/`, `evals/` | Core |
| Sub-agent / slash command / hook | `.claude/agents/` (đăng ký trong agent-contract.md §2), `.claude/commands/`, `.claude/hooks/` | Core |
| Script | `automation/` | Core |
| Hỗ trợ một stack công nghệ | `adapters/<id>/` (adapter.yaml theo hợp đồng v1 — ADR-0006, README.md, claude-rules.md); đổi nội dung ⇒ tăng `version` | Adapter |
| Kiểm soát theo ngành | `domain-packs/<id>/` (pack.yaml, README.md) | Domain Pack |
| Hướng dẫn/mẫu cho dự án đích | `adoption/` | Adoption |
| Quyết định thiết kế framework | `docs/adr/NNNN-<slug>.md` | Docs |

Đổi cấu trúc thư mục ⇒ cập nhật: README (§2, §4), `automation/validate-framework.sh`, `automation/install.sh` (nếu ảnh hưởng dự án đích), `CHANGELOG.md`.

## 4. Quy ước viết tài liệu

- **Ngôn ngữ:** tiếng Việt; thuật ngữ kỹ thuật/tên chuẩn giữ tiếng Anh.
- **Tên file:** `kebab-case.md`; thư mục giai đoạn đánh số `NN-`; template kết thúc `.template.md`.
- **Header bắt buộc** (trong 6 dòng đầu) cho mọi tài liệu chính, trừ template, ADR, `claude-rules.md`: `**Owner:** <vai trò> · **Trạng thái:** Draft|Approved|Deprecated · **Version:** x.y.z` — script validate kiểm tra.
- **Ngắn gọn, kiểm chứng được:** ưu tiên bảng/checklist; mỗi yêu cầu có tiêu chí đạt/không đạt.
- **Link tương đối**, anchor phải tồn tại (script kiểm tra).
- **Thuật ngữ nhất quán** theo `docs/glossary.md`. Thuật ngữ mới → thêm vào glossary.
- **Mã định danh:** POL (policy), CTL (control), RULE (luật tự động), G0–G7 (gate), RSK (rủi ro), AC (agent contract), DP-<PACK> (control của domain pack), GAP (khoảng trống tuân thủ), REV (biên bản Legal review), AIS (hệ thống AI trong sản phẩm), AIA (đánh giá tác động), DS (data card), PLT (pilot report), AUR, WVR, REQ, PRM.

## 5. Quy trình làm việc khi sửa framework

1. Đọc tài liệu liên quan trước khi sửa; không giả định.
2. Thay đổi nhỏ, tập trung; một PR = một chủ đề; mô tả PR theo `.github/PULL_REQUEST_TEMPLATE.md` (CI kiểm tra AI Disclosure).
3. Chạy `bash automation/validate-framework.sh` trước khi báo hoàn thành; sửa hook/script/eval thì chạy thêm `bash automation/tests/run-tests.sh` và `bash evals/selftest.sh`; sửa `install.sh`, template hay thứ được cài vào dự án đích thì chạy thêm `bash automation/tests/e2e-install.sh`.
4. Cập nhật `CHANGELOG.md`, `VERSION` (SemVer) và `framework.version` trong `adoption/project-profile.template.yaml` (script kiểm tra khớp).
5. Với mỗi thay đổi policy/gate/rule: nêu rõ **tác động** tới dự án đang áp dụng (breaking hay không).
6. Commit theo Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`). Chỉ commit/push khi người dùng yêu cầu.

## 6. Khi AI hỗ trợ dự án đích (tóm tắt vận hành)

- Framework nằm ở `.ai-sdlc/`; đọc `project-profile.yaml` để biết Tier, profile, adapters, domain pack, giai đoạn.
- Tuân theo **Agent Contract** (POL-006): chỉ hoạt động trong Autonomy Level được cấp, mặc định **A2–A3**. Không bao giờ tự vận hành ở A4 — A4 chỉ khi có waiver hợp lệ, kill-switch và audit liên tục (POL-004); agent không tự nâng level của mình.
- Thay đổi chạm `sensitive_paths` của adapter → coi là **T3**.
- AI Disclosure trong PR + AI Usage Record theo POL-104 §3 (`/ai-record`).
- **Dừng và hỏi** khi: chạm T3/T4, dữ liệu Confidential trở lên, yêu cầu mơ hồ ảnh hưởng bảo mật/pháp lý, hoặc gate chưa được duyệt.
- Không bỏ qua gate, không tự duyệt, không merge/deploy thay con người.

## 7. Lệnh & công cụ

| Mục đích | Lệnh |
|---|---|
| Kiểm tra repo framework | `bash automation/validate-framework.sh` |
| Kiểm tra dự án đích (RULE-001..012) | `bash .ai-sdlc/automation/validate-framework.sh --project` (`AI_SDLC_POLICY_ENGINE=auto\|conftest\|bash`) |
| Unit test luật Rego | `conftest verify -p governance/policies/rego` |
| Cài framework vào dự án | `bash .ai-sdlc/automation/install.sh` |
| Kiểm tra AI Disclosure của PR (CI) | `PR_BODY="..." bash automation/check-pr-disclosure.sh` |
| Self-test script & hook | `bash automation/tests/run-tests.sh` |
| Self-test eval harness | `bash evals/selftest.sh` |
| Kiểm thử cài đặt end-to-end (dự án mẫu; `--archive <gói>` để thử gói release) | `bash automation/tests/e2e-install.sh` |
| Tạo tài liệu dự án từ template (link không gãy) | `python .ai-sdlc/automation/new-doc.py <template> <đích>` |
| Chạy eval | `python evals/<eval>/run.py …` (xem `evals/README.md`) |
| Tóm tắt audit log của agent | `bash automation/audit-summary.sh [--session|--branch|--since]` |
| Kiểm tra ma trận tuân thủ | `python automation/compliance-check.py` |
| Kiểm tra hợp đồng adapter/pack (v1) | `python automation/contract-check.py [--baseline-ref <ref>]` |
| Đóng gói bản phát hành từ tag (thử cục bộ) | `python automation/release.py vX.Y.Z --out dist` — tag do con người tạo/push (docs/framework-governance.md) |
| Pilot: sẵn sàng G0 / so số liệu baseline–pilot | `python .ai-sdlc/automation/pilot-readiness.py` · `python .ai-sdlc/automation/pilot-compare.py --baseline A:B --pilot C:D` |
| Dashboard metrics (G6) | `python automation/metrics.py [--since … --until …]` → `docs/metrics/` |
| Kiểm tra tiêu chí một gate | `/gate-check <G0..G7>` |
| Tạo AI Usage Record | `/ai-record` |
| Xem hướng dẫn giai đoạn | `/sdlc-phase <tên-giai-đoạn>` |

Sub-agent (`.claude/agents/`, đăng ký ở `governance/policies/agent-contract.md`): `requirements-analyst`, `solution-architect`, `code-reviewer`, `security-reviewer`, `qa-engineer`, `compliance-auditor`. Hook `.claude/hooks/guard.sh` chặn truy cập secrets và lệnh phá huỷ; `.claude/hooks/audit-log.sh` ghi vết vào `.ai-audit/` (không commit). Guard so khớp cả chuỗi lệnh, nên lệnh Bash có *nhắc tới* mẫu nguy hiểm (kể cả trong heredoc) cũng bị chặn: đưa nội dung đó vào file script rồi chạy file.

## 8. Việc chưa làm / cần xác nhận

- Ánh xạ tuân thủ: ma trận theo điều khoản (Draft) cho NIST AI RMF, Luật 91/2025, NIST SSDF, OWASP LLM/Agentic, EU AI Act, ISO/IEC 42001 (`governance/compliance/`); Nghị định 356/2025 và EU AI Act chưa đối chiếu bản chính thức; danh mục ISO/IEC 42001 lấy từ nguồn thứ cấp; 19 khoảng trống GAP chờ AI Governance Board quyết định. Không đổi dòng nào sang `Legal-reviewed` — chỉ con người làm việc đó.
- ADR-0002 (profile lite), ADR-0004 (policy engine Conftest) ADR-0006 (hợp đồng adapter/pack v1, tiêu chí phát hành v1.0), ADR-0007 (CTL-020/021, TM-006/007, danh tính agent — tiêu chí "Đề xuất ADR-0007" chỉ là khuyến nghị) và ADR-0005 (CTL-016..019 đóng GAP ưu tiên; tiêu chí gate gắn nhãn "Đề xuất ADR-0005" chỉ là khuyến nghị) đang ở trạng thái Proposed — chờ AI Governance Board duyệt.
- v1.0 cần ≥ 2 pilot thật ([adoption/pilot](adoption/pilot/README.md)); AI không được tự tuyên bố v1.0 hay điền kết luận pilot thay con người.
- Dashboard metrics chưa tự đo rework, defect escape, SAST theo nhóm AI (cần dữ liệu tracker/scanner của dự án). Văn bản pháp lý trong domain pack public-sector/healthcare đều `TODO(verify)`.
