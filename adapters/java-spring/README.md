# Adapter: Java / Spring Boot

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Cấu hình máy đọc: [adapter.yaml](adapter.yaml) · Quy tắc cho agent: [claude-rules.md](claude-rules.md)

## CI gợi ý (bổ sung vào workflow của dự án)
1. Build + unit test + JaCoCo (ngưỡng coverage theo test plan)
2. Checkstyle/SpotBugs (fail khi có lỗi mức High)
3. Semgrep + FindSecBugs (SAST) — T2+
4. OWASP Dependency-Check (SCA) — fail khi CVSS ≥ 7 chưa xử lý
5. gitleaks (secret scan)
6. CycloneDX → SBOM (G5)
Pin mọi action/plugin theo commit SHA hoặc version cố định.

## Definition of Done cho stack (bổ sung G3/G4)
- [ ] Test cho service/controller mới; integration test với Testcontainers cho repository/DB khi đổi query
- [ ] Không có `@SuppressWarnings` / suppress SpotBugs mới mà không có lý do trong PR
- [ ] Migration Flyway/Liquibase có kịch bản rollback hoặc ghi chú không thể rollback (T3)
- [ ] Không log dữ liệu cá nhân/secret (kiểm tra `log.info(...)` mới)
