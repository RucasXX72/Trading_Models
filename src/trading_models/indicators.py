"""Technical indicators for price series."""

from __future__ import annotations

from collections.abc import Sequence

__all__ = ["moving_average", "exponential_moving_average"]


def _validate(prices: Sequence[float], period: int) -> None:
    """Raise ValueError if `period` is not usable for `prices`."""
    if not isinstance(period, int) or isinstance(period, bool):
        raise TypeError(f"period must be an int, got {type(period).__name__}")
    if not 1 <= period <= len(prices):
        raise ValueError(
            f"period must be between 1 and len(prices) ({len(prices)}), got {period}"
        )


def moving_average(prices: Sequence[float], period: int) -> list[float]:
    """Compute the simple moving average (SMA).

    Args:
        prices: Price series, oldest first.
        period: Lookback window. Must be between 1 and len(prices).

    Returns:
        One SMA value per full window, aligned to index `period - 1` onward.

    Raises:
        TypeError: If period is not an int.
        ValueError: If period is out of range.
    """
    _validate(prices, period)
    window_sum = sum(prices[:period])
    result = [window_sum / period]
    for i in range(period, len(prices)):
        window_sum += prices[i] - prices[i - period]
        result.append(window_sum / period)
    return result


def exponential_moving_average(prices: Sequence[float], period: int) -> list[float]:
    """Compute the exponential moving average (EMA).

    Uses smoothing factor alpha = 2 / (period + 1) and seeds the first value
    with the SMA of the first `period` prices.

    Args:
        prices: Price series, oldest first.
        period: Lookback period (N). Must be between 1 and len(prices).

    Returns:
        EMA values, aligned to index `period - 1` onward.

    Raises:
        TypeError: If period is not an int.
        ValueError: If period is out of range.
    """
    _validate(prices, period)
    alpha = 2 / (period + 1)
    result = [sum(prices[:period]) / period]
    for price in prices[period:]:
        result.append(alpha * price + (1 - alpha) * result[-1])
    return result


if __name__ == "__main__":
    sample_prices = [100, 102, 101, 105, 107, 106, 110]
    print("Prices:   ", sample_prices)
    sma = moving_average(sample_prices, 3)
    ema = exponential_moving_average(sample_prices, 3)
    print("3-day SMA:", [round(v, 2) for v in sma])
    print("3-day EMA:", [round(v, 2) for v in ema])
