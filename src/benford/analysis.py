from dataclasses import dataclass

import pandas as pd

from benford.config import settings
from benford.core import (
    benford_expected,
    chi_square_test,
    first_digit_counts,
    mad,
)


def analyze_csv(path, column, **read_csv_kwargs):
    """Read a CSV file and analyze the given numeric column."""
    df = pd.read_csv(path, **read_csv_kwargs)
    if column not in df.columns:
        raise KeyError(f"Column '{column}' not found. Available: {list(df.columns)}")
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
    verdict_chi2: str
    verdict_mad: str


def verdict_from_chi2(p_value: float) -> str:
    return "nonconformity" if p_value < settings.chi2_alpha else "conformity"


def verdict_from_mad(mad_value: float) -> str:
    return "nonconformity" if mad_value > settings.mad_nonconformity else "conformity"


def recommend_test(n: int) -> str:
    return "chi2" if n < settings.mad_min_n else "mad"


def analyze(values):
    """Run the first-digit Benford analysis and return an AnalysisResult."""
    counts = first_digit_counts(values)
    n = int(counts.sum())
    if n < settings.min_observations:
        raise ValueError(
            f"At least {settings.min_observations} numbers are required, got {n}"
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
        verdict_chi2=verdict_from_chi2(p_value),
        verdict_mad=verdict_from_mad(mad_value),
    )
