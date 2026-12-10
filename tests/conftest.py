import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from benford.celery_app import celery_app
from benford.config import settings
from benford.db import Base, get_db
from benford.main import app


@pytest.fixture
def client(monkeypatch, tmp_path):
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    testing_session = sessionmaker(bind=engine, expire_on_commit=False)

    def override_get_db():
        with testing_session() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    monkeypatch.setattr("benford.tasks.SessionLocal", testing_session)
    monkeypatch.setattr(settings, "upload_dir", str(tmp_path))
    celery_app.conf.task_always_eager = True

    with TestClient(app) as test_client:
        yield test_client

    celery_app.conf.task_always_eager = False
    app.dependency_overrides.clear()
