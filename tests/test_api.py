import numpy as np
import pandas as pd
from fastapi.testclient import TestClient

from benford.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def _csv_bytes(n=500):
    rng = np.random.default_rng(42)
    return pd.DataFrame({"amount": 10 ** rng.uniform(0, 6, n)}).to_csv(index=False)


def test_analyze_ok():
    response = client.post(
        "/analyze",
        files={"file": ("data.csv", _csv_bytes(), "text/csv")},
        data={"column": "amount"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["n"] == 500
    assert "verdict" in body


def test_analyze_missing_column():
    response = client.post(
        "/analyze",
        files={"file": ("data.csv", _csv_bytes(), "text/csv")},
        data={"column": "nope"},
    )
    assert response.status_code == 400


def test_analyze_too_few_rows():
    response = client.post(
        "/analyze",
        files={"file": ("data.csv", _csv_bytes(10), "text/csv")},
        data={"column": "amount"},
    )
    assert response.status_code == 400
