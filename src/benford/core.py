import numpy as np
from scipy.stats import chisquare

digits = np.arange(1, 10)


def benford_expected():
    """Expected first-digit frequencies (1-9) under Benford's law."""
    return np.log10(1 + 1 / digits)


def first_digit(value):
    for char in str(abs(value)):
        if char.isdigit() and char != "0":
            return int(char)
    return None


def first_digit_counts(values):
    """Count first digits 1-9. Returns an array of 9 counts."""
    counts = np.zeros(9, dtype=int)
    for v in values:
        d = first_digit(v)
        if d is not None:
            counts[d - 1] += 1
    return counts


def chi_square_test(counts):
    """Chi-square goodness-of-fit test against Benford. Returns (statistic, p_value)."""
    total = counts.sum()
    if total == 0:
        raise ValueError("No data to test")
    result = chisquare(counts, benford_expected() * total)
    return float(result.statistic), float(result.pvalue)


def mad(counts):
    """Mean absolute deviation (MAD) from the Benford distribution."""
    total = counts.sum()
    if total == 0:
        raise ValueError("No data to test")
    observed = counts / total
    return float(np.mean(np.abs(observed - benford_expected())))
