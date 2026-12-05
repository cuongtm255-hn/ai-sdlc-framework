# Eval: Test Effectiveness (mutation score)

**Owner:** QA Lead · **Trạng thái:** Draft · **Version:** 0.3.0

| | |
|---|---|
| **Mục tiêu** | Chứng minh bộ test (đặc biệt test do AI sinh) **thực sự bắt lỗi**, không chỉ pass |
| **Giai đoạn / Gate** | 03 Implementation, 04 Verification · G3, G4 · CTL-009 |
| **Metric** | `mutation_score` = số lỗi cài vào bị test bắt / tổng số lỗi cài vào |
| **Ngưỡng mặc định** | ≥ 0.8 (T3+: khuyến nghị 0.9) — khai báo trong test plan trước khi chạy |
| **Phụ thuộc** | Python 3 thư viện chuẩn (`unittest`) |

## Chạy
```bash
python run.py --suite suites/test_strong.py        # mẫu: 100% → ĐẠT
python run.py --suite suites/test_weak.py          # mẫu: 0% → KHÔNG ĐẠT (test "cho qua")
```
Tuỳ chọn: `--mutations <file>`, `--threshold`, `--out <thư mục kết quả>`, `--model-id`, `--prompt-version` (ghi model/prompt đã sinh bộ test).

## Áp dụng cho dự án
1. Viết `mutations.json` cho module quan trọng: mỗi mutation là một lỗi thực tế (sai biên, sai hằng số, bỏ kiểm tra) với `find` xuất hiện **đúng một lần**.
2. Chạy với bộ test do AI sinh; lưu kết quả vào `docs/evals/` và ghi vào evidence index.
3. Với stack không phải Python: dùng công cụ mutation testing của stack, cùng metric và ngưỡng — vd. PIT (Java), Stryker (JS/TS, .NET). Kết quả vẫn ghi theo định dạng chung ([_lib/results.py](../_lib/results.py)).

## Giới hạn
Mutation thủ công chỉ đo các lỗi được liệt kê; mutation score cao không có nghĩa là không còn lỗi. Đây là bằng chứng bổ sung, không thay thế review của con người.
