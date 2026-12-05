# Stack Adapters

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.4.0

Adapter chuyển các yêu cầu **trung lập công nghệ** của Core thành lệnh, công cụ và quy tắc cụ thể của một stack. Dự án chọn một hoặc nhiều adapter trong `project-profile.yaml` → `adapters` (vd. frontend React + backend Java).

## Hợp đồng adapter
Mỗi adapter là một thư mục `adapters/<id>/` gồm:

| File | Nội dung | Ánh xạ tới Core |
|---|---|---|
| `adapter.yaml` | `id`, `version`, lệnh build/test/lint, công cụ SAST/SCA/secret, `sensitive_paths` (đường dẫn mặc định T3) | CTL-007, CTL-008, risk-tiering |
| `README.md` | Header chuẩn, mô tả, bước CI gợi ý, Definition of Done cho stack | G3, G4 |
| `claude-rules.md` | Quy tắc cho AI agent riêng của stack, để chép vào mục 4–6 của `CLAUDE.md` dự án | Agent Contract |

## Quy tắc
1. Adapter **chỉ được thêm** kiểm soát hoặc làm cụ thể hoá; không được nới policy, gate, Tier hay Agent Contract của Core.
2. Tên công cụ trong adapter là **gợi ý**; dự án được thay công cụ tương đương nếu đáp ứng cùng control (ghi vào `framework.customizations`).
3. `sensitive_paths` là sàn: thay đổi chạm các đường dẫn này mặc định là **T3**.
4. Adapter có version riêng trong `adapter.yaml`; thay đổi adapter ghi vào CHANGELOG của framework.

## Danh sách adapter

| ID | Stack | Ghi chú |
|---|---|---|
| [java-spring](java-spring/README.md) | Java / Spring Boot (Maven hoặc Gradle) | |
| [node-typescript](node-typescript/README.md) | React (frontend) / NestJS (backend), TypeScript | |
| [dotnet](dotnet/README.md) | .NET (hiện đại) và .NET Framework (legacy) | Có hướng dẫn riêng cho legacy |
| [python](python/README.md) | Python — FastAPI / Django / Flask, data & ML | Quy tắc riêng cho notebook, model ML |
| [mobile](mobile/README.md) | Android, iOS, Flutter, React Native | OWASP MASVS; bảo vệ khoá ký ứng dụng |

Thêm adapter mới: sao chép một thư mục có sẵn, sửa 3 file, thêm dòng vào bảng trên, chạy `validate-framework.sh`.
