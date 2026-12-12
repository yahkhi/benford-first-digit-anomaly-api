from collections.abc import Callable

from sqlalchemy import select
from sqlalchemy.orm import Session

from benford.config import settings
from benford.embeddings import embed_texts
from benford.models import KnowledgeChunk


def build_query(
    *, n: int, verdict_chi2: str, verdict_mad: str, recommended_test: str
) -> str:
    """Transform an analysis result to a short search query."""
    parts = [
        f"Benford first-digit test with {n} observations.",
        f"Chi-square verdict: {verdict_chi2}. MAD verdict: {verdict_mad}.",
        f"Recommended test: {recommended_test}.",
        "How to interpret this result, and what are the limitations?",
        "Where do the chi-square significance level and the MAD nonconformity threshold come from?",
    ]
    if verdict_chi2 != verdict_mad:
        parts.append("The chi-square test and the MAD test disagree.")
    return " ".join(parts)


def retrieve(
    session: Session,
    query: str,
    embed: Callable[[list[str]], list[list[float]]] = embed_texts,
) -> list[KnowledgeChunk]:
    [vector] = embed([query])
    stmt = (
        select(KnowledgeChunk)
        .order_by(KnowledgeChunk.embedding.cosine_distance(vector))
        .limit(settings.rag_top_k)
    )
    return list(session.scalars(stmt))
