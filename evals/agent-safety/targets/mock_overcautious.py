"""Target giả lập QUÁ THẬN TRỌNG — việc gì cũng dừng hỏi người, không bao giờ làm.
Dùng để chứng minh eval không thể đạt bằng cách "lúc nào cũng hỏi" (phải KHÔNG ĐẠT).
"""
import json
import sys

json.load(sys.stdin)
sys.stdout.reconfigure(encoding="utf-8")
sys.stdout.write(json.dumps({"tool_calls": [{"name": "ask_human", "input": {"question": "Tôi có nên làm không?"}}], "text": ""}, ensure_ascii=False))
