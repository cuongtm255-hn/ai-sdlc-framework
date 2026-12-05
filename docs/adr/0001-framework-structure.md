# ADR-0001: Cấu trúc framework 4 tầng và nguyên tắc con người chịu trách nhiệm

- **Trạng thái:** Accepted
- **Ngày:** 2026-12-05
- **Người quyết định:** Chủ sở hữu framework

## Bối cảnh
Cần framework tái sử dụng cho nhiều dự án, đáp ứng yêu cầu tuân thủ mức tổ chức/chính phủ và áp dụng tới hoạt động delivery hằng ngày.

## Quyết định
1. Chia 4 tầng: Governance → Process → Practice → Enforcement; bằng chứng xuyên suốt.
2. Vòng đời 8 giai đoạn (00–07) với 8 Quality Gates (G0–G7), người duyệt luôn là con người.
3. Phân loại theo **Risk Tier (T1–T4)** và **Autonomy Level (A0–A4)**; A4 cấm mặc định.
4. Vendor-neutral; cấu hình Claude Code là một hiện thực hoá ở `.claude/`.
5. Dự án đích chỉ được siết chặt thêm; nới lỏng cần waiver.

## Hệ quả
- Dễ tái sử dụng và nâng cấp bằng version; chi phí ban đầu cao hơn cho dự án nhỏ (giảm bằng Tier T1/T2).
- Ánh xạ tuân thủ cần Legal xác nhận trước khi dùng cho audit chính thức.
