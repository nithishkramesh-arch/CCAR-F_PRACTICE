from billing import process_refund


def cancel(order_id, total):
    return process_refund(order_id, total)
