# Ngoại lệ (Waiver)

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0

Khi không thể tuân thủ một policy/gate, phải có **waiver**: có thời hạn, có người chịu trách nhiệm, có biện pháp bù trừ.

## Quy trình
1. Người đề xuất điền [templates/waiver.template.md](../../templates/waiver.template.md).
2. Security + Compliance đánh giá tác động; AI Governance Board duyệt (Sponsor đồng ý nếu Tier ≥ T3).
3. Lưu hồ sơ: waiver cấp dự án tại `docs/waivers/WVR-YYYY-NNN-<slug>.md` của dự án; waiver cấp tổ chức tại kho của AI Governance Board.
4. Hết hạn → tự động mất hiệu lực; muốn gia hạn phải đánh giá lại.

## Không thể waive
- Đưa secrets (D4) vào AI.
- Agent A4 trên production mà không có kill-switch & audit liên tục.
- Bỏ review của con người cho thay đổi T3/T4.
- Ghi AI là approver/owner.
