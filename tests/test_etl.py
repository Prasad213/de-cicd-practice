import unittest
from etl import transform_orders


class TestTransformOrders(unittest.TestCase):

    def test_positive_orders(self):
        orders = [
            {"order_id": 1, "amount": 100},
            {"order_id": 2, "amount": 200}
        ]

        result = transform_orders(orders)

        self.assertEqual(len(result), 2)
        self.assertEqual(
    result,
    [
        {"order_id": 1, "amount": 100},
        {"order_id": 2, "amount": 200}
    ]
)


if __name__ == "__main__":
    unittest.main()