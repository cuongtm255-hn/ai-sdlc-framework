# Approved AI Tools Register

- **Owner:** AI Governance Board · **Cập nhật lần cuối:** · **Soát xét tiếp theo:** 
- Chỉ công cụ trong danh sách này mới được dùng (POL-101, CTL-001).

| ID | Công cụ / Model (version) | Nhà cung cấp | Kênh (public / enterprise / self-hosted) | Mức dữ liệu tối đa (D0–D3) | Autonomy tối đa | Vị trí xử lý dữ liệu | Dùng dữ liệu để train? | Hợp đồng / DPA | Tier được dùng | Ngày duyệt | Người duyệt | Hết hạn duyệt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AIT-001 | | | | | | | Không | | | | | |

### Dữ liệu cá nhân, phương án thoát, chi phí (CTL-001 mở rộng — đề xuất [ADR-0005](../docs/adr/0005-close-priority-compliance-gaps.md))

| ID | Có xử lý DLCN? | Xử lý ngoài Việt Nam? → chuyển DLCN xuyên biên giới (Luật 91/2025 Đ20) | Hồ sơ ĐGTĐ chuyển xuyên biên giới: AIA-xxx · hạn gửi (60 ngày) · ngày gửi | Kế hoạch thoát: thay thế bằng gì, export dữ liệu/prompt/eval, thời gian chuyển đổi | Trần chi phí / quota / rate limit (theo tháng, theo phiên agent) | Người theo dõi chi phí |
|---|---|---|---|---|---|---|
| AIT-001 | | | | | | |

## Tiêu chí duyệt công cụ
- [ ] Điều khoản không dùng dữ liệu khách hàng để huấn luyện (hoặc có opt-out bằng hợp đồng)
- [ ] Vị trí xử lý dữ liệu phù hợp yêu cầu residency (`TODO(verify)` với Legal)
- [ ] Có kiểm soát truy cập doanh nghiệp (SSO, audit log, quản lý người dùng)
- [ ] Đánh giá bảo mật nhà cung cấp (chứng chỉ, pentest, sự cố trước đây)
- [ ] Cơ chế xoá dữ liệu khi kết thúc hợp đồng (phục vụ G7)
- [ ] Phạm vi Autonomy/Tier cho phép được ghi rõ
- [ ] Nếu công cụ có thể nhận DLCN và xử lý ngoài Việt Nam: Legal xác nhận đây là chuyển DLCN xuyên biên giới và đã lập hồ sơ ĐGTĐ (Luật 91/2025 Đ20; [ai-impact-assessment §6](ai-impact-assessment.template.md)) — hoặc cấm đưa DLCN vào công cụ (mức dữ liệu tối đa D1)
- [ ] Có kế hoạch thoát khi nhà cung cấp ngừng dịch vụ, đổi điều khoản hoặc gặp sự cố (GAP-007)
- [ ] Có trần chi phí/quota và cảnh báo vượt trần (GAP-013)
- [ ] Với MCP server/plugin/agent template bên thứ ba: nguồn, version ghim và quyền được cấp đã được review (OWASP ASI04)
