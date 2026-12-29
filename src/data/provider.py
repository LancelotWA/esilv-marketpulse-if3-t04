"""Acquisition et nettoyage des prix."""

import pandas as pd


class DataError(Exception):
    """Données absentes, incomplètes ou invalides."""


def clean_prices(raw: pd.DataFrame) -> pd.DataFrame:
    """Garde les dates communes, triées, sans doublon. Colonnes dans l'ordre de TICKERS."""
    raise NotImplementedError


def load_prices() -> pd.DataFrame:
    """Un an de clôtures quotidiennes. Lève DataError si la source échoue."""
    raise NotImplementedError
