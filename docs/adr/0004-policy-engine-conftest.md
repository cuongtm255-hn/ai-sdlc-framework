# ADR-0004: Policy engine chuyên dụng (OPA/Conftest) cho Policy Rules

- **Trạng thái:** Proposed
- **Ngày:** 2026-12-05
- **Người quyết định:** Chủ sở hữu framework (chờ AI Governance Board xác nhận)
- **AI có tham gia soạn?** Có (Claude Code soạn nháp và hiện thực; con người review trước khi chấp nhận)

## Bối cảnh
Từ v0.2, POL-007 (RULE-001..012) được thi hành bằng bash trong `automation/validate-framework.sh --project`. Cách này chạy ở mọi CI mà không phụ thuộc gì thêm, nhưng:
- Đọc YAML bằng `grep`/`sed` nên chỉ hiểu định dạng hạn chế (một dòng, danh sách inline); YAML hợp lệ nhưng viết khác có thể bị đọc sai.
- Luật khó đọc, khó viết unit test riêng, khó để dự án thêm luật của mình.
- ADR-0003 đã ghi hướng chuyển sang OPA/Conftest khi luật nhiều lên, giữ nguyên ID luật.

## Phương án
| Phương án | Ưu | Nhược |
|---|---|---|
| A. Giữ bash | Không phụ thuộc | Các hạn chế trên còn nguyên |
| B. Chỉ dùng Conftest, bỏ bash | Một nguồn luật duy nhất | Dự án/CI không có Conftest thì không kiểm tra được gì |
| **C. Conftest là engine chính, bash là fallback** | Parser YAML thật, luật có unit test; vẫn chạy được khi thiếu Conftest | Hai bản luật phải giữ đồng bộ |

## Quyết định
Chọn **C**:
1. RULE-002..010 (luật trên **nội dung** `project-profile.yaml`) viết bằng Rego tại `governance/policies/rego/ai_sdlc.rego`, package `ai_sdlc.rules`, thông điệp lỗi bắt đầu bằng đúng ID RULE-xxx và giống hệt bản bash.
2. RULE-001, 011, 012 (kiểm tra **file** trong dự án) vẫn ở bash — không phải luật trên dữ liệu khai báo.
3. `validate-framework.sh --project` chọn engine theo `AI_SDLC_POLICY_ENGINE` = `auto` (mặc định: dùng Conftest nếu có, không thì bash) | `conftest` (bắt buộc Conftest, thiếu là lỗi) | `bash`.
4. **Chống lệch hai bản:** CI của repo framework cài Conftest (phiên bản ghim + kiểm tra SHA-256), chạy `conftest verify` cho unit test Rego, và chạy cùng bộ ca kiểm tra policy rules ở **cả hai** engine. Ca nào cho kết quả khác nhau → CI fail.
5. Workflow mẫu cho dự án (`adoption/project-kit/workflows/ai-sdlc.yml`) cài Conftest ghim phiên bản và chạy với `AI_SDLC_POLICY_ENGINE=conftest`.
6. Luật riêng của dự án (nếu có) đặt trong thư mục của dự án và chạy thành bước CI riêng; chỉ được **thêm** điều kiện từ chối (P10), không sửa file Rego của Core.

## Hệ quả
- Không breaking với dự án đang dùng: thiếu Conftest thì vẫn chạy bash như trước. Dự án cài mới nhận workflow có Conftest.
- Với Conftest, YAML được đọc bằng parser thật nên định dạng nhiều dòng hợp lệ cũng được chấp nhận; fallback bash vẫn yêu cầu định dạng ở POL-007 §3. File YAML sai cú pháp sẽ làm Conftest báo lỗi (chặt hơn bash).
- Thêm phụ thuộc vận hành trong CI: tải binary Conftest từ GitHub Releases của dự án open-policy-agent/conftest, ghim phiên bản và kiểm tra checksum (`automation/install-conftest.sh`).
- Không hạ thấp kiểm soát nào; không cần waiver.
