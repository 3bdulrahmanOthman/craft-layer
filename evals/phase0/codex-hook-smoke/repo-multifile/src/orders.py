"""Order utilities for the Codex Hook smoke fixture."""


def order_total(item_prices: list[float]) -> float:
    """Return the sum of item prices."""
    return round(sum(item_prices), 2)
