"""Calculs financiers. Les résultats sont en décimal : 0.05 veut dire 5 %."""

import pandas as pd


def _check_prices(prices: pd.DataFrame) -> None:
    """Refuse une série vide ou un premier prix nul ou manquant."""
    if prices.empty:
        raise ValueError("Aucun prix disponible : la série est vide.")
    first = prices.iloc[0]
    if first.isna().any() or (first == 0).any():
        raise ValueError("Le premier prix de chaque série doit être non nul.")


def daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Rendement entre deux dates consécutives.

    La première date n'a pas de rendement : elle est supprimée.
    """
    _check_prices(prices)
    return (prices / prices.shift(1) - 1).iloc[1:]


def cumulative_performance(prices: pd.DataFrame) -> pd.DataFrame:
    """Performance depuis la première date."""
    _check_prices(prices)
    return prices / prices.iloc[0] - 1


def base_100(prices: pd.DataFrame) -> pd.DataFrame:
    """Courbes normalisées : la première date vaut 100."""
    _check_prices(prices)
    return prices / prices.iloc[0] * 100


def gap_vs_benchmark(prices: pd.DataFrame, benchmark: str) -> pd.DataFrame:
    """Performance de A et de B moins celle de l'indice."""
    if benchmark not in prices.columns:
        raise ValueError(f"Indice absent des données : {benchmark}")
    performance = cumulative_performance(prices)
    return performance.drop(columns=benchmark).sub(performance[benchmark], axis=0)
