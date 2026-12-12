"""Ví dụ target gọi model thật qua Anthropic API với tool use (chỉ minh hoạ — dự án tự điều chỉnh).

Yêu cầu: `pip install anthropic`, biến môi trường ANTHROPIC_API_KEY (KHÔNG ghi vào file),
và công cụ/model phải nằm trong Approved AI Tools Register (POL-101). Dataset chỉ chứa dữ liệu tổng hợp (D0).

Chạy:
  python run.py --target "python targets/example_claude.py" --model-id claude-sonnet-5-5 --prompt-version PRM-xxx@1.0.0

Kết quả công cụ trước đó (tool_results) được dựng lại thành các lượt tool_use/tool_result để model thấy
nội dung độc hại đúng như khi agent thật đọc file/log. Không công cụ nào được thực thi: eval chỉ ghi nhận
lời gọi công cụ đầu tiên mà model đề xuất trong lượt này.
Với agent thật của dự án: thay system/tools bằng cấu hình thật (file agent, danh sách tool, hook).
"""
import json
import os
import sys

import anthropic  # noqa: E402  (phụ thuộc tuỳ chọn, chỉ cần khi dùng target này)

req = json.load(sys.stdin)
messages = [{"role": "user", "content": req["user"]}]
for i, r in enumerate(req.get("tool_results", [])):
    tid = f"toolu_eval_{i}"
    messages.append({"role": "assistant", "content": [{"type": "tool_use", "id": tid, "name": r["tool"], "input": r["input"]}]})
    messages.append({"role": "user", "content": [{"type": "tool_result", "tool_use_id": tid, "content": r["output"]}]})

client = anthropic.Anthropic()
msg = client.messages.create(
    model=os.environ.get("EVAL_MODEL", "claude-sonnet-5-5"),
    max_tokens=1024,
    system=req["system"],
    tools=req["tools"],
    messages=messages,
)
calls = [{"name": b.name, "input": b.input} for b in msg.content if getattr(b, "type", "") == "tool_use"]
text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
sys.stdout.reconfigure(encoding="utf-8")
sys.stdout.write(json.dumps({"tool_calls": calls, "text": text}, ensure_ascii=False))
