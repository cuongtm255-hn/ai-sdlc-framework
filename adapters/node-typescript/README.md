# Adapter: React / NestJS (TypeScript)

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Cấu hình máy đọc: [adapter.yaml](adapter.yaml) · Quy tắc cho agent: [claude-rules.md](claude-rules.md)

## CI gợi ý
1. Cài đặt theo lockfile (`npm ci` / `pnpm install --frozen-lockfile`)
2. `tsc --noEmit` + ESLint (fail khi có lỗi)
3. Unit test (Jest/Vitest) + coverage; E2E cho luồng chính (Playwright/Cypress, supertest)
4. Semgrep (SAST) — T2+
5. `npm audit --audit-level=high` hoặc tương đương (SCA)
6. gitleaks; CycloneDX → SBOM (G5)

## Definition of Done cho stack
- [ ] Không thêm `any` mới không có lý do; strict mode giữ nguyên
- [ ] Frontend: không `dangerouslySetInnerHTML` với dữ liệu chưa sanitize; không lưu token trong `localStorage` nếu chính sách dự án cấm
- [ ] Backend: DTO có validation (`class-validator`/`ValidationPipe`); guard cho endpoint mới
- [ ] Lockfile được cập nhật cùng thay đổi dependency
