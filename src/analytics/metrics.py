"""Calculs financiers. Les résultats sont en décimal : 0.05 veut dire 5 %."""

import pandas as pd


def daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Rendement entre deux dates consécutives."""
    raise NotImplementedError


def cumulative_performance(prices: pd.DataFrame) -> pd.DataFrame:
    """Performance depuis la première date."""
    raise NotImplementedError


def base_100(prices: pd.DataFrame) -> pd.DataFrame:
    """Courbes normalisées : la première date vaut 100."""
    raise NotImplementedError


def gap_vs_benchmark(prices: pd.DataFrame, benchmark: str) -> pd.DataFrame:
    """Performance de A et de B moins celle de l'indice."""
    raise NotImplementedError
