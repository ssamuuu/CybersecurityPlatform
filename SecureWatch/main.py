from fastapi import FastAPI
from pydantic import BaseModel
from contextlib import asynccontextmanager

from SecureWatch.database import create_table, save_analysis, get_analyses
from SecureWatch.log_analyzer import analyze_logs

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_table()
    yield

app = FastAPI(
    title="SecureWatch API",
    description="Cybersecurity Analysis Platform",
    version="1.0.0",
    lifespan=lifespan
)

class LogRequest(BaseModel):
    log_data: str


@app.get("/")
def home():
    return {
        "message": "SecureWatch API is running",
        "status": "online"
    }


@app.get("/analyses")
def get_analysis_history():

    analyses = get_analyses()

    return {
        "total_analyses": len(analyses),
        "analyses": analyses
    }

@app.post("/analyze")
def analyze(request: LogRequest):

    results = analyze_logs(request.log_data)

    save_analysis(
        results["failedLogins"],
        results["successfulLogins"],
        results["totalLogins"]
    )

    return {
        "failedLogins": results["failedLogins"],
        "successfulLogins": results["successfulLogins"],
        "totalLogins": results["totalLogins"],
        "failedIP": results["failedIP"],
        "bruteForceIPs": list(results["bruteForceIPs"])
    }
