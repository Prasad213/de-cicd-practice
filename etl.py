def transform_orders(orders):
    return [
        {
            "order_id": order["order_id"],
            "amount": order["amount"]
        }
        for order in orders
        if order["amount"] >= 200
    ]

def validate_order(order):
    return order["order_id"] is not None