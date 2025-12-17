from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

app = FastAPI(title="ai-log-insight API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class LogEntry(BaseModel):
    timestamp: Optional[datetime] = None
    level: str = "INFO"
    service: str = "unknown"
    message: str
    context: Optional[dict] = None

@app.get("/health")
def health():
    return {"status": "ok", "service": "api", "version": "0.1.0"}

@app.post("/logs")
def ingest_log(entry: LogEntry):
    print(f"[{entry.timestamp or datetime.utcnow()}] {entry.level} - {entry.service}: {entry.message} | ctx={entry.context}")
    return {"status": "ingested"}
