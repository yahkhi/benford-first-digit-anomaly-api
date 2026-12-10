from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AnalysisOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    filename: str | None
    column_name: str
    status: str
    error: str | None
    n: int | None
    chi2: float | None
    p_value: float | None
    mad: float | None
    verdict: str | None
    counts: dict[str, int] | None
