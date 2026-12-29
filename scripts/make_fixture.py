"""Génère des prix SYNTHÉTIQUES pour les tests. Ce ne sont pas des données de marché."""

import numpy as np
import pandas as pd

from src.config import TICKERS

dates = pd.bdate_range("2025-01-02", periods=260, name="date")
rng = np.random.default_rng(42)
moves = rng.normal(0.0005, 0.015, size=(len(dates), len(TICKERS)))
prices = pd.DataFrame(100 * np.exp(moves.cumsum(axis=0)), index=dates, columns=TICKERS)
prices.round(2).to_csv("tests/fixtures/sample_prices.csv")
