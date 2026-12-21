from collections.abc import Callable

from sqlalchemy import select
from sqlalchemy.orm import Session

from benford.config import settings
from benford.embeddings import embed_texts
from benford.models import KnowledgeChunk

TEST_NAMES = {"chi2": "chi-square", "mad": "MAD"}


def build_queries(recommended_test: str) -> list[str]:
    name = TEST_NAMES[recommended_test]
    return [
        f"What is the {name} test and how does it work?",
        f"Why is the {name} test recommended, and what are its limitations?",
        "How should this result be interpreted, and what are its limits?",
    ]


def retrieve(
    session: Session,
    queries: list[str],
    embed: Callable[[list[str]], list[list[float]]] = embed_texts,
) -> list[KnowledgeChunk]:
    rankings = []
    for vector in embed(queries):
        stmt = select(KnowledgeChunk).order_by(
            KnowledgeChunk.embedding.cosine_distance(vector)
        )
        rankings.append(list(session.scalars(stmt)))

    notes: dict[int, KnowledgeChunk] = {}
    for same_position in zip(*rankings):
        for note in same_position:
            notes.setdefault(note.id, note)
    return list(notes.values())[: settings.rag_top_k]
