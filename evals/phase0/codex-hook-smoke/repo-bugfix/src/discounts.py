"""Discount helpers for the Codex Hook smoke fixture."""


def discounted_price(price: float, percent: float) -> float:
    """Return the price after a percentage discount."""
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")

    # Intentional bug for Task 2: subtracting the percentage points is incorrect.
    return round(price - percent, 2)
