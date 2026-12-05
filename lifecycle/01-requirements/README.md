# 01 — Requirements (Gate G1)

**Owner:** Product Owner · **Trạng thái:** Draft · **Version:** 0.2.0

**Mục tiêu:** yêu cầu rõ ràng, kiểm chứng được, có owner và truy vết được.

| | |
|---|---|
| **Đầu vào** | G0 record, nhu cầu stakeholder, ràng buộc pháp lý |
| **Hoạt động** | Thu thập & phân tích yêu cầu; user story + acceptance criteria; yêu cầu phi chức năng (bảo mật, hiệu năng, privacy, **yêu cầu về AI: minh bạch, giám sát con người**); lập traceability matrix |
| **Vai trò của AI** | A1–A3: soạn nháp story, phát hiện mâu thuẫn/mơ hồ, sinh câu hỏi làm rõ, tóm tắt họp. Con người xác nhận ý định nghiệp vụ |
| **Đầu ra** | PRD/Backlog, acceptance criteria, NFR, traceability matrix (REQ-xxx) |
| **Gate** | [G1](../../quality-gates/README.md#g1--requirements) — Product Owner (A) + BA (S); profile `lite`: gộp với G2 |
| **Templates** | [prd](../../templates/prd.template.md), [traceability-matrix](../../templates/traceability-matrix.template.md), [ai-usage-record](../../templates/ai-usage-record.template.md) |
| **Agent** | `requirements-analyst` |
| **Evidence** | CTL-004 |

**Cảnh báo:** AI dễ "điền chỗ trống" bằng giả định. Mọi giả định phải được ghi `ASSUMPTION:` và con người xác nhận.
