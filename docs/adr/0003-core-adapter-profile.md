# ADR-0003: Kiến trúc Core – Adapter – Project Profile (+ Domain Pack)

- **Trạng thái:** Accepted
- **Ngày:** 2026-12-05
- **Người quyết định:** Chủ sở hữu framework
- **AI có tham gia soạn?** Có (Claude Code, đánh giá phương án do chủ sở hữu đề xuất)

## Bối cảnh
Rủi ro lớn nhất khi xây framework là bám quá sát dự án đầu tiên, khiến dự án thứ hai phải viết lại. Phương án đề xuất: **Universal Core** (Governance, Policy Engine, Workflow, Agent Contract, Quality Gate, Evaluation, Audit, Metrics) → **Adapter** theo stack (Java/Spring, React/NestJS, .NET/Legacy) → **Project Profile** (Banking: bảo mật cao; E-commerce: delivery nhanh; Enterprise: tích hợp hệ cũ).

## Đánh giá
- **Khả thi và đúng hướng.** v0.1 đã có phần lớn Core và Project Profile; thiếu Adapter, Agent Contract chuẩn và Policy Engine thi hành bằng máy.
- **Điểm cần điều chỉnh:** sơ đồ gốc ghép 1-1 stack với ngành (A→Banking, B→E-commerce, C→Enterprise). Thực tế đây là **hai trục độc lập**. Nếu gộp, mỗi tổ hợp stack × ngành sẽ cần một adapter riêng (bùng nổ tổ hợp). Vì vậy tách thành:
  - **Stack Adapter** (`adapters/`): *làm thế nào* — lệnh, công cụ, vùng nhạy cảm theo công nghệ; dự án chọn 1..n.
  - **Domain Pack** (`domain-packs/`): *chặt đến đâu* — control bổ sung, sàn profile/Tier theo ngành; dự án chọn 0..1.
  - **Project Profile** (`project-profile.yaml`): tổ hợp cụ thể của dự án.
- **Không di chuyển Core vào thư mục `core/`.** Các thư mục Core hiện có giữ nguyên vị trí để không gãy link và không buộc dự án đang dùng phải đổi đường dẫn; ranh giới Core được định nghĩa trong README §2.

## Quyết định
1. Thêm `adapters/` (java-spring, node-typescript, dotnet) với hợp đồng `adapter.yaml` + `README.md` + `claude-rules.md`.
2. Thêm `domain-packs/` (banking, ecommerce, enterprise-legacy) với `pack.yaml` (sàn) + `README.md` (control DP-xxx).
3. Thêm POL-006 Agent Contract (chuẩn agent trung lập vendor) và POL-007 Policy Rules (RULE-001..011 thi hành bằng CI).
4. Nguyên tắc P10: Adapter/Pack/Project chỉ được **thêm** kiểm soát.

## Hệ quả
- Thêm stack/ngành mới = thêm một thư mục, không sửa Core.
- Policy Engine v0.2 viết bằng bash (chạy ở mọi CI, không phụ thuộc); khi luật nhiều lên sẽ chuyển sang OPA/Conftest, giữ nguyên ID luật.
- Domain pack mới chỉ tham chiếu văn bản pháp lý ở mức `TODO(verify)` cho tới khi Legal xác nhận.
