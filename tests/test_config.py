from benford.analysis import analyze
from benford.config import Settings, settings


def test_database_url_is_built_from_parts(monkeypatch):
    monkeypatch.setenv("POSTGRES_USER", "u")
    monkeypatch.setenv("POSTGRES_PASSWORD", "p")
    monkeypatch.setenv("POSTGRES_DB", "d")
    monkeypatch.setenv("POSTGRES_HOST", "h")
    monkeypatch.setenv("POSTGRES_PORT", "5555")
    assert Settings().database_url == "postgresql+psycopg://u:p@h:5555/d"


def test_settings_read_min_observations_from_environment(monkeypatch):
    monkeypatch.setenv("MIN_OBSERVATIONS", "250")
    assert Settings().min_observations == 250


def test_analyze_uses_min_observations_from_settings(monkeypatch):
    monkeypatch.setattr(settings, "min_observations", 5)
    result = analyze([1, 2, 3, 4, 5, 6, 7])
    assert result.n == 7
