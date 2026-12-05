# Quy tắc agent — React / NestJS (TypeScript)
<!-- Chép vào mục 4–6 của CLAUDE.md dự án, điền lệnh thực tế. -->

- Dùng đúng package manager theo lockfile; không tạo lockfile thứ hai.
- Thêm package: xác minh tên chính xác trên npm (typosquatting), ưu tiên package phổ biến, có maintainer; nêu lý do trong PR.
- Không đưa secret vào biến môi trường phía client (`NEXT_PUBLIC_*`, `VITE_*`, `REACT_APP_*`).
- Thay đổi guard, strategy, middleware xác thực, CORS, cookie/session → **T3**: dừng, cần Security review.
- Migration (Prisma/TypeORM) → **T3**: tạo migration mới, không sửa migration đã áp dụng.
- React: không render HTML thô từ dữ liệu người dùng; escape mặc định của JSX là bắt buộc.
- NestJS: mọi input qua DTO + `ValidationPipe` (`whitelist: true`); không truy vấn raw SQL nối chuỗi.
- Test phải fail khi logic sai; không snapshot test để "cho qua".
