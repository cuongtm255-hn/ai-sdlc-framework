# Tailoring — profile áp dụng theo quy mô & rủi ro

**Mã:** POL-005 · **Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Mục đích: framework áp dụng được cho cả dự án nhỏ lẫn hệ thống quy định chặt, mà **không nới các kiểm soát cốt lõi**. Profile được chọn ở G0, ghi `risk.profile` trong `project-profile.yaml`.

## 1. Chọn profile

| Profile | Điều kiện (tất cả phải thoả) |
|---|---|
| **lite** | `project_tier` ≤ T2 · `max_data_class` ≤ D1 · `contains_ai_component: false` · không thuộc lĩnh vực quy định (`regulated_domain` rỗng) · đội ≤ ~10 người |
| **standard** | Mặc định cho mọi dự án không thuộc `lite` hay `regulated` |
| **regulated** | `project_tier` ≥ T3, **hoặc** dữ liệu D3, **hoặc** thuộc lĩnh vực quy định (tài chính, y tế, khu vực công, hạ tầng trọng yếu), **hoặc** sản phẩm có AI chịu luật AI |

Không chắc → chọn profile cao hơn. Đổi profile = đánh giá lại G0.

## 2. Khác biệt giữa các profile

| Hạng mục | lite | standard | regulated |
|---|---|---|---|
| G0 Initiation | ✔ (rút gọn: profile + tools + owners + training) | ✔ | ✔ + risk assessment do Security ký |
| G1 + G2 | **Gộp** thành một gate "Plan" (PO + Tech Lead duyệt) | Tách riêng | Tách riêng |
| G3 (mỗi PR) | ✔ — không được gộp/bỏ | ✔ | ✔ + Security cho T3+ |
| G4 + G5 | **Gộp** thành một gate "Ship" (Tech Lead + người kích hoạt release) | Tách riêng | Tách riêng + CAB |
| G6 | Mỗi 6 tháng | Mỗi quý | Mỗi quý + kiểm toán độc lập hàng năm |
| G7 | ✔ (checklist) | ✔ | ✔ + xác nhận Compliance |
| Threat model | Khi có thay đổi T3 (lúc đó dự án phải nâng profile) | T3+ | T3+ và mọi tích hợp AI |
| SBOM | Khuyến nghị | ✔ | ✔ |
| Metrics | Tối thiểu: % PR có AI, change failure rate, sự cố AI | Đầy đủ | Đầy đủ + báo cáo Governance Board |

## 3. Không được nới ở bất kỳ profile nào
- Review của con người trước khi merge; người duyệt gate là con người.
- AI Disclosure trong PR (CI check) và AUR theo POL-104 §3.
- Data classification: không D4 vào AI; deny-list/hook secrets.
- Autonomy tối đa theo Tier; A4 cấm mặc định.
- Báo sự cố AI trong 24h.
