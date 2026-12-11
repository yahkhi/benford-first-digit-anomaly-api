from datetime import datetime

from pydantic import BaseModel, ConfigDict, computed_field

from benford.analysis import recommend_test, verdict_from_chi2, verdict_from_mad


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
    counts: dict[str, int] | None

    @computed_field
    @property
    def recommended_test(self) -> str | None:
        if self.n is None:
            return None
        return recommend_test(self.n)

    @computed_field
    @property
    def verdict_chi2(self) -> str | None:
        if self.p_value is None:
            return None
        return verdict_from_chi2(self.p_value)

    @computed_field
    @property
    def verdict_mad(self) -> str | None:
        if self.mad is None:
            return None
        return verdict_from_mad(self.mad)
