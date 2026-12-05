---
description: Hiển thị hướng dẫn giai đoạn SDLC và việc cần làm tiếp theo
argument-hint: <initiation|requirements|design|implementation|verification|release|operations|retirement>
---

Giai đoạn: **$ARGUMENTS**

0. Framework root: `.ai-sdlc/` nếu tồn tại, ngược lại là thư mục gốc repo.
1. Đọc `<root>/lifecycle/NN-<giai đoạn>/README.md` và `project-profile.yaml` (Risk Tier, profile).
2. Tóm tắt: mục tiêu, vai trò của AI và autonomy level cho phép theo Risk Tier, templates cần dùng, gate và người duyệt (lưu ý gate bị gộp nếu profile là `lite`).
3. Liệt kê việc cần làm tiếp theo và những điểm phải **dừng lại hỏi con người**.
