from dataclasses import asdict
from typing import Annotated

import pandas as pd
from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from benford.analysis import analyze

app = FastAPI(title="Benford Anomaly Detection API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze")
def analyze_file(
    file: Annotated[UploadFile, File()],
    column: Annotated[str, Form()],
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

    return asdict(result)