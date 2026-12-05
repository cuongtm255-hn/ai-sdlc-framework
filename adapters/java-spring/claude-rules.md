# Quy tắc agent — Java / Spring Boot
<!-- Chép vào mục 4–6 của CLAUDE.md dự án, điền lệnh thực tế. -->

- Dùng đúng build tool của repo (Maven **hoặc** Gradle); không thêm build tool thứ hai.
- Thêm dependency: xác minh tồn tại trên registry, dùng version cố định, không dùng `LATEST`/`+`; nêu lý do trong PR.
- Không sửa `application*.yml|properties` để chứa secret; dùng biến môi trường/secret manager.
- Thay đổi `SecurityConfig`, filter chain, `@PreAuthorize`, CORS, CSRF → **T3**: dừng, nêu rủi ro, cần Security review.
- Migration DB (Flyway/Liquibase) → **T3**: không sửa migration đã áp dụng; tạo migration mới.
- SQL: chỉ dùng tham số hoá (JPA/`JdbcTemplate` với tham số), không nối chuỗi.
- Deserialize dữ liệu không tin cậy: không bật default typing của Jackson.
- Sinh test JUnit 5 + Mockito/AssertJ theo phong cách sẵn có; test phải fail khi logic sai.
