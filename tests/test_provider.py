import pandas as pd
import pytest

from src.config import TICKERS
from src.data import provider
from src.data.provider import DataError, clean_prices, load_prices


def read_fixture():
    return pd.read_csv("tests/fixtures/sample_prices.csv", index_col="date", parse_dates=True)


def simulate_yahoo(monkeypatch, missing=None, down=False):
    """Remplace Yahoo par les données synthétiques : aucun appel à internet."""

    class FakeTicker:
        def __init__(self, ticker):
            self.ticker = ticker

        def history(self, period, auto_adjust):
            assert period == "1y"
            assert auto_adjust is False
            if down:
                raise ConnectionError("pas de réseau")
            if self.ticker == missing:
                return pd.DataFrame()
            close = read_fixture()[self.ticker].tz_localize("Europe/Paris")
            return pd.DataFrame({"Close": close})

    monkeypatch.setattr(provider.yf, "Ticker", FakeTicker)


def test_clean_prices_sorts_dates_and_columns():
    raw = read_fixture().iloc[::-1, ::-1]
    prices = clean_prices(raw)
    assert prices.index.is_monotonic_increasing
    assert list(prices.columns) == TICKERS


def test_clean_prices_removes_duplicate_dates():
    prices = read_fixture()
    raw = pd.concat([prices, prices.tail(1)])
    assert len(clean_prices(raw)) == len(prices)


def test_clean_prices_keeps_only_common_dates():
    raw = read_fixture()
    raw.iloc[3, 0] = None
    prices = clean_prices(raw)
    assert raw.index[3] not in prices.index
    assert len(prices) == len(raw) - 1


def test_clean_prices_rejects_a_missing_column():
    raw = read_fixture().drop(columns="SAF.PA")
    with pytest.raises(DataError, match="SAF.PA"):
        clean_prices(raw)


def test_clean_prices_rejects_data_without_common_date():
    raw = read_fixture()
    raw["SAF.PA"] = None
    with pytest.raises(DataError, match="Aucune date commune"):
        clean_prices(raw)


def test_load_prices_respects_the_contract(monkeypatch):
    simulate_yahoo(monkeypatch)
    prices = load_prices()
    pd.testing.assert_frame_equal(prices, read_fixture(), check_freq=False)
    assert prices.index.tz is None


def test_load_prices_reports_an_empty_series(monkeypatch):
    simulate_yahoo(monkeypatch, missing="SAF.PA")
    with pytest.raises(DataError, match="SAF.PA"):
        load_prices()


def test_load_prices_reports_a_network_failure(monkeypatch):
    simulate_yahoo(monkeypatch, down=True)
    with pytest.raises(DataError, match="Yahoo Finance"):
        load_prices()
