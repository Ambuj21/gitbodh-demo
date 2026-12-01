COUPONS = {"STUDENT10": 0.10, "FESTIVE20": 0.20}
GST = 0.18


def apply_discount(amount: float, coupon: str) -> float:
    rate = COUPONS.get(coupon, 0.0)
    return round(amount * (1 - rate), 2)


def tax(amount: float) -> float:
    return round(amount * GST, 2)
