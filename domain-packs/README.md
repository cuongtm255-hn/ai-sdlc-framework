# Domain Packs

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.10.0

Domain pack gói các **kiểm soát bổ sung theo ngành/bối cảnh nghiệp vụ** (ngân hàng, thương mại điện tử, doanh nghiệp có hệ thống cũ…). Domain pack **độc lập với stack**: một dự án ngân hàng có thể dùng Java hoặc .NET. Dự án chọn tối đa một pack chính trong `project-profile.yaml` → `domain_pack` (có thể để trống).

## Hợp đồng domain pack (v1 — [ADR-0006](../docs/adr/0006-stable-contracts-v1.md))
Mỗi pack là thư mục `domain-packs/<id>/` gồm:

| File | Nội dung |
|---|---|
| `pack.yaml` | **Bắt buộc:** `contract_version: 1`, `id`, `version` (SemVer), `min_profile` (lite/standard/regulated), `min_project_tier`, `min_data_class_assumed` — được `validate-framework.sh --project` kiểm tra (RULE-009) |
| `README.md` | Header chuẩn; control bổ sung (mã `DP-<PACK>-NNN`, gắn gate — **ít nhất một**); rủi ro bổ sung (gợi ý thêm vào risk register); văn bản pháp lý tham chiếu (`TODO(verify)`) |

## Quy tắc
1. Pack **chỉ được thêm** kiểm soát hoặc nâng sàn (profile/Tier tối thiểu); không nới Core.
2. Tiêu chí bổ sung của pack được kiểm tra trong cùng gate record với tiêu chí Core.
3. Văn bản pháp lý trong pack chỉ là tham chiếu; Legal xác nhận theo dự án.
4. Hạ sàn (`min_*`), xoá pack hoặc đổi nội dung `pack.yaml` mà không tăng version bị `contract-check.py` chặn trong CI (P10, ADR-0006).

## Danh sách

| ID | Bối cảnh | Sàn mặc định |
|---|---|---|
| [banking](banking/README.md) | Ngân hàng, tài chính, ví điện tử | profile `regulated`, ≥ T3 |
| [ecommerce](ecommerce/README.md) | Thương mại điện tử, cần delivery nhanh | profile `standard`, ≥ T2 |
| [enterprise-legacy](enterprise-legacy/README.md) | Doanh nghiệp, tích hợp/hiện đại hoá hệ thống cũ | profile `standard`, ≥ T2 |
| [public-sector](public-sector/README.md) | Cơ quan nhà nước, dịch vụ công, nhà thầu cho khu vực công | profile `regulated`, ≥ T3, dữ liệu D3 |
| [healthcare](healthcare/README.md) | Bệnh viện, hồ sơ bệnh án điện tử, telehealth, phần mềm hỗ trợ lâm sàng | profile `regulated`, ≥ T3, dữ liệu D3 |
