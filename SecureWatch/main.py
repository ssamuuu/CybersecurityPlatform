from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from contextlib import asynccontextmanager

from SecureWatch.database import (
    create_table,
    save_analysis,
    get_analyses,
    get_threats
)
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

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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
        results["totalLogins"],
        results["failedIP"],
        results["bruteForceIPs"]
    )

    return {
        "failedLogins": results["failedLogins"],
        "successfulLogins": results["successfulLogins"],
        "totalLogins": results["totalLogins"],
        "failedIP": results["failedIP"],
        "bruteForceIPs": list(results["bruteForceIPs"])
    }

@app.get("/dashboard")
def get_dashboard():

    analyses = get_analyses()

    return {
        "total_analyses": len(analyses),
        "failed_logins": sum(a["failed_logins"] for a in analyses),
        "successful_logins": sum(a["successful_logins"] for a in analyses),
        "total_logins": sum(a["total_logins"] for a in analyses)
    }

@app.get("/threats")
def get_threat_history():
    threats = get_threats()

    return {
        "total_threat_records": len(threats),
        "threats": threats
    }