from dataclasses import asdict
from typing import Annotated

import pandas as pd
from fastapi import Depends, FastAPI, File, Form, HTTPException, Query, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from benford.analysis import analyze
from benford.db import get_db
from benford.models import Analysis
from benford.schemas import AnalysisOut

app = FastAPI(title="Benford Anomaly Detection API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze")
def analyze_file(
    file: Annotated[UploadFile, File()],
    column: Annotated[str, Form()],
    db: Annotated[Session, Depends(get_db)],
):
    try:
        df = pd.read_csv(file.file)
    except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeDecodeError):
        raise HTTPException(status_code=400, detail="Nie udało się wczytać pliku CSV")

    if column not in df.columns:
        raise HTTPException(
            status_code=400,
            detail=f"Brak kolumny '{column}'. Dostępne: {list(df.columns)}",
        )

    try:
        result = analyze(df[column].dropna())
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    record = Analysis(
        filename=file.filename,
        column_name=column,
        status="done",
        n=int(result.n),
        chi2=float(result.chi2),
        p_value=float(result.p_value),
        mad=float(result.mad),
        verdict=result.verdict,
        counts={
            str(digit): int(count) for digit, count in enumerate(result.counts, start=1)
        },
    )
    db.add(record)
    db.commit()

    return {"id": record.id, **asdict(result)}


@app.get("/analyses", response_model=list[AnalysisOut])
def list_analyses(
    db: Annotated[Session, Depends(get_db)],
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
):
    query = select(Analysis).order_by(Analysis.id.desc()).limit(limit).offset(offset)
    return db.scalars(query).all()


@app.get("/analyses/{analysis_id}", response_model=AnalysisOut)
def get_analysis(analysis_id: int, db: Annotated[Session, Depends(get_db)]):
    record = db.get(Analysis, analysis_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Nie znaleziono analizy")
    return record
