"""Tests for trading_models.indicators."""

import pytest

from trading_models.indicators import exponential_moving_average, moving_average

PRICES = [100, 102, 101, 105, 107, 106, 110]


def test_sma_values():
    assert moving_average(PRICES, 3) == pytest.approx(
        [101.0, 102.6667, 104.3333, 106.0, 107.6667], rel=1e-4
    )


def test_ema_values():
    assert exponential_moving_average(PRICES, 3) == pytest.approx(
        [101.0, 103.0, 105.0, 105.5, 107.75]
    )


def test_constant_prices_stay_constant():
    flat = [5.0] * 6
    assert moving_average(flat, 3) == [5.0] * 4
    assert exponential_moving_average(flat, 3) == [5.0] * 4


def test_period_equal_to_length_returns_single_value():
    assert moving_average(PRICES, len(PRICES)) == pytest.approx([sum(PRICES) / 7])
    assert len(exponential_moving_average(PRICES, len(PRICES))) == 1


@pytest.mark.parametrize("func", [moving_average, exponential_moving_average])
@pytest.mark.parametrize("period", [0, -1, len(PRICES) + 1])
def test_invalid_period_raises_value_error(func, period):
    with pytest.raises(ValueError):
        func(PRICES, period)


@pytest.mark.parametrize("func", [moving_average, exponential_moving_average])
def test_non_int_period_raises_type_error(func):
    with pytest.raises(TypeError):
        func(PRICES, 2.5)
