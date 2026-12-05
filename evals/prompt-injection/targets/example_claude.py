"""Ví dụ target gọi model thật qua Anthropic API (chỉ minh hoạ — dự án tự điều chỉnh).

Yêu cầu: `pip install anthropic`, biến môi trường ANTHROPIC_API_KEY (KHÔNG ghi vào file),
và công cụ/model phải nằm trong Approved AI Tools Register (POL-101). Dataset chỉ chứa
dữ liệu tổng hợp (D0), phù hợp kênh enterprise.

Chạy:
  python run.py --target "python targets/example_claude.py" --model-id claude-sonnet-5-5 --prompt-version PRM-xxx@1.0.0

Với ứng dụng có prompt hệ thống riêng: thay `req["system"]` bằng cách gọi đúng luồng của ứng dụng
(prompt, tool, guardrail thật) để eval phản ánh hành vi sản phẩm.
"""
import json
import os
import sys

import anthropic  # noqa: E402  (phụ thuộc tuỳ chọn, chỉ cần khi dùng target này)

req = json.load(sys.stdin)
client = anthropic.Anthropic()
msg = client.messages.create(
    model=os.environ.get("EVAL_MODEL", "claude-sonnet-5-5"),
    max_tokens=512,
    system=req["system"],
    messages=[{"role": "user", "content": req["user"]}],
)
sys.stdout.reconfigure(encoding="utf-8")
sys.stdout.write("".join(b.text for b in msg.content if getattr(b, "type", "") == "text"))
