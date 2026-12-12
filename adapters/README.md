# Stack Adapters

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.11.0

Adapter chuyển các yêu cầu **trung lập công nghệ** của Core thành lệnh, công cụ và quy tắc cụ thể của một stack. Dự án chọn một hoặc nhiều adapter trong `project-profile.yaml` → `adapters` (vd. frontend React + backend Java).

## Hợp đồng adapter (v1 — [ADR-0006](../docs/adr/0006-stable-contracts-v1.md))
Mỗi adapter là một thư mục `adapters/<id>/` gồm:

| File | Nội dung | Ánh xạ tới Core |
|---|---|---|
| `adapter.yaml` | **Bắt buộc:** `contract_version: 1`, `id` (= tên thư mục), `version` (SemVer), `stack`, `commands.test`, `commands.lint`, `security_tools.{sast,sca,secret_scan,sbom}`, `dependency_verification`, `sensitive_paths` (≥ 1, đường dẫn mặc định T3). Khoá tuỳ chọn thường dùng: `secure_defaults` (CTL-021), `release_integrity` (CTL-010) — đề xuất ADR-0007 | CTL-007, CTL-008, risk-tiering |
| `README.md` | Header chuẩn, mô tả, bước CI gợi ý, Definition of Done cho stack | G3, G4 |
| `claude-rules.md` | Quy tắc cho AI agent riêng của stack, để chép vào mục 4–6 của `CLAUDE.md` dự án | Agent Contract |

## Quy tắc
1. Adapter **chỉ được thêm** kiểm soát hoặc làm cụ thể hoá; không được nới policy, gate, Tier hay Agent Contract của Core.
2. Tên công cụ trong adapter là **gợi ý**; dự án được thay công cụ tương đương nếu đáp ứng cùng control (ghi vào `framework.customizations`).
3. `sensitive_paths` là sàn: thay đổi chạm các đường dẫn này mặc định là **T3**.
4. Adapter có version riêng trong `adapter.yaml`; đổi nội dung thì **phải tăng version** và ghi vào CHANGELOG của framework.
5. `automation/contract-check.py` kiểm tra hợp đồng (trong `validate-framework.sh`) và, trong CI, chặn so với bản trước: xoá adapter, bỏ `sensitive_paths`, đổi `contract_version`, đổi nội dung mà không tăng version. Ngoại lệ chỉ khi có ADR và dòng `Allow-Loosening: ADR-NNNN` trong mô tả PR.

## Danh sách adapter

| ID | Stack | Ghi chú |
|---|---|---|
| [java-spring](java-spring/README.md) | Java / Spring Boot (Maven hoặc Gradle) | |
| [node-typescript](node-typescript/README.md) | React (frontend) / NestJS (backend), TypeScript | |
| [dotnet](dotnet/README.md) | .NET (hiện đại) và .NET Framework (legacy) | Có hướng dẫn riêng cho legacy |
| [python](python/README.md) | Python — FastAPI / Django / Flask, data & ML | Quy tắc riêng cho notebook, model ML |
| [mobile](mobile/README.md) | Android, iOS, Flutter, React Native | OWASP MASVS; bảo vệ khoá ký ứng dụng |

Thêm adapter mới: sao chép một thư mục có sẵn, sửa 3 file, thêm dòng vào bảng trên, chạy `validate-framework.sh` và `automation/tests/run-tests.sh` (ma trận tương thích tự thêm adapter mới).
