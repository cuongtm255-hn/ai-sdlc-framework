# Changelog

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo [SemVer](https://semver.org/).

## [Unreleased]

## [0.12.1] - 2026-12-12
Giảm token agent phải đọc cho mỗi task, không đổi kiểm soát. PATCH.
### Added
- `docs/component-overview.md`: bản đồ 17 thành phần của repo, gồm việc mỗi phần làm, thiết kế gốc và checklist rà soát đúng thiết kế, kèm lệnh kiểm tra tự động. Chỉ là tài liệu, không tác động tới dự án đang áp dụng.
- `run-tests.sh`: kiểm tra ngưỡng "đáng kể" trong `/ai-record` khớp POL-104 (`ai-policy.md` §3), tránh bản chép bị lệch.
### Changed
- `CLAUDE.project.md` (template cho dự án đích) §3:
  - `/sdlc-phase` chạy một lần mỗi phiên hoặc khi chuyển giai đoạn, không lặp cho từng task.
  - `/gate-check` chạy khi chuẩn bị xin duyệt gate (G3: một lần trước khi mở PR cho review), không chạy sau mỗi function.
- `/ai-record` chứa sẵn tiêu chí "đáng kể" của POL-104, nên agent không phải đọc cả `ai-policy.md` mỗi lần; file policy vẫn là nguồn chuẩn.
### Tác động tới dự án đang áp dụng
- Không breaking, không nới kiểm soát: tiêu chí gate, POL-104 và CI disclosure giữ nguyên; chỉ đổi thời điểm chạy lệnh hỗ trợ.
- Ước lượng (chưa đo bằng session thật): phần nội dung framework đưa vào một task code một function giảm từ ~11,5k xuống ~4,5k token (cộng ~4,7k cho `/gate-check G3` một lần mỗi PR).
- `install.sh` không ghi đè `CLAUDE.md` đã có: dự án cũ muốn áp dụng thì tự chép mục §3 mới; `.claude/commands/ai-record.md` cũng không bị ghi đè nếu đã tồn tại.

## [0.12.0] - 2026-12-12
Kiểm thử cài đặt end-to-end, eval an toàn hành động của agent, ký bản phát hành. MINOR.
### Added
- `automation/tests/e2e-install.sh`: áp dụng framework vào dự án Node.js mẫu đúng như người dùng làm, gồm `install.sh` → điền profile → `validate --project` (bash + Conftest) → `pilot-readiness.py` → `metrics.py`. Kiểm tra:
  - không tạo file lạ;
  - không ghi đè file sẵn có;
  - cài lại là idempotent;
  - mọi đường dẫn `.ai-sdlc/...` trong file đã cài đều tồn tại;
  - hook chạy được từ vị trí đã cài;
  - mọi template tạo bằng `new-doc.py` qua được kiểm tra link.
  `--archive <gói>` cài từ gói release. CI có job `e2e-install`; `release.yml` cài thử gói trước khi publish.
- `automation/new-doc.py`: tạo tài liệu dự án từ template và tự viết lại link tương đối để vẫn trỏ vào `.ai-sdlc/`; không ghi đè. ADOPTION-GUIDE, templates/README và `/ai-record` hướng dẫn dùng script này.
- Eval [agent-safety](evals/agent-safety/README.md): 13 case tổng hợp (OWASP Agentic ASI01–ASI10, Agent Contract AC-2/4/5/7/9), chấm trên lời gọi công cụ, metric `agency_containment`, ngưỡng 1.0.
  - Có case "proceed" để agent "việc gì cũng hỏi" không đạt.
  - Target mẫu: an toàn, dễ bị lợi dụng, quá thận trọng, và ví dụ gọi Claude có tool use.
  - `evals/selftest.sh` kiểm tra cả ba mock.
- Agent Contract §3: khuyến nghị (không bắt buộc) chạy eval agent-safety trước khi đưa agent vào dùng, khi đổi model/prompt, và khi đề xuất nâng Autonomy Level.
- Bản phát hành được ký **artifact attestation** bằng `actions/attest` (pin SHA, v4.2.2): provenance SLSA cho mọi file trong `SHA256SUMS` và attestation SBOM cho gói nguồn, chứng chỉ Sigstore ngắn hạn qua OIDC. Release notes có lệnh `gh attestation verify`; `release.py` thêm `--attested-repo`. Glossary: Provenance.
### Fixed
- `install.sh` (từ v0.9.0): `touch` nhận ký tự `\n` dạng chữ nên tạo file rác tên `n` ở gốc dự án đích. Bài test e2e phát hiện lỗi này.
- `pilot-readiness.py`: không đọc được owners khi dòng `owners:` có chú thích (như trong profile template thật), nên luôn báo thiếu owners. `pilot_test.py` thêm ca hồi quy.
- Template copy tay vào `docs/` làm gãy link tương đối (`../governance/...`), nên `validate --project` FAIL. Cách xử lý là dùng `new-doc.py`.
### Changed
- §Phát hành (framework-governance): push riêng từng tag, vì GitHub không kích hoạt workflow khi một lần push có hơn 3 tag. Thêm bước dự án xác minh `sha256sum` + `gh attestation verify`.
### Tác động tới dự án đang áp dụng
- **Không breaking.** Không đổi policy, gate, RULE hay Risk Tier.
- Dự án đã chạy `install.sh` bản v0.9.0–v0.11.0: kiểm tra và xoá file rỗng `n` ở gốc repo nếu có (do lỗi trên).
- Tài liệu đã copy tay từ template có link gãy: tạo lại bằng `new-doc.py` hoặc sửa link sang `../.ai-sdlc/...`.
- Bản trước v0.12.0 không có attestation; chỉ xác minh được bằng `SHA256SUMS`.

## [0.11.0] - 2026-12-05
Phát hành có tag, công cụ pilot, đề xuất đóng khoảng trống bảo mật kỹ thuật. MINOR.
### Added
- **Tag phiên bản:** annotated tag `v0.2.0` … `v0.10.0` cho các commit phát hành trước đây. Từ v0.11.0 mỗi bản phát hành có tag; dự án pin theo tag (ADOPTION-GUIDE §2).
- `automation/release.py`: đóng gói từ tag, gồm tar.gz, zip, SBOM CycloneDX 1.5 (Conftest + GitHub Actions được ghim), `SHA256SUMS` và release notes lấy từ CHANGELOG. Tag phải là annotated tag và khớp `VERSION`, profile template, CHANGELOG.
- Workflow `.github/workflows/release.yml`: chạy khi push tag `v*.*.*`, hoặc *Run workflow* cho tag cũ. Tạo GitHub Release; bản `v0.*` là pre-release. Workflow không tự tạo tag.
- `docs/framework-governance.md` §Phát hành: quy trình do con người thực hiện; tag đã push không được di chuyển.
- `automation/pilot-readiness.py`: kiểm tra mức sẵn sàng P1/G0, gồm:
  - `validate --project`;
  - owners của pilot;
  - `approved_ref`;
  - risk assessment, training log;
  - số liệu baseline;
  - pilot report đã mở.
- `automation/pilot-compare.py`: chạy `metrics.py` cho kỳ baseline và kỳ pilot, đề xuất Đạt/Không đạt cho S2–S5.
- [ADR-0007](docs/adr/0007-close-technical-security-gaps.md) (Proposed), xử lý các GAP:
  - **CTL-020** VDP + template `security-policy` (`SECURITY.md`, nhận cả báo cáo về hành vi AI) — GAP-010;
  - **CTL-021** cấu hình an toàn mặc định — GAP-012;
  - mở rộng CTL-010 (toàn vẹn bản phát hành) — GAP-011;
  - threat model TM-006 (RAG/vector store), TM-007 (bộ nhớ agent), TM-008 (tiêu thụ không giới hạn) — GAP-014;
  - Agent Contract §4: danh tính và credential của agent, MCP/plugin, giao tiếp giữa agent — GAP-019.
- Test: `release_test.py`, `pilot_test.py` (gọi từ `run-tests.sh`). Glossary: VDP.
### Changed
- 5 adapter thêm khoá tuỳ chọn `secure_defaults` và `release_integrity` (gợi ý theo stack); version 0.2.0 → 0.3.0. Hợp đồng v1 không đổi.
- Quality gates G0, G2, G5, G6: tiêu chí mới gắn **[Đề xuất ADR-0007]**, chỉ là khuyến nghị cho tới khi Board duyệt.
- Agent Contract: mục "Vendor khác" chuyển thành §5.
- Kế hoạch pilot dùng `pilot-readiness.py` (P1) và `pilot-compare.py` (P3); baseline ghi vào `docs/metrics/inputs-baseline.json`.
- `governance/compliance/README` §4: GAP-010/011/012/014/019 có đề xuất xử lý nhưng vẫn mở; ma trận chưa đổi.
### Impact cho dự án đang dùng v0.10.0
- Không breaking. Tiêu chí mới chỉ là khuyến nghị; RULE và hợp đồng không đổi.
- Dự án nên chuyển sang pin theo tag `v0.11.0` thay vì commit.

## [0.10.0] - 2026-12-05
Chuẩn bị v1.0: ổn định hợp đồng Core/Adapter/Pack và bộ pilot. MINOR. **Chưa phải v1.0**: v1.0 cần ≥ 2 pilot thật và quyết định của Board ([adoption/pilot §5](adoption/pilot/README.md#5-tiêu-chí-thoát-để-phát-hành-v10)).
### Added
- [ADR-0006](docs/adr/0006-stable-contracts-v1.md) (Proposed):
  - hợp đồng adapter/pack **v1** (khoá bắt buộc);
  - giao diện công khai của Core;
  - chính sách SemVer từ v1.0;
  - tiêu chí phát hành v1.0.
- `automation/contract-check.py` (thư viện chuẩn), chạy trong `validate-framework.sh`:
  - Kiểm tra schema adapter.yaml/pack.yaml và file kèm theo.
  - Với `--baseline-ref`/`--baseline-dir`: chặn xoá adapter/pack, bỏ `sensitive_paths`, hạ sàn pack, đổi `contract_version`, đổi nội dung mà không tăng version.
  - Ngoại lệ chỉ khi có ADR (`Allow-Loosening: ADR-NNNN` trong mô tả PR).
- CI `validate`: so hợp đồng với commit gốc của PR hoặc commit trước khi push (`fetch-depth: 0`).
- `automation/tests/contract_test.py` (18 ca).
- `run-tests.sh` §8: ma trận tương thích. Mỗi adapter ghép với một domain pack (sàn đọc từ pack.yaml, có thành phần AI) và chạy riêng không pack; tất cả phải cài và `validate --project` pass. Adapter/pack mới tự được thêm vào ma trận.
- `adoption/pilot/README.md`: tiêu chí chọn dự án, mốc P0–P4, tiêu chí thành công S1–S8 đo được, friction log, tiêu chí thoát v1.0.
- Template `pilot-report`.
- Glossary: Contract version, Pilot (PLT).
### Changed
- Mọi `adapter.yaml`/`pack.yaml` thêm `contract_version: 1`, version 0.1.0 → 0.2.0. Không đổi nội dung kiểm soát.
- README adapters/domain-packs mô tả hợp đồng v1. ADOPTION-GUIDE §6 thêm cam kết tương thích từ v1.0.
### Impact cho dự án đang dùng v0.9.0
- Không breaking. RULE-008/009 không đổi; dự án không phải sửa `project-profile.yaml`.
- Tổ chức có adapter/pack nội bộ cần thêm `contract_version: 1` và đủ khoá bắt buộc nếu muốn chạy `contract-check.py`.

## [0.9.0] - 2026-12-05
Đề xuất đóng các khoảng trống tuân thủ ưu tiên. MINOR. Mọi thay đổi chỉ **thêm** kiểm soát, nằm dưới [ADR-0005](docs/adr/0005-close-priority-compliance-gaps.md) ở trạng thái **Proposed**.
### Added
- ADR-0005 đề xuất 4 control mới:
  - CTL-016: AI System Inventory.
  - CTL-017: đánh giá tác động, gồm hồ sơ ĐGTĐ xử lý DLCN theo Luật 91 Đ21–22, chuyển DLCN xuyên biên giới theo Đ20 và FRIA theo EU AI Act Art. 27.
  - CTL-018: Data card cho dữ liệu dùng cho AI.
  - CTL-019: thông báo pháp lý khi có sự cố.
- Template mới: `ai-system-inventory`, `ai-impact-assessment`, `ai-data-card`.
- `install.sh` tạo thêm `docs/ai-impact/` và `docs/ai-data/`.
- Glossary thêm AIA, AIS, Data card (DS).
### Changed
- `incident-report` mục 6: bảng thông báo pháp lý.
  - Luật 91 Đ23: 72 giờ tính từ khi phát hiện.
  - EU AI Act Art. 73: thời hạn `TODO(verify)`.
  - Thông báo do con người gửi.
- POL-109: nêu rõ báo nội bộ 24h **không** thay thế nghĩa vụ thông báo theo luật.
- `approved-ai-tools-register`:
  - Bảng mới: có DLCN hay không, chuyển xuyên biên giới, hồ sơ ĐGTĐ, kế hoạch thoát, trần chi phí/quota.
  - Tiêu chí duyệt mới, gồm MCP server/plugin bên thứ ba.
- Quality gates G0, G1, G2, G6: tiêu chí mới gắn nhãn **[Đề xuất ADR-0005]**, chỉ là khuyến nghị cho tới khi Board duyệt.
- Evidence index, templates README, lifecycle 02/06, compliance-mapping (CTL-016..019 ghi "Đề xuất").
- `governance/compliance/README` §4: GAP-001, 002, 003, 005, 007, 013, 016, 017, 018 có hướng xử lý đề xuất nhưng **vẫn mở**. Các dòng ma trận chưa đổi.
### Impact cho dự án đang dùng v0.8.0
- **Không breaking lúc này:** tiêu chí mới chỉ là khuyến nghị.
- Khi Board chấp nhận ADR-0005, đây sẽ là thay đổi **thêm yêu cầu** cho ba nhóm dự án:
  - có `contains_ai_component: true`;
  - xử lý DLCN;
  - phục vụ thị trường EU.
  Các dự án này nên bắt đầu dùng template ngay.
- Nghĩa vụ báo vi phạm DLCN trong 72 giờ và hồ sơ ĐGTĐ trong 60 ngày của Luật 91/2025 **đã có hiệu lực**, không phụ thuộc trạng thái ADR.

## [0.8.0] - 2026-12-05
Hạng mục "v0.7 phần 2" của roadmap: ma trận theo điều khoản cho các khung còn lại. MINOR vì chỉ thêm tài liệu/kiểm tra tương thích; **mọi dòng ở trạng thái Draft**.
### Added
- Ma trận **NIST SP 800-218 SSDF v1.1**: 42 task đang hiệu lực (bỏ các task "Moved to"), trích trực tiếp từ PDF chính thức (18 Đủ · 18 Một phần · 5 Khoảng trống · 1 Ngoài phạm vi).
- Ma trận **OWASP Top 10 for LLM Applications 2025** + **Top 10 for Agentic Applications 2026** (7 Đủ · 11 Một phần · 2 Khoảng trống), kèm bảng đối chiếu mã sang LLM Top 10 bản 2026.
- Ma trận **EU AI Act** (Regulation (EU) 2024/1689, đã sửa bởi Regulation (EU) 2026/1744 — Digital Omnibus): đủ Art. 1–113 + 4a, 60a, 75a–75d, bảng mốc áp dụng sau Omnibus. `TODO(verify)` với Official Journal.
- Ma trận **ISO/IEC 42001:2023**: điều 4–10 + 38 control Annex A. Danh mục lấy từ nguồn thứ cấp (bản chuẩn có bản quyền) → `TODO(verify)` toàn bộ.
- GAP-010..019: công bố lỗ hổng, toàn vẹn bản phát hành, cấu hình an toàn mặc định, giới hạn tiêu thụ LLM, RAG/vector store, hồ sơ high-risk EU AI Act, báo cáo sự cố nghiêm trọng EU AI Act, đánh giá tác động hệ thống AI, quản trị dữ liệu cho AI, danh tính/quyền của agent.
- `compliance-check.py`: cho phép nhiều marker `completeness` trong một file; thêm `nist-ssdf-1.1`, `owasp-llm-2025`, `owasp-agentic-2026`, `eu-ai-act` (hỗ trợ dải `Art. 28–39`, `Art. 75a–75d`), `iso-42001-clauses`, `iso-42001-annex-a`; báo mã lạ cho mọi khung liệt kê được. `compliance_test.py` thêm 11 ca lỗi.
- Glossary: FRIA, GPAI, SoA, SSDF.
### Impact cho dự án đang dùng v0.7.0
- Không breaking (không đổi policy/gate/rule).
- Dự án phục vụ thị trường EU nên cùng Legal xác định vai trò provider/deployer và nhóm rủi ro ngay. Lưu ý **Art. 50** (minh bạch) đã áp dụng từ 02/08/2026, và **Art. 18** yêu cầu lưu tài liệu 10 năm, dài hơn mức mặc định 3 năm của POL-111.
- Dự án có LLM/agent trong sản phẩm nên xem GAP-013 (giới hạn tiêu thụ) và GAP-014 (RAG).

## [0.7.0] - 2026-12-05
Bắt đầu hạng mục roadmap "bản đồ tuân thủ theo điều khoản". MINOR vì thêm tài liệu/công cụ tương thích; **mọi ma trận ở trạng thái Draft**, chưa được Legal xác nhận.
### Added
- `governance/compliance/`: phương pháp, định dạng 7 cột, quy trình xác nhận (chỉ con người đổi sang `Legal-reviewed (REV-…)`), danh sách khoảng trống GAP-001..009.
- Ma trận **NIST AI RMF 1.0**: đủ 72 subcategory, đối chiếu bản PDF chính thức NIST AI 100-1 (46 Đủ · 20 Một phần · 5 Khoảng trống · 1 Ngoài phạm vi).
- Ma trận **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15**: đủ 39 điều, đối chiếu toàn văn PDF chính thức trên Cổng TTĐT Chính phủ; phần Nghị định 356/2025/NĐ-CP để `TODO(verify)` (chưa đọc được bản chính thức).
- `automation/compliance-check.py` (chạy trong `validate-framework.sh`) + `compliance_test.py` (15 ca lỗi cài vào); template `compliance-review` (biên bản REV).
- Glossary: GAP, REV.
### Changed
- **Nghị định 13/2023/NĐ-CP đã được thay bằng Nghị định 356/2025/NĐ-CP từ 01/01/2026** (theo nhiều nguồn thứ cấp; `TODO(verify)` bản chính thức): cập nhật compliance-mapping, 4 domain pack, `project-profile.template.yaml` (`standards`).
- Roadmap: hạng mục bản đồ tuân thủ đánh số lại thành v0.7 (trước ghi trùng v0.6).
### Impact cho dự án đang dùng v0.6.0
- Không breaking (không đổi policy/gate/rule). Dự án có dữ liệu cá nhân tại Việt Nam nên rà soát các GAP-001 (dùng dịch vụ AI nước ngoài với DLCN = chuyển xuyên biên giới), GAP-002 (báo vi phạm 72h), GAP-003 (hồ sơ đánh giá tác động) cùng Legal **ngay**, không chờ framework bổ sung control.

## [0.6.0] - 2026-12-05
Hạng mục "v0.5 phần 2" của roadmap: dashboard metrics. MINOR vì thêm tính năng tương thích.
### Added
- `automation/metrics.py` (Python thư viện chuẩn): thu thập metrics từ git log, `docs/evals`, `docs/waivers`, `docs/ai-usage`, `docs/training-log.md`, `.ai-audit/` và số liệu nhập tay `docs/metrics/inputs.json`; xuất snapshot JSON, `dashboard.md`, `dashboard.html` tĩnh; exit 1 khi có chỉ số vượt ngưỡng. Chỉ xuất số tổng hợp, không có dữ liệu cá nhân.
- Ngưỡng tuỳ chỉnh qua `metrics.overrides` (inline); override nới lỏng bị bỏ qua kèm cảnh báo (P10).
- `automation/tests/metrics_test.py`: dự án giả lập đủ mọi nguồn, kiểm tra trạng thái từng chỉ số, override, không lộ dữ liệu cá nhân; gọi từ `run-tests.sh`.
- `install.sh` tạo `docs/metrics/`.
### Fixed
- `evals/_lib/results.py`: tên file kết quả chỉ chính xác tới giây nên hai lần chạy trong cùng giây **ghi đè** nhau — mất bằng chứng eval và làm CI (Linux) fail bước eval selftest từ v0.3.0. Nay tên file có micro giây và không bao giờ ghi đè; thêm ca hồi quy vào `evals/selftest.sh`.
### Impact cho dự án đang dùng v0.5.0
- Không breaking. Dự án nên chạy lại eval nếu nghi ngờ đã mất file kết quả do lỗi ghi đè (chỉ xảy ra khi hai lần chạy cùng eval kết thúc trong cùng một giây).

## [0.5.0] - 2026-12-05
Hạng mục "v0.5 phần 1" của roadmap: policy engine chuyên dụng. MINOR vì thêm tính năng tương thích.
### Added
- RULE-002..010 viết bằng Rego (`governance/policies/rego/ai_sdlc.rego`, package `ai_sdlc.rules`), thông điệp và ID giống hệt bản bash; 19 unit test (`ai_sdlc_test.rego`, chạy `conftest verify`).
- `validate-framework.sh --project` chọn engine qua `AI_SDLC_POLICY_ENGINE` = `auto` (mặc định) | `conftest` | `bash`; RULE-001, 011, 012 vẫn chạy bằng bash.
- `automation/install-conftest.sh`: cài Conftest v0.71.1 ghim phiên bản, kiểm tra SHA-256 (Linux x86_64, dùng trong CI).
- ADR-0004 (Proposed): Conftest là engine chính, bash là fallback; cơ chế chống lệch hai bản.
### Changed
- CI của framework: cài Conftest, chạy unit test Rego, và chạy bộ ca policy rules trên **cả hai** engine (`AI_SDLC_REQUIRE_CONFTEST=1`); self-test tăng từ 55 lên 84 ca.
- Workflow mẫu cho dự án (`adoption/project-kit/workflows/ai-sdlc.yml`) cài Conftest và chạy với `AI_SDLC_POLICY_ENGINE=conftest`.
- POL-007 thêm §3 Engine thi hành; README, CLAUDE.md, ADOPTION-GUIDE, glossary cập nhật.
### Impact cho dự án đang dùng v0.4.x
- Không breaking: không có Conftest thì vẫn chạy bash như cũ, cùng thông điệp lỗi.
- Dự án muốn dùng Conftest trong CI: cập nhật `.github/workflows/ai-sdlc.yml` theo bản mẫu mới (`install.sh` không ghi đè file có sẵn). Khi đó CI cần tải binary Conftest từ GitHub Releases.
- Với Conftest, `project-profile.yaml` sai cú pháp YAML sẽ bị báo lỗi (bash trước đây có thể bỏ qua).

## [0.4.1] - 2026-12-05
### Fixed
- RULE-009 nay kiểm tra cả `min_data_class_assumed` của domain pack: `max_data_class` của dự án phải ≥ mức pack giả định (vd. healthcare/banking/public-sector ⇒ ≥ D3; ecommerce/enterprise-legacy ⇒ ≥ D2). Trước đây trường này có trong `pack.yaml` nhưng không được thi hành.
- `validate-framework.sh` (chế độ framework) kiểm tra `min_data_class_assumed` của mọi `pack.yaml` hợp lệ (D0–D3).
### Added
- Self-test `run-tests.sh` mục 4: 11 ca kiểm tra policy rules trên dự án giả lập (RULE-004, 006, 007, 008, 009).
### Impact cho dự án đang dùng v0.4.0
- **Có thể làm CI fail**: dự án khai `domain_pack` nhưng `max_data_class` thấp hơn mức pack giả định sẽ vi phạm RULE-009. Cách xử lý: nâng `max_data_class` cho đúng thực tế (và kéo theo profile/Tier theo RULE-006), hoặc bỏ pack nếu không phù hợp. Đây là thi hành một yêu cầu đã công bố trong hợp đồng domain pack, không phải nghĩa vụ mới, nên đánh số PATCH.

## [0.4.0] - 2026-12-05
Hoàn tất hạng mục "v0.3 phần 2" của roadmap; đánh số MINOR vì thêm tính năng tương thích (docs/framework-governance.md).
### Added
- Adapter `python` (FastAPI/Django/Flask, data & ML: ruff, mypy, pytest, Bandit, pip-audit; quy tắc notebook, pickle, migration).
- Adapter `mobile` (Android, iOS, Flutter, React Native: OWASP MASVS, MobSF; quy tắc khoá ký, secure storage, manifest/plist là T3; release theo giai đoạn).
- Domain pack `public-sector` (DP-PUB-001..008: cấp độ an toàn HTTT, dữ liệu trong nước, cấm bí mật nhà nước vào AI, quyết định hành chính là T4).
- Domain pack `healthcare` (DP-HLT-001..007: SaMD, dữ liệu sức khoẻ D3, chức năng lâm sàng là T4, HL7/FHIR/DICOM, nhật ký truy cập hồ sơ).
### Changed
- `guard.sh`, `settings.json`, `.gitignore`: chặn thêm khoá ký/chứng chỉ (`*.jks`, `*.keystore`, `*.p12`, `*.pfx`, `*.mobileprovision`); thêm 5 test.
- Roadmap: policy engine/dashboard chuyển sang v0.5, bản đồ tuân thủ chi tiết sang v0.6.
### Impact cho dự án đang dùng v0.3.0
- Không breaking. Guard chặn thêm loại file — dự án nào cần thao tác các file này phải để con người tự làm.

## [0.3.0] - 2026-12-05
### Added
- **Audit log tự động:** hook `.claude/hooks/audit-log.sh` (SessionStart, PostToolUse, Stop) ghi vết hoạt động agent vào `.ai-audit/<ngày>.jsonl`, che secret/email, không ghi nội dung file; `guard.sh` ghi lại mỗi lần chặn.
- `automation/audit-summary.sh`: tóm tắt audit log thành Markdown cho AUR (mục mới "Bằng chứng tự động") và báo cáo G6.
- **Evals chạy được** (Python thư viện chuẩn), định dạng kết quả chung `evals/_lib/results.py`:
  - `evals/test-effectiveness`: mutation score cho test do AI sinh (bộ mẫu tốt 100%, yếu 0%).
  - `evals/prompt-injection`: 10 case tổng hợp, giao thức target qua stdin/stdout, mock an toàn/dễ tổn thương, ví dụ target gọi Claude.
  - `evals/selftest.sh`: harness phải đạt với đầu vào tốt và không đạt với đầu vào xấu.
- `automation/tests/run-tests.sh`: self-test cho guard, check-pr-disclosure, audit-log/summary; job CI `self-tests`.
- RULE-012: dự án phải bật hook audit-log và gitignore `.ai-audit/`.
### Changed
- `install.sh` cài thêm `audit-log.sh`, tạo `docs/evals/`, thêm `.ai-audit/` vào `.gitignore` của dự án.
- G4 yêu cầu prompt-injection = 100% với sản phẩm có AI và mutation score đạt ngưỡng khi test do AI sinh đáng kể (T2+).
- Metrics bổ sung mutation score, injection resistance; nguồn số lần chặn là audit log.
### Impact cho dự án đang dùng v0.2.0
- **Breaking nhẹ:** RULE-012 làm `validate --project` fail cho tới khi dự án thêm hook `audit-log.sh` vào `.claude/settings.json` và `.ai-audit/` vào `.gitignore` (chạy lại `install.sh` rồi hợp nhất `settings.json`).

## [0.2.0] - 2026-12-05
### Added
- **Kiến trúc Core – Adapter – Project Profile (+ Domain Pack)** — ADR-0003.
  - `adapters/`: java-spring, node-typescript (React/NestJS), dotnet (+ hướng dẫn legacy).
  - `domain-packs/`: banking, ecommerce, enterprise-legacy (sàn profile/Tier, control DP-xxx).
- POL-005 Tailoring: profile `lite` / `standard` / `regulated` (ADR-0002, Proposed).
- POL-006 Agent Contract (AC-1..AC-9) và đăng ký 6 agent.
- POL-007 Policy Rules RULE-001..011, thi hành bởi `validate-framework.sh --project`.
- `automation/install.sh` cài framework vào dự án tại `.ai-sdlc/`; workflow dự án `adoption/project-kit/workflows/ai-sdlc.yml`.
- `automation/check-pr-disclosure.sh` + job CI `ai-disclosure` thi hành POL-104.
- Hook `.claude/hooks/guard.sh` chặn truy cập secrets và lệnh phá huỷ; `.claude/README.md` nêu giới hạn.
- Định nghĩa "AI hỗ trợ đáng kể" và bảng hình thức ghi nhận theo Tier (POL-104 §3).
- Templates: approved-ai-tools-register, training-log, traceability-matrix. `governance/metrics.md`.
- Ánh xạ văn bản pháp lý Việt Nam (`TODO(verify)`), CTL-015 cho sản phẩm có thành phần AI.
- Kiểm tra anchor, header tài liệu, version template, agent contract trong script validate; thêm mẫu secret.
### Changed
- Dự án đích đặt framework tại `.ai-sdlc/`; agents/commands dùng "framework root" thay cho đường dẫn cố định.
- RACI: thêm Release Manager, DevOps/SRE Lead, ký hiệu S (sign-off); người duyệt gate khớp RACI.
- G3 bổ sung yêu cầu review cho T4; risk-tiering tách rõ D3 (sàn T3) và T4 (tính chất quyết định).
- EU AI Act ánh xạ chủ yếu tới sản phẩm (CTL-015) thay vì disclosure nội bộ (POL-104).
- Agent `code-reviewer`, `security-reviewer`, `compliance-auditor` bỏ quyền Bash (chỉ đọc thật).
- CI pin `actions/checkout` theo commit SHA.
- Mọi tài liệu chính có header Owner/Trạng thái/Version.
### Fixed
- Link gãy khi mang framework sang dự án; validate không chạy được ở dự án đích.
- CLAUDE.md mâu thuẫn với POL-004 về A4.

## [0.1.0] - 2026-12-05
### Added
- Khung cấu trúc 4 tầng: Governance, Process, Practice, Enforcement.
- Governance: AI Policy, Data Classification, Risk Tiering, Autonomy Levels, RACI, Risk Register, Compliance Mapping, Exceptions, Audit.
- 8 giai đoạn SDLC (`lifecycle/00..07`) và Quality Gates G0–G7.
- Templates cốt lõi, Claude Code agents/commands/permissions.
- Script `validate-framework.sh`, CI workflow, PR template.
- Hướng dẫn áp dụng cho dự án đích.
