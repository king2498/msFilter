from fastapi import FastAPI
from app.models.schema import Candidate
from app.orchestrator import run_pipeline

app = FastAPI()

@app.post("/process")
def process(candidate: Candidate):
    return run_pipeline(candidate)