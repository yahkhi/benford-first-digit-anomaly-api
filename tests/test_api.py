import numpy as np
import pandas as pd

from benford.explain import Explanation, ExplanationUnavailableError


def _csv_bytes(n):
    rng = np.random.default_rng(0)
    values = 10 ** rng.uniform(0, 5, n)
    return pd.DataFrame({"amount": values}).to_csv(index=False).encode()


def _upload(client, n=1000):
    return client.post(
        "/analyze",
        files={"file": ("data.csv", _csv_bytes(n), "text/csv")},
        data={"column": "amount"},
    )


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_analyze_ok(client):
    response = _upload(client)
    assert response.status_code == 200
    body = response.json()
    assert "id" in body
    assert body["n"] == 1000
    assert body["verdict_chi2"] in ("conformity", "nonconformity")
    assert body["verdict_mad"] in ("conformity", "nonconformity")


def test_analyze_missing_column(client):
    response = client.post(
        "/analyze",
        files={"file": ("data.csv", _csv_bytes(500), "text/csv")},
        data={"column": "no_such_column"},
    )
    assert response.status_code == 400
    assert "not found" in response.json()["detail"]


def test_analyze_too_few_rows(client):
    response = _upload(client, n=10)
    assert response.status_code == 400


def test_list_analyses_empty(client):
    response = client.get("/analyses")
    assert response.status_code == 200
    assert response.json() == []


def test_get_analysis_after_upload(client):
    created = _upload(client).json()
    response = client.get(f"/analyses/{created['id']}")
    assert response.status_code == 200
    body = response.json()
    assert body["n"] == 1000
    assert body["filename"] == "data.csv"
    assert body["status"] == "done"
    assert body["recommended_test"] == "mad"
    assert body["verdict_chi2"] in ("conformity", "nonconformity")
    assert body["verdict_mad"] in ("conformity", "nonconformity")


def test_list_analyses_newest_first(client):
    first = _upload(client).json()["id"]
    second = _upload(client).json()["id"]
    ids = [item["id"] for item in client.get("/analyses").json()]
    assert ids == [second, first]


def test_get_analysis_not_found(client):
    response = client.get("/analyses/999")
    assert response.status_code == 404


def test_analyze_async_ok(client):
    response = client.post(
        "/analyze/async",
        files={"file": ("data.csv", _csv_bytes(500), "text/csv")},
        data={"column": "amount"},
    )
    assert response.status_code == 202
    analysis = client.get(f"/analyses/{response.json()['id']}").json()
    assert analysis["status"] == "done"
    assert analysis["n"] == 500


def test_analyze_async_too_few_rows(client):
    response = client.post(
        "/analyze/async",
        files={"file": ("data.csv", _csv_bytes(10), "text/csv")},
        data={"column": "amount"},
    )
    assert response.status_code == 202
    analysis = client.get(f"/analyses/{response.json()['id']}").json()
    assert analysis["status"] == "failed"
    assert analysis["error"]


def test_recommended_test_chi2_for_small_sample(client):
    created = _upload(client, n=120).json()
    assert created["recommended_test"] == "chi2"
    detail = client.get(f"/analyses/{created['id']}").json()
    assert detail["recommended_test"] == "chi2"


def test_explain_unknown_analysis_returns_404(client):
    assert client.get("/analyses/99999/explain").status_code == 404


def test_explain_returns_explanation(client, monkeypatch):
    analysis_id = _upload(client).json()["id"]
    monkeypatch.setattr(
        "benford.main.get_or_create_explanation",
        lambda db, record: Explanation(
            summary="s", key_points=["k"], limitations=["c"], sources=[]
        ),
    )
    response = client.get(f"/analyses/{analysis_id}/explain")
    assert response.status_code == 200
    assert response.json()["summary"] == "s"


def test_explain_returns_503_when_llm_unavailable(client, monkeypatch):
    analysis_id = _upload(client).json()["id"]

    def broken(db, record):
        raise ExplanationUnavailableError("The LLM is not configured")

    monkeypatch.setattr("benford.main.get_or_create_explanation", broken)
    response = client.get(f"/analyses/{analysis_id}/explain")
    assert response.status_code == 503
