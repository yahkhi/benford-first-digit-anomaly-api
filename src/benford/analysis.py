from dataclasses import dataclass

from benford.core import (
    benford_expected,
    chi_square_test,
    first_digit_counts,
    mad,
    mad_verdict,
)

MIN_OBSERVATIONS = 100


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
    if n < MIN_OBSERVATIONS:
        raise ValueError(f"Potrzeba co najmniej {MIN_OBSERVATIONS} liczb, jest {n}")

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