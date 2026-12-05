# Adapter: .NET / .NET Framework (legacy)

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Cấu hình máy đọc: [adapter.yaml](adapter.yaml) · Quy tắc cho agent: [claude-rules.md](claude-rules.md)

## CI gợi ý
1. `dotnet build -warnaserror` + analyzers
2. `dotnet test` + coverlet
3. Semgrep / security analyzers (SAST) — T2+
4. `dotnet list package --vulnerable --include-transitive` (SCA)
5. gitleaks; CycloneDX → SBOM (G5)

## Legacy (.NET Framework, hệ thống cũ)
Rủi ro lớn nhất khi dùng AI với code cũ: AI "hiện đại hoá" làm đổi hành vi mà không ai phát hiện vì thiếu test.
- **Trước khi AI refactor**: viết **characterization tests** ghi lại hành vi hiện tại (kể cả hành vi "sai" đang được dựa vào).
- Refactor theo bước nhỏ (strangler fig), mỗi bước một PR, giữ nguyên hành vi.
- Nâng cấp framework/runtime (.NET Framework → .NET) là thay đổi **T3** + có ADR.
- Dùng AI để **tài liệu hoá** code cũ (tri thức ngầm) là hoạt động được khuyến khích ở A1.

## Definition of Done cho stack
- [ ] Không thêm `#pragma warning disable` không có lý do
- [ ] Secret không nằm trong `appsettings*.json`/`web.config` (dùng User Secrets/Key Vault/biến môi trường)
- [ ] EF migration mới có kiểm tra script SQL sinh ra (T3)
- [ ] Legacy: characterization tests pass trước và sau thay đổi
