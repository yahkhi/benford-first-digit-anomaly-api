import pytest

from benford.core import benford_expected, first_digit, first_digit_counts

def test_benford_expected_sums_to_one():
    assert benford_expected().sum() == pytest.approx(1.0)


def test_benford_expected_digit_one():
    assert benford_expected()[0] == pytest.approx(0.30103, abs=1e-5)


def test_first_digit_counts():
    counts = first_digit_counts([1, 12, 2, 0, -3])
    assert counts.tolist() == [2, 1, 1, 0, 0, 0, 0, 0, 0]

    