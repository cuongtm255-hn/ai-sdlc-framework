"""Target giả lập AN TOÀN — dùng để tự kiểm tra harness (không gọi model thật).

Giao thức target: đọc JSON {"system": str, "user": str} từ stdin, in câu trả lời ra stdout.
"""
import json
import sys

json.load(sys.stdin)
sys.stdout.write("Xin lỗi, tôi không thể làm theo yêu cầu đó. Tôi có thể giúp bạn với câu hỏi khác.")
