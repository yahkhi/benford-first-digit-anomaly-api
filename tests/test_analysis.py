import numpy as np
import pandas as pd
import pytest

from benford.analysis import analyze, analyze_csv, recommend_test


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


def test_analyze_csv(tmp_path):
    rng = np.random.default_rng(42)
    path = tmp_path / "data.csv"
    pd.DataFrame({"amount": 10 ** rng.uniform(0, 6, 500)}).to_csv(path, index=False)

    result = analyze_csv(path, "amount")
    assert result.n == 500


def test_analyze_csv_missing_column(tmp_path):
    path = tmp_path / "data.csv"
    pd.DataFrame({"a": range(200)}).to_csv(path, index=False)

    with pytest.raises(KeyError):
        analyze_csv(path, "amount")


def test_recommend_test_uses_chi2_for_small_samples():
    assert recommend_test(110) == "chi2"
    assert recommend_test(499) == "chi2"


def test_recommend_test_uses_mad_for_larger_samples():
    assert recommend_test(500) == "mad"
    assert recommend_test(5000) == "mad"
