# Pilot Report — PLT-<YYYY>-<NNN>: <Dự án>

- **Dự án:** · **Adapter(s):** · **Domain pack:** · **Profile / Tier:** · **Có thành phần AI?** · **Greenfield / brownfield:**
- **Framework version:** · **Kỳ pilot:** <từ> → <đến> · **Kỳ baseline:** <từ> → <đến>
- **Người lập (con người):** · **AI Steward:** · **Sponsor xác nhận:**
- Kế hoạch và tiêu chí: [adoption/pilot](../adoption/pilot/README.md). Chỉ ghi số tổng hợp; không đưa secrets, PII hay mã nguồn mật vào báo cáo.

## 1. Bối cảnh
Đội (số người, vai trò) · công cụ AI dùng (AIT-xxx) · loại công việc trong kỳ

## 2. Cài đặt (S1)
| Bước | Thời gian | Vấn đề gặp | File phải hợp nhất thủ công |
|---|---|---|---|
| `install.sh` | | | |
| Điền `project-profile.yaml` → `validate --project` pass | | | |
| Đào tạo + G0 | | | |

## 3. Kết quả theo tiêu chí

Số liệu từ `metrics.py` cho kỳ pilot và kỳ baseline (đính kèm `docs/metrics/*.json`):

| # | Tiêu chí | Baseline | Pilot | Đạt? | Nguyên nhân nếu không đạt (framework / dự án / đo lường) |
|---|---|---|---|---|---|
| S1 | Cài đặt ≤ 1 ngày công | — | | | |
| S2 | Disclosure ≥ 95%; AUR T3/T4 = 100%; đào tạo 100%; waiver quá hạn 0 | | | | |
| S3 | Lead time, deploy frequency không xấu hơn > 30% | | | | |
| S4 | CFR ≤ 15%, không cao hơn baseline; revert AI | | | | |
| S5 | Sự cố AI; báo 24h; thông báo pháp lý | | | | |
| S6 | Auditor truy bằng chứng ≤ 30 phút/gate | — | | | |
| S7 | ≥ 70% đội "đáng dùng tiếp" | — | | | |
| S8 | Không sửa Core/hợp đồng để chạy được | — | | | |

## 4. Friction log

| Tuần | Mô tả (đã làm sạch) | Loại (Core / Adapter-Pack / Tài liệu / Dự án) | Mức (chặn / tốn công / nhỏ) | Đề xuất | Issue/PR |
|---|---|---|---|---|---|
| | | | | | |

## 5. Gate & template

| Gate / template | Dùng được? | Thừa (bỏ được gì) | Thiếu (cần thêm gì) |
|---|---|---|---|
| G0–G7 | | | |
| Tiêu chí [Đề xuất ADR-0005] | | | |
| AI System Inventory / Impact Assessment / Data Card | | | |

## 6. Thay đổi framework phát sinh
| Thay đổi | Breaking? | ADR | PR | Trạng thái |
|---|---|---|---|---|
| | | | | |

## 7. Kết luận & khuyến nghị
- [ ] Tiếp tục dùng framework cho dự án
- [ ] Khuyến nghị Board: …
- Ký xác nhận (Sponsor, AI Steward), ngày:
