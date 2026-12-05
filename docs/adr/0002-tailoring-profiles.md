# ADR-0002: Profile áp dụng lite / standard / regulated

- **Trạng thái:** Proposed — chờ AI Governance Board duyệt
- **Ngày:** 2026-12-05
- **Người quyết định:** AI Governance Board
- **AI có tham gia soạn?** Có (Claude Code, theo yêu cầu của chủ sở hữu framework)

## Bối cảnh
Bản 0.1.0 bắt mọi dự án đi đủ 8 gate tách rời. Với dự án nhỏ, rủi ro thấp, chi phí này khiến đội bỏ qua framework — rủi ro tuân thủ còn lớn hơn. CLAUDE.md quy định thay đổi làm **giảm** kiểm soát phải có ADR; profile `lite` gộp gate nên thuộc diện này.

## Các phương án đã xem xét
| Phương án | Ưu | Nhược |
|---|---|---|
| Giữ nguyên, dùng waiver cho dự án nhỏ | Không đổi policy | Waiver tràn lan, mất ý nghĩa ngoại lệ |
| Bỏ gate tuỳ ý theo dự án | Linh hoạt | Không nhất quán, khó audit |
| **Profile chuẩn hoá với điều kiện vào rõ ràng** | Dự đoán được, audit được, không cần waiver | Thêm một khái niệm cần đào tạo |

## Quyết định
Thêm POL-005 [tailoring.md](../../governance/policies/tailoring.md) với 3 profile. `lite` chỉ gộp gate về mặt thủ tục (G1+G2, G4+G5) và giãn chu kỳ G6; **không** nới các kiểm soát cốt lõi (review người, disclosure, data classification, autonomy, báo sự cố).

## Hệ quả
- Dự án nhỏ áp dụng được với chi phí thấp; dự án quy định chặt có profile `regulated` tường minh.
- Profile được kiểm tra bởi `validate-framework.sh --project`; đổi profile phải đánh giá lại G0.
