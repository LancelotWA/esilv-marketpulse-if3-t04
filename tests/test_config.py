import pandas as pd

from src.config import TICKERS


def test_three_distinct_instruments_without_aapl():
    assert len(set(TICKERS)) == 3
    assert "AAPL" not in TICKERS


def test_fixture_matches_the_contract():
    prices = pd.read_csv("tests/fixtures/sample_prices.csv", index_col="date", parse_dates=True)
    assert list(prices.columns) == TICKERS
    assert prices.index.is_monotonic_increasing
    assert not prices.isna().any().any()
