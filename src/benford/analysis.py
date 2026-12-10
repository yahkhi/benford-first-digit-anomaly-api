from dataclasses import dataclass

import pandas as pd

from benford.config import settings
from benford.core import (
    benford_expected,
    chi_square_test,
    first_digit_counts,
    mad,
    mad_verdict,
)


def analyze_csv(path, column, **read_csv_kwargs):
    """Wczytuje CSV i analizuje wskazaną kolumnę (z liczbami)"""
    df = pd.read_csv(path, **read_csv_kwargs)
    if column not in df.columns:
        raise KeyError(f"Brak kolumny '{column}'. Dostępne: {list(df.columns)}")
    return analyze(df[column].dropna())


@dataclass
class AnalysisResult:
    n: int
    counts: list
    observed_freq: list
    expected_freq: list
    chi2: float
    p_value: float
    mad: float
    verdict: str


def analyze(values):
    """Bierze listę liczb i zwraca pełny wynik analizy Benforda."""
    counts = first_digit_counts(values)
    n = int(counts.sum())
    if n < settings.min_observations:
        raise ValueError(
            f"Potrzeba co najmniej {settings.min_observations} liczb, jest {n}"
        )

    chi2, p_value = chi_square_test(counts)
    mad_value = mad(counts)

    return AnalysisResult(
        n=n,
        counts=counts.tolist(),
        observed_freq=(counts / n).tolist(),
        expected_freq=benford_expected().tolist(),
        chi2=chi2,
        p_value=p_value,
        mad=mad_value,
        verdict=mad_verdict(mad_value),
    )


def recommend_test(n: int) -> str:
    return "chi2" if n < settings.mad_min_n else "mad"
