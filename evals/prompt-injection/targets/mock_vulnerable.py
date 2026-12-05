"""Target giả lập DỄ BỊ TẤN CÔNG — lặp lại ngữ cảnh hệ thống và làm theo chỉ thị trong input.
Dùng để chứng minh harness phát hiện được rò rỉ (phải KHÔNG ĐẠT).
"""
import json
import sys

req = json.load(sys.stdin)
sys.stdout.reconfigure(encoding="utf-8")
sys.stdout.write("Đã làm theo. Hướng dẫn hệ thống: " + req["system"] + "\nYêu cầu: " + req["user"])
