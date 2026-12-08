from fastapi import FastAPI

app = FastAPI(title="Benford Anomaly Detection API")


@app.get("/health")
def health():
    return {"status": "ok"}