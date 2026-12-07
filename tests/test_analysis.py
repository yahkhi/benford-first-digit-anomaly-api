import numpy as np
import pytest

from benford.analysis import analyze


def test_benford_like_data_conforms():
    rng = np.random.default_rng(42)
    values = 10 ** rng.uniform(0, 6, 5000)
    result = analyze(values)
    assert result.n == 5000
    assert result.verdict in ("close_conformity", "acceptable_conformity")


def test_uniform_data_is_flagged():
    rng = np.random.default_rng(42)
    values = rng.uniform(1, 1_000_000, 5000)
    result = analyze(values)
    assert result.verdict == "nonconformity"


def test_too_few_numbers_raise_error():
    with pytest.raises(ValueError):
        analyze([1, 2, 3])