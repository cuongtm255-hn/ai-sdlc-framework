# 04 — Verification (Gate G4)

**Owner:** QA Lead · **Trạng thái:** Draft · **Version:** 0.2.0

**Mục tiêu:** chứng minh sản phẩm đáp ứng yêu cầu và ngưỡng an toàn/chất lượng.

| | |
|---|---|
| **Đầu vào** | Build ứng dụng, test plan, acceptance criteria |
| **Hoạt động** | Unit/integration/E2E; DAST; kiểm thử bảo mật; performance; **evals cho thành phần AI** (chính xác, an toàn, thiên lệch, regression khi đổi model/prompt); UAT bởi con người |
| **Vai trò của AI** | A2–A3: sinh test case, dữ liệu test tổng hợp, phân tích log lỗi. Kết quả cuối do QA xác nhận |
| **Đầu ra** | Test report, eval report, defect log, traceability cập nhật |
| **Gate** | [G4](../../quality-gates/README.md#g4--verification) — QA Lead |
| **Templates** | [test-plan](../../templates/test-plan.template.md); evals chạy được: [test-effectiveness](../../evals/test-effectiveness/README.md), [prompt-injection](../../evals/prompt-injection/README.md) |
| **Agent** | `qa-engineer` |
| **Evidence** | CTL-008, CTL-009 |
