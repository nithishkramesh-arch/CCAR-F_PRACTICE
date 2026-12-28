from billing import refund_order


def handle_damaged_item(order_id):
    return refund_order(order_id, 40)
