# Multi-File Hook Smoke Fixture

A small order utility module.

The current helper calculates the total of a list of item prices:

    from src.orders import order_total

    total = order_total([12.50, 7.50])
    print(total)  # 20.0

Run tests with:

    python -m unittest discover -s tests -v
