# Quản trị chính framework

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.11.0

## Versioning
SemVer: **MAJOR** = thay đổi policy/gate làm thay đổi nghĩa vụ của dự án (breaking) · **MINOR** = thêm control/template/agent tương thích · **PATCH** = sửa lỗi, làm rõ. Từ v1.0, phạm vi "breaking" theo giao diện công khai ở [ADR-0006 §3](adr/0006-stable-contracts-v1.md).

## Quy trình thay đổi
1. Mở issue/đề xuất; xác định tác động (breaking?).
2. PR: sửa tài liệu, cập nhật CHANGELOG & VERSION, chạy `automation/validate-framework.sh`.
3. Thay đổi làm **giảm** kiểm soát → bắt buộc ADR trong `docs/adr/` + AI Governance Board duyệt.
4. Phát hành (mục dưới); thông báo các dự án áp dụng kèm hướng dẫn nâng cấp.

## Phát hành
Người phát hành là **con người** (chủ sở hữu framework hoặc người được Board chỉ định). AI chỉ tạo tag khi người phát hành yêu cầu; push tag luôn do con người quyết định.
1. Trên `main` đã có commit phát hành: `VERSION`, `framework.version` trong profile template và mục `## [X.Y.Z]` trong CHANGELOG khớp nhau; CI xanh.
2. Tạo **annotated tag** trỏ vào commit đó: `git tag -a vX.Y.Z -m "AI-SDLC Framework vX.Y.Z"` (nên ký: `git tag -s`).
3. Push tag: `git push origin vX.Y.Z` → workflow [release](../.github/workflows/release.yml) chạy validate tại tag, rồi `automation/release.py` sinh `tar.gz`, `zip`, SBOM CycloneDX (`*.cdx.json` — Conftest và GitHub Actions được ghim), `SHA256SUMS`, release notes; tạo GitHub Release (bản `v0.*` là pre-release).
4. Thử lại cục bộ trước khi push: `python automation/release.py vX.Y.Z --out dist` rồi `cd dist && sha256sum -c SHA256SUMS`.
5. Tag đã push **không** được di chuyển hay xoá (dự án pin theo tag). Sai sót → phát hành bản PATCH mới.
6. Release cho tag cũ chưa có release: chạy workflow `release` bằng *Run workflow* với input `tag`.

## Soát xét định kỳ
Hàng năm hoặc khi đổi luật/chuẩn/nhà cung cấp/sau sự cố lớn. Ghi kết quả trong ADR hoặc CHANGELOG.

## Phản hồi từ dự án
Các dự án gửi bài học (retrospective G6/G7) về AI Governance Board để cải tiến framework.
