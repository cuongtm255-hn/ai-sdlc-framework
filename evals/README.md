# Evals — đánh giá output của AI

**Owner:** QA Lead · **Trạng thái:** Draft · **Version:** 0.2.0

Mục đích: đo được chất lượng/an toàn thay vì cảm tính (NIST AI RMF "Measure"), và phát hiện regression khi đổi model/prompt.

## Hai loại
1. **Evals cho việc dùng AI trong delivery** (ví dụ: prompt sinh test có bắt lỗi không?).
2. **Evals cho thành phần AI trong sản phẩm** (accuracy, safety, bias, robustness, prompt-injection resistance).

## Cấu trúc đề xuất cho mỗi eval
```
evals/<tên>/
├── README.md        # mục tiêu, metric, ngưỡng đạt, Risk Tier
├── dataset/         # dữ liệu tổng hợp/đã khử định danh (không D2+)
├── run.*            # script chạy
└── results/         # kết quả có timestamp, model version, prompt version
```

## Quy tắc
- Pin version model/prompt trong kết quả. Ngưỡng đạt khai báo trước khi chạy.
- Chạy lại khi đổi model, prompt (T2+), hoặc theo lịch ở giai đoạn 06.
- Kết quả là evidence cho CTL-009 (G4) và CTL-011 (G6).
