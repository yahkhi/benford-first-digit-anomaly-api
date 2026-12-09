from dataclasses import asdict
from typing import Annotated

import pandas as pd
from fastapi import Depends, FastAPI, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from benford.analysis import analyze
from benford.db import get_db
from benford.models import Analysis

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
        n=int(result.n),
        chi2=float(result.chi2),
        p_value=float(result.p_value),
        mad=float(result.mad),
        verdict=result.verdict,
        counts={
            str(digit): int(count)
            for digit, count in enumerate(result.counts, start=1)
        },
    )
    db.add(record)
    db.commit()

    return {"id": record.id, **asdict(result)}