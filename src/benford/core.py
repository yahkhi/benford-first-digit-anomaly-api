import numpy as np
from scipy.stats import chisquare

digits = np.arange(1, 10)


def benford_expected():
    """Oczekiwane częstości pierwszych cyfr 1-9 według prawa Benforda"""
    return np.log10(1 + 1 / digits)


def first_digit(value):
    for char in str(abs(value)):
        if char.isdigit() and char != "0":
            return int(char)
    return None


def first_digit_counts(values):
    """Zlicza pierwsze cyfry 1-9. Zwraca listę 9 liczb"""
    counts = np.zeros(9, dtype=int)
    for v in values:
        d = first_digit(v)
        if d is not None:
            counts[d - 1] += 1
    return counts


def chi_square_test(counts):
    """Test chi² zgodności z Benfordem. Zwraca statystykę, p_value"""
    total = counts.sum()
    if total == 0:
        raise ValueError("Brak danych do przetestowania")
    result = chisquare(counts, benford_expected() * total)
    return float(result.statistic), float(result.pvalue)


def mad(counts):
    """Średnie odchylenie bezwzględne od rozkładu Benforda"""
    total = counts.sum()
    if total == 0:
        raise ValueError("Brak danych do przetestowania")
    observed = counts / total
    return float(np.mean(np.abs(observed - benford_expected())))


def mad_verdict(value):
    """Progi zgodności z rozkładem Benfordem według Nigriniego (źródło: Nigrini, M. J. (2012). Benford's Law: Applications for forensic accounting, auditing, and fraud detection. John Wiley & Sons)"""
    if value <= 0.006:
        return "close_conformity"
    if value <= 0.012:
        return "acceptable_conformity"
    if value <= 0.015:
        return "marginally_acceptable"
    return "nonconformity"
