from dataclasses import asdict
from pathlib import Path
from typing import Annotated
from uuid import uuid4

import pandas as pd
from fastapi import Depends, FastAPI, File, Form, HTTPException, Query, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from benford.analysis import analyze, recommend_test
from benford.config import settings
from benford.db import get_db
from benford.explain import Explanation, ExplanationUnavailableError
from benford.explanations import get_or_create_explanation
from benford.models import Analysis
from benford.schemas import AnalysisOut
from benford.tasks import run_analysis

app = FastAPI(title="Benford First-Digit Anomaly API")


@app.get("/health", tags=["System"], summary="Check that the API is running")
def health():
    return {"status": "ok"}


@app.post(
    "/analyze", tags=["Analysis"], summary="Upload a CSV file and run the analysis"
)
def analyze_file(
    file: Annotated[UploadFile, File()],
    column: Annotated[str, Form()],
    db: Annotated[Session, Depends(get_db)],
):
    try:
        df = pd.read_csv(file.file)
    except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeDecodeError):
        raise HTTPException(status_code=400, detail="Could not read the CSV file")

    if column not in df.columns:
        raise HTTPException(
            status_code=400,
            detail=f"Column '{column}' not found. Available: {list(df.columns)}",
        )

    try:
        result = analyze(df[column].dropna())
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    record = Analysis(filename=file.filename, column_name=column)
    record.set_result(result)
    db.add(record)
    db.commit()

    recommended = recommend_test(result.n)
    verdict_recommended = (
        result.verdict_chi2 if recommended == "chi2" else result.verdict_mad
    )
    return {
        "id": record.id,
        **asdict(result),
        "recommended_test": recommended,
        "verdict_recommended": verdict_recommended,
    }


@app.post(
    "/analyze/async",
    status_code=202,
    tags=["Analysis"],
    summary="Upload a CSV file and queue the analysis",
)
def analyze_file_async(
    file: Annotated[UploadFile, File()],
    column: Annotated[str, Form()],
    db: Annotated[Session, Depends(get_db)],
):
    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)
    path = upload_dir / f"{uuid4().hex}.csv"
    path.write_bytes(file.file.read())

    record = Analysis(filename=file.filename, column_name=column, status="pending")
    db.add(record)
    db.commit()

    run_analysis.delay(record.id, str(path))
    return {"id": record.id, "status": record.status}


@app.get(
    "/analyses",
    response_model=list[AnalysisOut],
    tags=["Saved analyses"],
    summary="List saved analyses, newest first",
)
def list_analyses(
    db: Annotated[Session, Depends(get_db)],
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
):
    query = select(Analysis).order_by(Analysis.id.desc()).limit(limit).offset(offset)
    return db.scalars(query).all()


@app.get(
    "/analyses/{analysis_id}",
    response_model=AnalysisOut,
    tags=["Saved analyses"],
    summary="Get a saved analysis by ID",
)
def get_analysis(analysis_id: int, db: Annotated[Session, Depends(get_db)]):
    record = db.get(Analysis, analysis_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Analysis not found")
    return record


@app.get(
    "/analyses/{analysis_id}/explain",
    response_model=Explanation,
    tags=["Explanation"],
    summary="Explain a saved analysis by ID with an LLM",
)
def explain_analysis(analysis_id: int, db: Annotated[Session, Depends(get_db)]):
    record = db.get(Analysis, analysis_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Analysis not found")
    try:
        return get_or_create_explanation(db, record)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))
    except ExplanationUnavailableError as error:
        raise HTTPException(status_code=error.status_code, detail=str(error))
