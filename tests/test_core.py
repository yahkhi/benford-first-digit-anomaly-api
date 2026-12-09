import numpy as np
import pytest

from benford.core import (
    benford_expected,
    chi_square_test,
    first_digit,
    first_digit_counts,
    mad,
    mad_verdict,
)


def test_first_digit_simple_number():
    assert first_digit(123) == 1


def test_first_digit_negative_number():
    assert first_digit(-45) == 4


def test_first_digit_small_decimal():
    assert first_digit(0.0042) == 4


def test_first_digit_zero():
    assert first_digit(0) is None


def test_benford_expected_sums_to_one():
    assert benford_expected().sum() == pytest.approx(1.0)


def test_benford_expected_digit_one():
    assert benford_expected()[0] == pytest.approx(0.30103, abs=1e-5)


def test_first_digit_counts():
    counts = first_digit_counts([1, 12, 2, 0, -3])
    assert counts.tolist() == [2, 1, 1, 0, 0, 0, 0, 0, 0]


def test_perfect_benford_has_zero_mad_and_high_p():
    counts = np.round(benford_expected() * 100_000).astype(int)
    assert mad(counts) < 1e-4
    _, p = chi_square_test(counts)
    assert p > 0.99


def test_equal_digits_do_not_match_benford():
    counts = np.full(9, 1000)
    _, p = chi_square_test(counts)
    assert p < 0.001
    assert mad(counts) > 0.03


def test_empty_counts_raise_error():
    with pytest.raises(ValueError):
        mad(np.zeros(9, dtype=int))


def test_mad_verdict_close():
    assert mad_verdict(0.004) == "close_conformity"


def test_mad_verdict_acceptable():
    assert mad_verdict(0.01) == "acceptable_conformity"


def test_mad_verdict_marginal():
    assert mad_verdict(0.014) == "marginally_acceptable"


def test_mad_verdict_nonconformity():
    assert mad_verdict(0.05) == "nonconformity"
