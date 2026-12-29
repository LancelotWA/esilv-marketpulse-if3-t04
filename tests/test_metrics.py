"""Tests des calculs financiers, avec des résultats calculés à la main."""

import pandas as pd
import pytest

from src.analytics.metrics import (
    base_100,
    cumulative_performance,
    daily_returns,
    gap_vs_benchmark,
)

FUNCTIONS = [
    daily_returns,
    cumulative_performance,
    base_100,
    lambda prices: gap_vs_benchmark(prices, "I"),
]


@pytest.fixture
def prices() -> pd.DataFrame:
    dates = pd.to_datetime(["2025-01-02", "2025-01-03", "2025-01-06"])
    return pd.DataFrame(
        {
            "A": [100.0, 110.0, 99.0],
            "B": [50.0, 55.0, 66.0],
            "I": [200.0, 210.0, 220.5],
        },
        index=dates,
    )


def test_daily_returns(prices):
    result = daily_returns(prices)
    assert list(result.index) == list(prices.index[1:])
    assert result["A"].tolist() == pytest.approx([0.10, -0.10])
    assert result["B"].tolist() == pytest.approx([0.10, 0.20])
    assert result["I"].tolist() == pytest.approx([0.05, 0.05])


def test_cumulative_performance(prices):
    result = cumulative_performance(prices)
    assert result["A"].tolist() == pytest.approx([0.0, 0.10, -0.01])
    assert result["B"].tolist() == pytest.approx([0.0, 0.10, 0.32])
    assert result["I"].tolist() == pytest.approx([0.0, 0.05, 0.1025])


def test_base_100(prices):
    result = base_100(prices)
    assert (result.iloc[0] == 100).all()
    assert result["A"].tolist() == pytest.approx([100, 110, 99])
    assert result["B"].tolist() == pytest.approx([100, 110, 132])


def test_gap_vs_benchmark(prices):
    result = gap_vs_benchmark(prices, "I")
    assert list(result.columns) == ["A", "B"]
    assert result["A"].tolist() == pytest.approx([0.0, 0.05, -0.1125])
    assert result["B"].tolist() == pytest.approx([0.0, 0.05, 0.2175])


def test_unknown_benchmark(prices):
    with pytest.raises(ValueError, match="Indice absent"):
        gap_vs_benchmark(prices, "X")


@pytest.mark.parametrize("function", FUNCTIONS)
def test_empty_prices(prices, function):
    with pytest.raises(ValueError, match="vide"):
        function(prices.iloc[0:0])


@pytest.mark.parametrize("function", FUNCTIONS)
def test_first_price_zero(prices, function):
    prices.iloc[0, 0] = 0
    with pytest.raises(ValueError, match="non nul"):
        function(prices)


@pytest.mark.parametrize("function", FUNCTIONS)
def test_prices_not_modified(prices, function):
    before = prices.copy()
    function(prices)
    pd.testing.assert_frame_equal(prices, before)
