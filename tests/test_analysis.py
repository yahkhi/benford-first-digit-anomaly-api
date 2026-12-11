import numpy as np
import pandas as pd
import pytest

from benford.analysis import (
    analyze,
    analyze_csv,
    recommend_test,
    verdict_from_chi2,
    verdict_from_mad,
)


def test_benford_like_data_conforms():
    rng = np.random.default_rng(42)
    values = 10 ** rng.uniform(0, 6, 5000)
    result = analyze(values)
    assert result.n == 5000
    assert result.verdict_mad == "conformity"


def test_uniform_data_is_flagged():
    rng = np.random.default_rng(42)
    values = rng.uniform(1, 1_000_000, 5000)
    result = analyze(values)
    assert result.verdict_chi2 == "nonconformity"
    assert result.verdict_mad == "nonconformity"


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


def test_recommend_test_uses_chi2_below_threshold():
    assert recommend_test(110) == "chi2"
    assert recommend_test(999) == "chi2"


def test_recommend_test_uses_mad_from_threshold():
    assert recommend_test(1000) == "mad"
    assert recommend_test(5000) == "mad"


def test_verdict_from_chi2():
    assert verdict_from_chi2(0.01) == "nonconformity"
    assert verdict_from_chi2(0.5) == "conformity"


def test_verdict_from_mad():
    assert verdict_from_mad(0.02) == "nonconformity"
    assert verdict_from_mad(0.005) == "conformity"
