# Ma trận OWASP Top 10 cho LLM & Agentic ↔ AI-SDLC Framework

**Owner:** Security Champion / Compliance · **Trạng thái:** Draft — *chưa được Legal/Security xác nhận* · **Version:** 0.8.0

<!-- completeness: owasp-llm-2025 -->
<!-- completeness: owasp-agentic-2026 -->

- **Văn bản:**
  - *OWASP Top 10 for LLM Applications 2025* (công bố 17/11/2024): LLM01–LLM10.
  - *OWASP Top 10 for Agentic Applications 2026*: ASI01–ASI10.
  - Cả hai thuộc OWASP GenAI Security Project, giấy phép CC BY-SA 4.0 theo chân trang của site.
- **Nguồn đã đối chiếu (2026-12-05):** chỉ **danh mục mã và tên mục**, lấy từ trang chính thức:
  - https://genai.owasp.org/llm-top-10/
  - https://genai.owasp.org/top-10-for-agentic-applications-2026/
  - Cột "Yêu cầu" do người soạn tóm tắt theo hiểu biết về từng mục. Chưa đối chiếu với nội dung chi tiết của từng mục → `TODO(verify)`.
- **Bản 2026 của LLM Top 10:** trang https://genai.owasp.org/top-10-for-llm-applications-2026/ đã có danh mục mới nhưng nút tải vẫn trỏ về bản 2025. Vì vậy ma trận vẫn dùng **bản 2025**; bảng đối chiếu sang mã 2026 ở §3.
- **Hai đối tượng áp dụng:**
  - (S) Sản phẩm có thành phần LLM/agent (`contains_ai_component: true`).
  - (Q) Agent lập trình dùng trong SDLC (Claude Code, sub-agent, hook) — ASI áp dụng chủ yếu ở đây.
- OWASP Top 10 là **tài liệu nhận thức tự nguyện**, không phải nghĩa vụ pháp lý. Định dạng và quy trình xác nhận: [README](README.md).

## 1. OWASP Top 10 for LLM Applications 2025

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| LLM01 | Prompt injection trực tiếp/gián tiếp làm model bỏ qua chỉ dẫn, lộ dữ liệu hoặc gọi công cụ ngoài ý muốn → tách dữ liệu khỏi chỉ thị, tối thiểu quyền, kiểm thử đối kháng | Q+S | RSK-005, AC-5, CTL-005, CTL-009, POL-006 | Threat model TM-001; `evals/prompt-injection` (G4: 100%); agent contract AC-5 | Đủ | Draft |
| LLM02 | Lộ thông tin nhạy cảm (DLCN, bí mật, secrets) qua prompt, output, log hoặc dữ liệu huấn luyện | Q+S | POL-002, POL-103, CTL-003, CTL-008, RSK-001 | Data classification; guard hook chặn đọc secrets; secret scan; TM-002 | Đủ | Draft |
| LLM03 | Chuỗi cung ứng: model, dataset, thư viện, plugin bên thứ ba bị giả mạo hoặc có lỗ hổng/giấy phép không phù hợp | Q+S | CTL-001, CTL-008, POL-108, RSK-004, G5 | Approved AI Tools Register; SCA/license scan; SBOM (G5); TM-005 — chưa yêu cầu nguồn gốc model/dataset | Một phần | Draft |
| LLM04 | Đầu độc dữ liệu/model (huấn luyện, tinh chỉnh, embedding) tạo backdoor hoặc thiên lệch | S | RSK-009, RSK-010, CTL-009, GAP-018 | Regression eval khi đổi model; chưa quản trị dữ liệu huấn luyện | Một phần | Draft |
| LLM05 | Output của LLM được dùng/thực thi/render mà không kiểm tra (XSS, SQLi, RCE…) | S | CTL-005, CTL-008, CTL-009, RSK-002 | TM-004; SAST/DAST (G3/G4); `security-reviewer` | Đủ | Draft |
| LLM06 | Agency quá mức: chức năng, quyền hoặc tự chủ vượt nhu cầu | Q+S | POL-004, POL-006, RULE-007, RULE-011, RSK-006, AC-3 | Autonomy level ≤ A3 (CI RULE-007); guard hook; TM-003 | Đủ | Draft |
| LLM07 | Lộ system prompt — và hậu quả khi system prompt chứa bí mật hoặc logic kiểm soát quyền | S | POL-103, CTL-005, CTL-009 | Secrets không bao giờ vào prompt (POL-103); eval prompt-injection — chưa có kiểm tra riêng "không đặt kiểm soát quyền trong prompt" | Một phần | Draft |
| LLM08 | Điểm yếu vector/embedding (RAG): truy xuất trái quyền, rò rỉ giữa tenant, đầu độc kho vector | S | GAP-014 | — | Khoảng trống | Draft |
| LLM09 | Thông tin sai/ảo giác được người dùng tin cậy quá mức | Q+S | RSK-003, POL-105, POL-107, CTL-009, CTL-015 | Review của con người; eval accuracy (G4); minh bạch với người dùng — chưa có eval ảo giác bắt buộc | Một phần | Draft |
| LLM10 | Tiêu thụ không giới hạn (DoS, cạn chi phí, trích xuất model) | Q+S | GAP-013 | — | Khoảng trống | Draft |

## 2. OWASP Top 10 for Agentic Applications 2026

| Mã | Yêu cầu (tóm tắt) | Q/S | Control | Bằng chứng | Mức | Xác nhận |
|---|---|---|---|---|---|---|
| ASI01 | Chiếm mục tiêu agent qua nội dung độc hại (prompt injection nhiều bước, tài liệu, tool output) | Q+S | RSK-005, AC-5, AC-7, CTL-009 | Agent contract (dữ liệu quan sát không phải chỉ thị; điều kiện dừng); eval prompt-injection cho sản phẩm — agent lập trình chỉ dựa vào hook và review | Một phần | Draft |
| ASI02 | Lạm dụng công cụ hợp lệ của agent (gọi sai, chuỗi lệnh nguy hiểm) | Q+S | AC-2, POL-004, RULE-011, RSK-006 | Danh sách tool theo agent (`.claude/agents/`); guard hook chặn lệnh phá huỷ; CI RULE-011 | Đủ | Draft |
| ASI03 | Lạm dụng danh tính/quyền: agent kế thừa credential rộng, leo quyền | Q+S | AC-3, AC-4, AC-9, RULE-007, GAP-019 | Autonomy level, giới hạn dữ liệu — agent vẫn dùng credential của người dùng | Một phần | Draft |
| ASI04 | Chuỗi cung ứng agentic: tool, MCP server, plugin, prompt/agent template bên thứ ba bị giả mạo | Q | CTL-001, CTL-008, AC-2 | Approved AI Tools Register (chưa có mục riêng cho MCP server/plugin); SCA | Một phần | Draft |
| ASI05 | Thực thi mã ngoài ý muốn do agent sinh/chạy | Q+S | RULE-011, AC-7, POL-004, CTL-005 | Guard hook; hành động không hoàn tác phải hỏi — chưa bắt buộc sandbox | Một phần | Draft |
| ASI06 | Đầu độc bộ nhớ/ngữ cảnh lâu dài của agent | Q+S | AC-5, RSK-005, GAP-018 | Nội dung bên thứ ba = dữ liệu — chưa có kiểm soát cho bộ nhớ lâu dài | Một phần | Draft |
| ASI07 | Giao tiếp giữa các agent không an toàn (giả mạo, không xác thực, không toàn vẹn) | Q | AC-1, AC-6, GAP-019 | Output sub-agent là đề xuất cho người review (AC-6) — chưa có xác thực giữa agent | Một phần | Draft |
| ASI08 | Lỗi dây chuyền: sai sót của một bước/agent lan qua cả chuỗi tự động | Q+S | POL-105, AC-7, CTL-010 | Con người review trước baseline; điều kiện dừng; rollback (G5) | Một phần | Draft |
| ASI09 | Khai thác lòng tin của người dùng vào agent (thuyết phục duyệt hành động có hại) | Q+S | POL-105, CTL-007, RSK-007, AC-6, POL-110 | Review theo Tier; "người merge giải thích được code" (G3); agent phải nêu phần chưa kiểm chứng; đào tạo | Đủ | Draft |
| ASI10 | Agent "nổi loạn": hành động ngoài phạm vi được giao, khó phát hiện | Q | AC-9, RULE-012, CTL-011, POL-109 | Kill-switch; audit log (`.ai-audit/`, `audit-summary.sh`); báo sự cố 24h | Đủ | Draft |

## 3. Đối chiếu mã LLM Top 10: 2025 → 2026

Danh mục 2026 lấy từ trang OWASP (chưa có tài liệu đầy đủ → `TODO(verify)`). Khi OWASP phát hành chính thức bản 2026, chuyển ma trận §1 sang mã mới theo bảng này và review lại các dòng có nội dung thay đổi.

| 2025 | 2026 |
|---|---|
| LLM01 Prompt Injection | LLM01 Prompt Injection |
| LLM02 Sensitive Information Disclosure | LLM02 Sensitive Information Disclosure |
| LLM06 Excessive Agency | LLM03 Excessive Agency |
| LLM03 Supply Chain | LLM04 Supply Chain |
| LLM04 Data and Model Poisoning | LLM05 Data and Model Poisoning |
| LLM10 Unbounded Consumption | LLM06 Unbounded Consumption |
| LLM09 Misinformation | LLM07 Misinformation |
| LLM07 System Prompt Leakage | LLM08 Hidden Context Exposure (phạm vi có thể rộng hơn — `TODO(verify)`) |
| LLM08 Vector and Embedding Weaknesses | LLM09 Vector and Embedding Weaknesses |
| LLM05 Improper Output Handling | LLM10 Improper Output Handling |
