"""Acquisition et nettoyage des prix."""

import pandas as pd
import yfinance as yf

from src.config import TICKERS


class DataError(Exception):
    """Données absentes, incomplètes ou invalides."""


def clean_prices(raw: pd.DataFrame) -> pd.DataFrame:
    """Garde les dates communes, triées, sans doublon. Colonnes dans l'ordre de TICKERS."""
    for ticker in TICKERS:
        if ticker not in raw.columns:
            raise DataError(f"Série manquante : {ticker}.")

    prices = raw[TICKERS].dropna().sort_index()
    prices = prices[~prices.index.duplicated(keep="last")]

    if prices.empty:
        raise DataError("Aucune date commune aux trois séries.")
    return prices


def load_prices() -> pd.DataFrame:
    """Un an de clôtures quotidiennes. Lève DataError si la source échoue."""
    series = {}
    for ticker in TICKERS:
        try:
            history = yf.Ticker(ticker).history(period="1y", auto_adjust=False)
        except Exception as error:
            raise DataError(f"Yahoo Finance ne répond pas pour {ticker}.") from error

        if history.empty:
            raise DataError(f"Yahoo Finance ne renvoie aucune donnée pour {ticker}.")
        series[ticker] = history["Close"].tz_localize(None)

    prices = pd.DataFrame(series)
    prices.index.name = "date"
    return clean_prices(prices)
