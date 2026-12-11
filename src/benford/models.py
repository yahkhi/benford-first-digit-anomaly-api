from datetime import datetime

from pgvector.sqlalchemy import Vector
from sqlalchemy import JSON, DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from benford.analysis import AnalysisResult
from benford.config import settings
from benford.db import Base


class Analysis(Base):
    __tablename__ = "analyses"

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    filename: Mapped[str | None] = mapped_column(String(255))
    column_name: Mapped[str] = mapped_column(String(255))
    n: Mapped[int | None]
    chi2: Mapped[float | None]
    p_value: Mapped[float | None]
    mad: Mapped[float | None]
    counts: Mapped[dict | None] = mapped_column(JSON)
    status: Mapped[str] = mapped_column(String(20), server_default="done")
    error: Mapped[str | None] = mapped_column(String(500))

    def set_result(self, result: AnalysisResult) -> None:
        self.n = int(result.n)
        self.chi2 = float(result.chi2)
        self.p_value = float(result.p_value)
        self.mad = float(result.mad)
        self.counts = {
            str(digit): int(count) for digit, count in enumerate(result.counts, start=1)
        }
        self.status = "done"
        self.error = None


class KnowledgeChunk(Base):
    __tablename__ = "knowledge_chunks"

    id: Mapped[int] = mapped_column(primary_key=True)
    source: Mapped[str] = mapped_column(String(100), unique=True)  # file name
    title: Mapped[str] = mapped_column(String(200))
    content: Mapped[str] = mapped_column(Text)
    embedding: Mapped[list[float]] = mapped_column(
        Vector(settings.embedding_dim).with_variant(JSON(), "sqlite")
    )


class AnalysisExplanation(Base):
    __tablename__ = "analysis_explanations"

    id: Mapped[int] = mapped_column(primary_key=True)
    analysis_id: Mapped[int] = mapped_column(
        ForeignKey("analyses.id", ondelete="CASCADE"), unique=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    model: Mapped[str] = mapped_column(String(100))
    content: Mapped[dict] = mapped_column(JSON)
