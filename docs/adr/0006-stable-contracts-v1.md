# ADR-0006: Ổn định hợp đồng Core – Adapter – Domain Pack (v1) và chính sách tương thích cho v1.0

- **Trạng thái:** Proposed
- **Ngày:** 2026-12-05
- **Người quyết định:** AI Governance Board (chờ duyệt) · chủ sở hữu framework
- **AI có tham gia soạn?** Có (Claude Code soạn nháp ADR, script kiểm tra, bộ pilot; con người review trước khi chấp nhận)

## Bối cảnh
- Roadmap v1.0 yêu cầu chạy thử (pilot) trên ≥ 2 dự án khác stack và ngành, và **ổn định hợp đồng Core/Adapter**.
- Tới v0.9, hợp đồng adapter/pack chỉ là mô tả trong README:
  - `validate-framework.sh` mới kiểm tra sự tồn tại của file và vài khoá của pack.yaml.
  - Không có gì ngăn một thay đổi vô tình xoá `sensitive_paths`, hạ sàn của pack hoặc xoá adapter mà dự án đang dùng. Đó là nới lỏng kiểm soát (P10) hoặc breaking change mà không ai nhận ra.
- Dự án pilot cần biết phần nào của framework là **giao diện ổn định**, được nâng cấp an toàn theo SemVer.

## Phương án
| Phương án | Ưu | Nhược |
|---|---|---|
| A. Giữ mô tả trong README | Không thêm công cụ | Vi phạm P10 và breaking change chỉ phát hiện được khi review thủ công |
| B. JSON Schema + thư viện YAML | Chuẩn, đầy đủ | Thêm phụ thuộc (PyYAML, jsonschema) cho CI và dự án |
| **C. Hợp đồng có số phiên bản (`contract_version`) + `contract-check.py` thư viện chuẩn, so với baseline trong CI** | Không thêm phụ thuộc; chặn nới lỏng tự động | Chỉ đọc tập con YAML mà hợp đồng quy định |

## Quyết định (đề xuất)
Chọn **C**.

### 1. Hợp đồng v1
Mỗi `adapter.yaml` và `pack.yaml` khai báo `contract_version: 1`; Core khai báo các phiên bản hỗ trợ (`SUPPORTED_CONTRACTS` trong `automation/contract-check.py`).

| | Khoá bắt buộc | File kèm theo |
|---|---|---|
| Adapter | `contract_version`, `id` (= tên thư mục), `version` (SemVer), `stack`, `commands.test`, `commands.lint`, `security_tools.{sast,sca,secret_scan,sbom}`, `dependency_verification`, `sensitive_paths` (≥ 1) | `README.md` (header chuẩn), `claude-rules.md` |
| Domain pack | `contract_version`, `id`, `version`, `min_profile`, `min_project_tier`, `min_data_class_assumed` | `README.md` có ≥ 1 control `DP-<PACK>-NNN` |

Khoá khác (vd. `commands.typecheck`, `legacy`, `standard`) là tuỳ chọn; thêm khoá tuỳ chọn không đổi hợp đồng.

### 2. Không nới lỏng (P10) — kiểm tra tự động trong CI
So với baseline (commit gốc của PR / commit trước khi push), mỗi điều sau là lỗi:
- xoá adapter hoặc pack;
- bỏ một `sensitive_paths`;
- hạ `min_profile`, `min_project_tier`, `min_data_class_assumed`;
- đổi nội dung adapter.yaml/pack.yaml mà không tăng `version`;
- đổi `contract_version`.

Ngoại lệ có chủ đích cần ADR riêng và dòng `Allow-Loosening: ADR-NNNN` trong mô tả PR (CI chuyển thành biến `AI_SDLC_ALLOW_LOOSENING`; không dùng biến cố định của repo). CI in rõ các thay đổi được chấp nhận.

### 3. Giao diện công khai của Core (ổn định từ v1.0)
Thay đổi các mục dưới đây theo hướng làm dự án đang tuân thủ bị **fail CI** hoặc **phải đổi file** là **MAJOR**:
- Schema `project-profile.yaml`: tên khoá và giá trị hợp lệ.
- ID và ý nghĩa của POL, CTL, RULE, G0–G7. Thông điệp lỗi bắt đầu bằng ID RULE.
- Bố cục `.ai-sdlc/` và đường dẫn dự án tham chiếu: `automation/validate-framework.sh --project`, `install.sh`, `check-pr-disclosure.sh`, `.claude/hooks/*`.
- Tên template và thư mục bằng chứng (`docs/…`).
- Hợp đồng adapter/pack (§1).

Ngoài ra:
- **MINOR:** thêm khoá tuỳ chọn, adapter/pack, template, control khuyến nghị, tiêu chí gate dạng tài liệu. CHANGELOG phải có mục "Impact".
- **PATCH:** sửa lỗi không đổi hành vi đã công bố.
- Siết một RULE tự động làm dự án đang pass trở thành fail là **MAJOR**, dù về bản chất là thêm kiểm soát. Có thể phát hành trước ở dạng cảnh báo (MINOR), rồi chuyển thành lỗi ở MAJOR kế tiếp.

### 4. Tiêu chí phát hành v1.0
Xem [adoption/pilot/README.md §5](../../adoption/pilot/README.md#5-tiêu-chí-thoát-để-phát-hành-v10). Tóm tắt:
1. ≥ 2 pilot khác stack **và** khác ngành hoàn thành, có báo cáo theo template.
2. Đạt tiêu chí thành công đã định.
3. Không có thay đổi breaking với hợp đồng v1 trong thời gian pilot (hoặc mọi thay đổi đều có ADR).
4. ADR-0002, 0004, 0005, 0006 đã được Board quyết định.

## Hệ quả
- Adapter và pack hiện có thêm `contract_version: 1` và tăng version lên 0.2.0. Không đổi hành vi với dự án.
- CI của repo framework chạy `contract-check.py --baseline-ref <base>`. Repo fork hoặc adapter nội bộ của tổ chức chạy được lệnh tương tự.
- Hợp đồng v2 (nếu cần) phải được Core hỗ trợ song song v1 ít nhất một MINOR trước khi bỏ v1 ở MAJOR.
