# Quy tắc agent — Python
<!-- Chép vào mục 4–6 của CLAUDE.md dự án, điền lệnh thực tế. -->

- Dùng đúng công cụ quản lý gói của repo (pip/Poetry/uv); không tạo lockfile thứ hai, không `pip install` ngoài lockfile.
- Thêm package: xác minh tên chính xác trên PyPI (typosquatting), pin version, nêu lý do trong PR.
- Không hard-code secret trong `settings.py`/`config.py`; đọc từ biến môi trường hoặc secret manager.
- Thay đổi authentication, permission, middleware, `SECRET_KEY`/`DEBUG`/`ALLOWED_HOSTS`, CORS → **T3**: dừng, cần Security review.
- Migration (Django/Alembic) → **T3**: tạo migration mới, không sửa migration đã áp dụng.
- SQL: dùng ORM hoặc truy vấn tham số hoá; không f-string/`%` vào câu SQL.
- Không dùng `eval`, `exec`, `pickle.loads`, `yaml.load` (không `SafeLoader`), `subprocess(..., shell=True)` với dữ liệu không tin cậy.
- Data/ML: không đưa dữ liệu thật D2+ vào notebook hay prompt; dùng dữ liệu tổng hợp/đã khử định danh.
- Test pytest phải fail khi logic sai; không mock chính hàm đang được kiểm tra.
