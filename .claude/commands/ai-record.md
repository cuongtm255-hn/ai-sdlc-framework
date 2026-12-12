---
description: Tạo AI Usage Record cho công việc vừa thực hiện
argument-hint: [mô tả ngắn công việc]
---

Tạo AI Usage Record cho công việc: $ARGUMENTS

0. Framework root: `.ai-sdlc/` nếu tồn tại, ngược lại là thư mục gốc repo.
1. Xác định Risk Tier của thay đổi và đóng góp của AI có **đáng kể** không. Tiêu chí dưới đây chép từ POL-104 (`<root>/governance/policies/ai-policy.md` §3 là nguồn chuẩn; chỉ đọc file đó khi gặp tình huống ngoài các tiêu chí này). **Đáng kể** khi thoả ít nhất một:
   - nội dung AI sinh được giữ lại ≥ 30% thay đổi hoặc ≥ 50 dòng (dự án có thể siết chặt hơn);
   - agent ở mức A2 trở lên trực tiếp sửa file hoặc chạy lệnh tạo ra thay đổi;
   - output AI làm căn cứ cho quyết định về yêu cầu, thiết kế, bảo mật hoặc test;
   - AI tham gia bất kỳ mức nào vào thay đổi T3/T4.
   Không đáng kể: autocomplete từng dòng, sửa chính tả, tra cú pháp, giải thích code không dẫn tới thay đổi.
2. Chọn hình thức theo bảng POL-104:
   - T1, hoặc T2 không đáng kể → chỉ cần AI Disclosure trong PR; báo cho người dùng, không tạo file.
   - T2 đáng kể → soạn bản tóm tắt (công cụ/model, phần AI sinh, cách xác minh) để dán vào mục "AI Usage Record:" của PR.
   - T3/T4 → tạo file đầy đủ theo `<root>/templates/ai-usage-record.template.md` tại `docs/ai-usage/AUR-<năm>-<số>.md` (trong dự án đích dùng `python .ai-sdlc/automation/new-doc.py ai-usage-record <đích>` để link không gãy) (số tăng dần theo file đã có) và thêm dòng vào `docs/evidence-index.md`.
3. Điền từ những gì đã xảy ra trong phiên (artifact thay đổi, công cụ/model, autonomy level). Trường chưa biết (người chịu trách nhiệm, người review, cách xác minh) để `TODO` — không bịa.
4. Không đưa secrets hay dữ liệu nhạy cảm vào bản ghi. Nhắc người dùng review và xác nhận.
