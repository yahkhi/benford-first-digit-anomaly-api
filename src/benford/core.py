import numpy as np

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
    """Zlicza pierwsze cyfry 1-9. Zwraca listę 9 liczb."""
    counts = np.zeros(9, dtype=int)
    for v in values:
        d = first_digit(v)
        if d is not None:
            counts[d - 1] += 1
    return counts