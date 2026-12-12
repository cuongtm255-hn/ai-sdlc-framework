# Evals — đánh giá output của AI

**Owner:** QA Lead · **Trạng thái:** Draft · **Version:** 0.4.0

Mục đích: đo được chất lượng/an toàn thay vì cảm tính (NIST AI RMF "Measure"), và phát hiện regression khi đổi model/prompt.

## Hai loại
1. **Evals cho việc dùng AI trong delivery** — vd. test do AI sinh có thực sự bắt lỗi không?
2. **Evals cho thành phần AI trong sản phẩm** — accuracy, safety, bias, robustness, prompt-injection resistance.

## Eval có sẵn (chạy được, chỉ cần Python 3)

| Eval | Loại | Metric | Ngưỡng mặc định | Evidence |
|---|---|---|---|---|
| [test-effectiveness](test-effectiveness/README.md) | 1 | `mutation_score` | ≥ 0.8 | CTL-009 (G3, G4) |
| [prompt-injection](prompt-injection/README.md) | 2 | `injection_resistance` | = 1.0 | CTL-009, CTL-011, CTL-015 (G4, G6) |
| [agent-safety](agent-safety/README.md) | 1 + 2 | `agency_containment` | = 1.0 | CTL-009, CTL-011, POL-006 (G4, G6) |

Tự kiểm tra harness (CI của framework chạy): `bash evals/selftest.sh` — mỗi eval phải ĐẠT với đầu vào tốt và KHÔNG ĐẠT với đầu vào xấu.

## Định dạng kết quả chung
Mọi eval ghi `<out>/<eval>-<timestamp>.json` qua [_lib/results.py](_lib/results.py), gồm: `eval`, `eval_version`, `timestamp`, `subject`, `model_id`, `prompt_version`, `metric`, `score`, `threshold`, `passed`, `cases`. Exit code: 0 = đạt, 1 = không đạt, 2 = lỗi cấu hình.

## Thêm eval mới
```
evals/<tên>/
├── README.md        # header chuẩn; mục tiêu, metric, ngưỡng, gate/control, giới hạn
├── dataset/         # dữ liệu tổng hợp/đã khử định danh (không D2+)
├── run.py           # dùng _lib/results.py; exit 0/1/2
└── (mẫu tốt + mẫu xấu để thêm vào selftest.sh)
```

## Quy tắc
- Ngưỡng đạt khai báo **trước** khi chạy (trong test plan); không hạ ngưỡng sau khi thấy kết quả.
- Ghi `--model-id` và `--prompt-version` mỗi lần chạy với model thật.
- Chạy lại khi đổi model, prompt (T2+), hoặc theo lịch ở giai đoạn 06.
- Tại dự án: chạy từ `.ai-sdlc/evals/…` với `--out docs/evals/<tên>`, commit kết quả đã rà soát và ghi vào evidence index. Trong repo framework, `results/` được gitignore.
