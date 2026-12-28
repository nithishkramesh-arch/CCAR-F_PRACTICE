from billing import issue_refund


def goodwill(order_id):
    return issue_refund(order_id, 15)
