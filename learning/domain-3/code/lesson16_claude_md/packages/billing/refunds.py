def refund_cents(order_total_cents: int, percent: int) -> int:
    return order_total_cents * percent // 100
