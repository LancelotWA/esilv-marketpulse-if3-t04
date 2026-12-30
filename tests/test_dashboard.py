"""Tests du dashboard, avec les données synthétiques : aucun appel à Yahoo."""

import pandas as pd

from src.app.dashboard import build_view, create_app, select_period
from src.data import provider

SOURCE = "données de test"


def read_fixture():
    return pd.read_csv("tests/fixtures/sample_prices.csv", index_col="date", parse_dates=True)


def test_create_app_uses_the_given_loader():
    calls = []

    def fake_load():
        calls.append(1)
        return read_fixture()

    app = create_app(load=fake_load, source=SOURCE)
    assert calls == [1]
    assert app.layout is not None


def test_three_curves_starting_at_100():
    _, _, curves, returns = build_view(read_fixture(), 12, SOURCE)
    assert [trace.name for trace in curves.data] == ["Airbus", "Safran", "CAC 40"]
    for trace in curves.data:
        assert trace.y[0] == 100
    assert len(returns.data) == 3


def test_select_period_keeps_the_last_months():
    prices = read_fixture()
    result = select_period(prices, 3)
    assert result.index[-1] == prices.index[-1]
    assert result.index[0] >= prices.index[-1] - pd.DateOffset(months=3)
    assert len(result) < len(prices)


def test_period_changes_the_results():
    prices = read_fixture()
    one_month = build_view(prices, 1, SOURCE)
    one_year = build_view(prices, 12, SOURCE)
    assert len(one_month[2].data[0].x) < len(one_year[2].data[0].x)
    assert one_month[2].data[0].y[0] == 100
    assert str(one_month[1]) != str(one_year[1])


def test_source_period_and_frequency_are_shown():
    context, _, _, _ = build_view(read_fixture(), 12, SOURCE)
    assert SOURCE in context
    assert "Période" in context
    assert "quotidienne" in context


def test_network_failure_shows_a_message(monkeypatch):
    def no_network(ticker):
        raise ConnectionError("pas de réseau")

    monkeypatch.setattr(provider.yf, "Ticker", no_network)
    page = str(create_app().layout)
    assert "Données indisponibles" in page
    assert "Yahoo Finance ne répond pas" in page
    assert "Graph" not in page
