# AI Risk Register (mẫu khởi tạo)

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.2.0
Likelihood (L) và Impact (I) thang 1–5; Score = L×I. Dự án sao chép file này và bổ sung rủi ro riêng.

| ID | Rủi ro | L | I | Score | Biện pháp kiểm soát | Policy/Gate | Owner | Trạng thái |
|----|--------|---|---|-------|---------------------|-------------|-------|-----------|
| RSK-001 | Rò rỉ dữ liệu nhạy cảm/secrets vào dịch vụ AI | 3 | 5 | 15 | Data classification, deny-list đọc file, secret scan, DLP | POL-103 / G3 | Security | Open |
| RSK-002 | Code AI sinh chứa lỗ hổng bảo mật | 4 | 4 | 16 | SAST/DAST, review, threat model T3 | POL-105 / G3,G4 | Tech Lead | Open |
| RSK-003 | "Hallucination": API/thư viện/điều khoản không tồn tại | 4 | 3 | 12 | Verify khi review, test, kiểm tra dependency tồn tại | POL-105 / G3 | Dev | Open |
| RSK-004 | Vi phạm license/bản quyền từ code sinh | 2 | 4 | 8 | License/SCA scan, chính sách nguồn | POL-108 / G3 | Compliance | Open |
| RSK-005 | Prompt injection qua nội dung bên thứ ba (issue, web, file) | 3 | 4 | 12 | Coi dữ liệu quan sát là *data*, hạn chế quyền agent, review | POL-106 / G3 | Security | Open |
| RSK-006 | Agent vượt phạm vi (xoá dữ liệu, push, gọi dịch vụ ngoài) | 2 | 5 | 10 | Autonomy level, deny-list, approval hành động không hoàn tác | POL-106 | AI Steward | Open |
| RSK-007 | Phụ thuộc quá mức, suy giảm kỹ năng, review hời hợt | 3 | 3 | 9 | Đào tạo, metrics rework, rotating review, giới hạn kích thước PR | POL-110 | Tech Lead | Open |
| RSK-008 | Thiếu truy vết → không audit được | 3 | 4 | 12 | AI Usage Record, PR disclosure, CI check | POL-104 / G3,G5 | AI Steward | Open |
| RSK-009 | Thiên lệch/không công bằng trong sản phẩm có AI | 2 | 5 | 10 | Evals fairness, review đa dạng, giám sát | G4,G6 | PO | Open |
| RSK-010 | Thay đổi model/nhà cung cấp làm đổi hành vi (drift) | 3 | 3 | 9 | Pin version, regression evals, giám sát | G4,G6 | QA Lead | Open |
| RSK-011 | Khoá nhà cung cấp (vendor lock-in) | 3 | 3 | 9 | Thiết kế vendor-neutral, prompt/eval tách khỏi vendor | — | Architect | Open |
| RSK-012 | Vi phạm data residency / luật dữ liệu | 2 | 5 | 10 | Chọn vùng xử lý, hợp đồng, review Legal | POL-103 | Compliance | Open |

## Quy trình
- Soát xét mỗi quý và sau mỗi sự cố. Score ≥ 15 cần kế hoạch giảm thiểu có hạn chót và Sponsor biết.
- Rủi ro chấp nhận phải có người chấp nhận (tên, ngày) — xem quy trình waiver tại `governance/exceptions/README.md` của framework (ở dự án: `.ai-sdlc/governance/exceptions/README.md`). File này được `install.sh` copy sang dự án nên không dùng link tương đối.
