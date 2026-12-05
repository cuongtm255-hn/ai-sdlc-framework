# Adapter: Python (FastAPI / Django / Flask, data & ML)

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.4.0

Cấu hình máy đọc: [adapter.yaml](adapter.yaml) · Quy tắc cho agent: [claude-rules.md](claude-rules.md)

## CI gợi ý
1. Cài đặt theo lockfile (`uv sync --frozen` / `poetry install` / `pip install -r` với version đã pin)
2. `ruff check` + `ruff format --check`; `mypy` cho package có type hint
3. `pytest` + coverage
4. Bandit + Semgrep (SAST) — T2+
5. `pip-audit` (SCA) — fail khi có lỗ hổng High+ chưa xử lý
6. gitleaks; `cyclonedx-py` → SBOM (G5)

Mutation testing cho test do AI sinh: `mutmut` hoặc `cosmic-ray`; báo cáo theo metric `mutation_score` như [evals/test-effectiveness](../../evals/test-effectiveness/README.md) (bản eval đó chạy trực tiếp với code Python).

## Definition of Done cho stack (bổ sung G3/G4)
- [ ] Không thêm `# type: ignore`, `# noqa`, `# nosec` mà không có lý do trong PR
- [ ] Django: migration mới đã review SQL (`sqlmigrate`) — T3; không sửa migration đã áp dụng
- [ ] Không log dữ liệu cá nhân/secret; không `print()` dữ liệu nhạy cảm
- [ ] Notebook (`.ipynb`) không chứa output có dữ liệu thật trước khi commit (dùng `nbstripout`)
- [ ] Model ML: ghi nguồn dữ liệu huấn luyện, version, chỉ số đánh giá; không load file pickle không rõ nguồn
