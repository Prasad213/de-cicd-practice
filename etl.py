def transform_orders(orders):
    return [
        {
            "order_id": order["order_id"],
            "amount": order["amount"]
        }
        for order in orders
        if order["amount"] >= 0
    ]
    