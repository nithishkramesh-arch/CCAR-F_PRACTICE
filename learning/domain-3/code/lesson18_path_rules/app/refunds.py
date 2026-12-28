def refund_amount(total: float, damaged: bool) -> float:
    return total if damaged else total * 0.9
