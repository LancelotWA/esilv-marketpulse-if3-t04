"""Interface Dash. Le dashboard affiche les résultats, les calculs viennent de metrics.py."""

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from src.analytics.metrics import base_100, cumulative_performance, daily_returns, gap_vs_benchmark
from src.config import BENCHMARK, INSTRUMENT_A, INSTRUMENT_B, TICKERS
from src.data.provider import DataError, load_prices

NAMES = {INSTRUMENT_A: "Airbus", INSTRUMENT_B: "Safran", BENCHMARK: "CAC 40"}
TITLE = "MarketPulse : Airbus et Safran face au CAC 40"
PERIODS = [1, 3, 6, 12]
CARD_STYLE = {"display": "inline-block", "vertical-align": "top", "margin-right": "40px"}


def select_period(prices: pd.DataFrame, months: int) -> pd.DataFrame:
    """Garde les derniers mois, en partant de la dernière date disponible."""
    start = prices.index[-1] - pd.DateOffset(months=months)
    return prices[prices.index >= start]


def make_figure(data: pd.DataFrame, title: str, y_title: str) -> go.Figure:
    """Une courbe par série."""
    figure = go.Figure()
    for ticker in TICKERS:
        figure.add_trace(go.Scatter(x=data.index, y=data[ticker], mode="lines", name=NAMES[ticker]))
    figure.update_layout(title=title, xaxis_title="Date", yaxis_title=y_title)
    return figure


def make_kpis(prices: pd.DataFrame) -> list:
    """Performance de chaque série et écart des deux actions face au CAC 40."""
    performance = cumulative_performance(prices).iloc[-1]
    gap = gap_vs_benchmark(prices, BENCHMARK).iloc[-1]

    cards = []
    for ticker in TICKERS:
        lines = [html.H3(NAMES[ticker]), html.P(f"Performance : {performance[ticker]:+.2%}")]
        if ticker != BENCHMARK:
            lines.append(html.P(f"Écart / CAC 40 : {gap[ticker] * 100:+.2f} pts"))
        cards.append(html.Div(lines, style=CARD_STYLE))
    return cards


def build_view(prices: pd.DataFrame, months: int, source: str) -> tuple:
    """Contenu de la page pour la période choisie : contexte, KPI et deux graphiques."""
    prices = select_period(prices, months)
    start = prices.index[0].strftime("%d/%m/%Y")
    end = prices.index[-1].strftime("%d/%m/%Y")
    context = f"Source : {source} | Période : du {start} au {end} | Fréquence : quotidienne"

    curves = make_figure(base_100(prices), "Trois courbes en base 100", "Base 100")
    returns = make_figure(daily_returns(prices), "Rendements quotidiens", "Rendement")
    returns.update_yaxes(tickformat=".1%")
    return context, make_kpis(prices), curves, returns


def create_app(load=load_prices, source: str = "Yahoo Finance") -> Dash:
    """Construit l'application. `load` peut être remplacé par un faux chargeur dans les tests."""
    app = Dash(__name__, title="MarketPulse")

    try:
        prices = load()
    except DataError as error:
        app.layout = html.Div(
            [
                html.H1(TITLE),
                html.P(f"Données indisponibles : {error}"),
                html.P("Vérifiez la connexion internet puis relancez l'application."),
            ]
        )
        return app

    app.layout = html.Div(
        [
            html.H1(TITLE),
            html.P(id="context"),
            dcc.RadioItems(
                id="period",
                options=[{"label": f"{months} mois", "value": months} for months in PERIODS],
                value=12,
                inline=True,
            ),
            html.Div(id="kpis"),
            dcc.Graph(id="curves"),
            dcc.Graph(id="returns"),
        ]
    )

    @app.callback(
        Output("context", "children"),
        Output("kpis", "children"),
        Output("curves", "figure"),
        Output("returns", "figure"),
        Input("period", "value"),
    )
    def update(months):
        return build_view(prices, months, source)

    return app


if __name__ == "__main__":
    create_app().run()
