from fastapi import FastAPI
from pydantic import BaseModel

from SecureWatch.log_analyzer import analyze_logs

app = FastAPI(
    title="SecureWatch API",
    description="Cybersecurity Analysis Platform",
    version="1.0.0"
)


class LogRequest(BaseModel):
    log_data: str


@app.get("/")
def home():
    return {
        "message": "SecureWatch API is running",
        "status": "online"
    }


@app.post("/analyze")
def analyze(request: LogRequest):

    results = analyze_logs(request.log_data)

    return {
        "failedLogins": results["failedLogins"],
        "successfulLogins": results["successfulLogins"],
        "totalLogins": results["totalLogins"],
        "failedIP": results["failedIP"],
        "bruteForceIPs": list(results["bruteForceIPs"])
    }
