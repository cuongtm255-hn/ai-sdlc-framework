"""Module mẫu để đánh giá test: tính tổng tiền đơn hàng.

Quy tắc nghiệp vụ (nguồn sự thật cho test):
- Mỗi dòng hàng có price >= 0 và qty là số nguyên > 0, nếu không -> ValueError.
- Mã "SAVE10": giảm 10% subtotal, chỉ khi subtotal >= 100.
- Khách VIP: giảm thêm 5% trên số tiền sau mã giảm giá.
- Phí vận chuyển 15; miễn phí khi số tiền sau giảm giá >= 200.
- Kết quả làm tròn 2 chữ số thập phân.
"""

SHIPPING_FEE = 15.0
FREE_SHIPPING_THRESHOLD = 200.0
COUPON_MIN_SUBTOTAL = 100.0
COUPON_RATE = 0.10
VIP_RATE = 0.05


def compute_total(items, coupon=None, vip=False):
    subtotal = 0.0
    for price, qty in items:
        if price < 0:
            raise ValueError("price must be >= 0")
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("qty must be a positive integer")
        subtotal += price * qty

    amount = subtotal
    if coupon == "SAVE10" and subtotal >= COUPON_MIN_SUBTOTAL:
        amount = amount * (1 - COUPON_RATE)
    if vip:
        amount = amount * (1 - VIP_RATE)

    shipping = 0.0 if amount >= FREE_SHIPPING_THRESHOLD else SHIPPING_FEE
    return round(amount + shipping, 2)
