from pathlib import Path

import pandas as pd

from benford.analysis import analyze
from benford.celery_app import celery_app
from benford.db import SessionLocal
from benford.models import Analysis


@celery_app.task
def run_analysis(analysis_id: int, path: str) -> None:
    with SessionLocal() as db:
        record = db.get(Analysis, analysis_id)
        if record is None:
            return
        try:
            df = pd.read_csv(path)
            if record.column_name not in df.columns:
                raise ValueError(f"Column '{record.column_name}' not found")
            result = analyze(df[record.column_name].dropna())
            record.set_result(result)
        except (
            ValueError,
            pd.errors.ParserError,
            pd.errors.EmptyDataError,
            UnicodeDecodeError,
        ) as error:
            record.status = "failed"
            record.error = str(error)[:500]
        finally:
            Path(path).unlink(missing_ok=True)
        db.commit()
