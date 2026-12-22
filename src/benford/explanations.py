from collections.abc import Callable

from sqlalchemy import select
from sqlalchemy.orm import Session

from benford.analysis import recommend_test, verdict_from_chi2, verdict_from_mad
from benford.config import settings
from benford.explain import Explanation, explain, generate_explanation
from benford.models import Analysis, AnalysisExplanation, KnowledgeChunk
from benford.retrieval import build_queries, retrieve


def get_or_create_explanation(
    session: Session,
    analysis: Analysis,
    generate: Callable[[str], Explanation] = generate_explanation,
    find_notes: Callable[[Session, list[str]], list[KnowledgeChunk]] = retrieve,
) -> Explanation:
    cached = session.scalar(
        select(AnalysisExplanation).where(
            AnalysisExplanation.analysis_id == analysis.id
        )
    )
    if cached is not None:
        return Explanation(**cached.content)

    if analysis.status != "done" or analysis.p_value is None or analysis.mad is None:
        raise ValueError("Analysis has no result yet")

    verdict_chi2 = verdict_from_chi2(analysis.p_value)
    verdict_mad = verdict_from_mad(analysis.mad)
    recommended = recommend_test(analysis.n)
    verdict_recommended = verdict_chi2 if recommended == "chi2" else verdict_mad
    result = {
        "n": analysis.n,
        "chi2": analysis.chi2,
        "p_value": analysis.p_value,
        "mad": analysis.mad,
        "verdict_chi2": verdict_chi2,
        "verdict_mad": verdict_mad,
        "recommended_test": recommended,
        "verdict_recommended": verdict_recommended,
    }
    queries = build_queries(recommended)
    notes = find_notes(session, queries)
    explanation = explain(result, notes, generate=generate)

    explanation.sources = sorted(
        source
        for source in explanation.sources
        if any(source in note.content for note in notes)
    )

    session.add(
        AnalysisExplanation(
            analysis_id=analysis.id,
            model=settings.llm_model,
            content=explanation.model_dump(),
        )
    )
    session.commit()
    return explanation
