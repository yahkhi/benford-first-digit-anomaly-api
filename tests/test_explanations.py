from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from benford.db import Base
from benford.explain import Explanation
from benford.explanations import get_or_create_explanation
from benford.models import Analysis, AnalysisExplanation, KnowledgeChunk

REFERENCE = "Valid, A. (2020). A real reference. Journal, 1, 1-2."
NOTES = [
    KnowledgeChunk(source="04.md", title="T", content=f"Text\n\n{REFERENCE}"),
]


def _session() -> Session:
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    return Session(engine)


def _analysis(session: Session) -> Analysis:
    analysis = Analysis(
        column_name="amount",
        n=1200,
        chi2=25.1,
        p_value=0.0015,
        mad=0.011,
        status="done",
    )
    session.add(analysis)
    session.commit()
    return analysis


def test_generates_once_then_uses_cache_and_drops_invented_sources():
    calls = []

    def fake_generate(prompt: str) -> Explanation:
        calls.append(prompt)
        return Explanation(
            summary="s",
            key_points=["k"],
            limitations=["c"],
            sources=[REFERENCE, "Invented, B. (2021). Not in notes."],
        )

    with _session() as session:
        analysis = _analysis(session)
        first = get_or_create_explanation(
            session, analysis, generate=fake_generate, find_notes=lambda s, q: NOTES
        )
        second = get_or_create_explanation(
            session, analysis, generate=fake_generate, find_notes=lambda s, q: NOTES
        )
        saved = session.scalar(select(func.count()).select_from(AnalysisExplanation))

    assert len(calls) == 1
    assert first.sources == [REFERENCE]
    assert second.sources == [REFERENCE]
    assert saved == 1


def test_analysis_without_result_raises():
    with _session() as session:
        analysis = Analysis(column_name="amount", status="pending")
        session.add(analysis)
        session.commit()
        try:
            get_or_create_explanation(session, analysis, find_notes=lambda s, q: [])
        except ValueError as error:
            assert "no result" in str(error)
        else:
            raise AssertionError("ValueError expected")
