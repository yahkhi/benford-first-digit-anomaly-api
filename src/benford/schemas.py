from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AnalysisOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    filename: str | None
    column_name: str
    n: int
    chi2: float
    p_value: float
    mad: float
    verdict: str
    counts: dict[str, int]
