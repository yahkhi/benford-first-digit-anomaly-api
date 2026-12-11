from collections.abc import Callable
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from benford.db import SessionLocal
from benford.embeddings import embed_texts
from benford.models import KnowledgeChunk

KNOWLEDGE_DIR = Path("knowledge")


def read_notes(directory: Path) -> list[dict[str, str]]:
    notes = []
    for path in sorted(directory.glob("*.md")):
        content = path.read_text(encoding="utf-8")
        first_line = content.splitlines()[0] if content else ""
        title = first_line.removeprefix("# ").strip() or path.stem
        notes.append({"source": path.name, "title": title, "content": content})
    return notes


def ingest(
    session: Session,
    directory: Path = KNOWLEDGE_DIR,
    embed: Callable[[list[str]], list[list[float]]] = embed_texts,
) -> int:
    notes = read_notes(directory)
    vectors = embed([note["content"] for note in notes])
    for note, vector in zip(notes, vectors, strict=True):
        chunk = session.scalar(
            select(KnowledgeChunk).where(KnowledgeChunk.source == note["source"])
        )
        if chunk is None:
            chunk = KnowledgeChunk(source=note["source"])
            session.add(chunk)
        chunk.title = note["title"]
        chunk.content = note["content"]
        chunk.embedding = vector
    session.commit()
    return len(notes)


def main() -> None:
    with SessionLocal() as session:
        count = ingest(session)
    print(f"Ingested {count} notes")


if __name__ == "__main__":
    main()
