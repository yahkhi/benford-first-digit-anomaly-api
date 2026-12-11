from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from benford.db import Base
from benford.knowledge import ingest, read_notes
from benford.models import KnowledgeChunk


def fake_embed(texts: list[str]) -> list[list[float]]:
    return [[0.0] * 384 for _ in texts]


def _write_notes(directory) -> None:
    (directory / "01_a.md").write_text("# Note A\n\nText A", encoding="utf-8")
    (directory / "02_b.md").write_text("# Note B\n\nText B", encoding="utf-8")


def test_read_notes_extracts_title(tmp_path):
    _write_notes(tmp_path)
    notes = read_notes(tmp_path)
    assert [n["title"] for n in notes] == ["Note A", "Note B"]
    assert notes[0]["source"] == "01_a.md"


def test_ingest_is_idempotent(tmp_path):
    _write_notes(tmp_path)
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        assert ingest(session, tmp_path, embed=fake_embed) == 2
        assert ingest(session, tmp_path, embed=fake_embed) == 2
        chunks = session.scalars(select(KnowledgeChunk)).all()
        assert len(chunks) == 2
