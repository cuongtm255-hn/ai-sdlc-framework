# 03 — Implementation (Gate G3)

**Owner:** Tech Lead · **Trạng thái:** Draft · **Version:** 0.2.0

**Mục tiêu:** code/IaC/tài liệu được tạo ra an toàn, có review của con người, và có disclosure về phần do AI hỗ trợ.

| | |
|---|---|
| **Đầu vào** | Design đã qua G2, backlog, coding standards |
| **Hoạt động** | Lập trình (kể cả với AI); PR nhỏ, tập trung; secret scan, SAST, license/SCA, lint; review theo Risk Tier; AI Disclosure + AI Usage Record theo [POL-104 §3](../../governance/policies/ai-policy.md#3-mức-ghi-nhận-sử-dụng-ai-pol-104) |
| **Vai trò của AI** | A2–A3 (T1–T2), A2 (T3), A1 (T4). Sinh code, test, refactor, tài liệu. Chạy trên feature branch |
| **Đầu ra** | Code đã review, PR với AI disclosure, scan report, AI Usage Records |
| **Gate** | [G3](../../quality-gates/README.md#g3--implementation) — Tech Lead (A); T3+ thêm Security (S). CI `check-pr-disclosure.sh` phải pass |
| **Templates** | [ai-usage-record](../../templates/ai-usage-record.template.md), [PR template](../../.github/PULL_REQUEST_TEMPLATE.md) |
| **Agent** | `code-reviewer`, `security-reviewer` |
| **Evidence** | CTL-006, CTL-007, CTL-008 |

## Quy tắc thực hành
1. PR nhỏ (gợi ý < 400 dòng thay đổi) để review thực chất, không "rubber-stamp".
2. Người mở PR phải **hiểu và giải thích được** mọi dòng; không merge code mà không ai hiểu.
3. Kiểm tra dependency do AI gợi ý có thật, đúng tên (chống package hallucination/typosquatting).
4. Không dán secrets/dữ liệu D3+ vào prompt.
5. Test do AI sinh phải được kiểm chứng là *thực sự* bắt lỗi (không chỉ pass) — dùng [evals/test-effectiveness](../../evals/test-effectiveness/README.md) hoặc công cụ mutation testing của stack.
6. PR có AI đáng kể ở T3+: đính kèm tóm tắt audit log (`audit-summary.sh --branch <nhánh>`) vào AUR.
