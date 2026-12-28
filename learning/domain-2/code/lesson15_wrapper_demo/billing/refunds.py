LIMIT = 500


def process_refund(order_id: str, amount: float) -> dict:
    if amount > LIMIT:
        return {"error": "needs a human"}
    return {"refund_id": f"RF-{order_id}"}
