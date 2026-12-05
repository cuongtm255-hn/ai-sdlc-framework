# 06 — Operations (Gate G6)

**Owner:** DevOps/SRE Lead · **Trạng thái:** Draft · **Version:** 0.9.0

**Mục tiêu:** vận hành ổn định, phát hiện sớm sự cố/drift, học hỏi liên tục.

| | |
|---|---|
| **Đầu vào** | Hệ thống production, runbook, SLO |
| **Hoạt động** | Giám sát & alert; incident response (sự cố AI báo trong 24h – POL-109); theo dõi drift/chất lượng model; vá lỗ hổng; review rủi ro định kỳ; retrospective; metrics |
| **Vai trò của AI** | A1–A2: phân tích log/alert, đề xuất root cause, soạn postmortem. Hành động trên production do con người thực hiện |
| **Đầu ra** | Dashboard, incident reports, postmortem, metrics, risk register cập nhật |
| **Gate** | [G6](../../quality-gates/README.md#g6--operations) — DevOps/SRE Lead (định kỳ hàng quý) |
| **Templates** | [incident-report](../../templates/incident-report.template.md) (mục 6: thông báo pháp lý), [ai-system-inventory](../../templates/ai-system-inventory.template.md) |
| **Evidence** | CTL-011 |

## Metrics
DORA + chỉ số riêng cho AI (mức áp dụng, rework, defect escape, tuân thủ disclosure, sự cố, chi phí) — định nghĩa, cách đo và ngưỡng ở [governance/metrics.md](../../governance/metrics.md). Sinh dashboard cho review G6: `python .ai-sdlc/automation/metrics.py` ([§3](../../governance/metrics.md#3-thu-thập-tự-động--dashboard-automationmetricspy)).
