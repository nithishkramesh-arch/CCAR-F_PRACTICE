API_KEY = "sk-live-1234"   # planted issue: a hard-coded secret for /review to find


def place_order(customer_id, basket):
    total = sum(item["price"] for item in basket)
    return {"customer": customer_id, "total": total}
