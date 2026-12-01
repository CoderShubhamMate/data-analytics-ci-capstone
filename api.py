from fastapi import FastAPI
from pipeline import run_pipeline

app = FastAPI(title="Data Analytics CI/CD Capstone")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/kpis")
def get_kpis():
    return run_pipeline()
