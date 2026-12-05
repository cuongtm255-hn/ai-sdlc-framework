# Quy tắc agent — .NET / .NET Framework
<!-- Chép vào mục 4–6 của CLAUDE.md dự án, điền lệnh thực tế. -->

- Xác định target framework trước khi sửa (`<TargetFramework>`); không dùng API không có trên target đó.
- Không tự nâng cấp TargetFramework, package lớn, hay chuyển .NET Framework → .NET: đây là **T3** cần ADR.
- Code legacy: **không refactor khi chưa có characterization tests** bao phủ hành vi bị ảnh hưởng; nếu chưa có, đề xuất viết test trước.
- Không đưa secret vào `appsettings*.json`, `web.config`, `App.config`.
- Thay đổi authentication/authorization, middleware pipeline (`Program.cs`/`Startup.cs`), EF migration → **T3**: dừng, cần Security review.
- SQL: dùng tham số (EF/Dapper parameters), không nối chuỗi; không dùng `BinaryFormatter`.
- Test xUnit/NUnit/MSTest theo framework sẵn có của repo.
