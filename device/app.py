from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Simulated Edge Device")

VERSION = "1.0.0"
CONFIG = {
    "sampling_interval_ms": 1000,
    "mode": "normal",
}


class DeviceConfig(BaseModel):
    sampling_interval_ms: int
    mode: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {"version": VERSION}


@app.get("/config")
def get_config():
    return CONFIG


@app.post("/config")
def update_config(config: DeviceConfig):
    if config.sampling_interval_ms <= 0:
        raise HTTPException(status_code=400, detail="sampling_interval_ms must be positive")

    CONFIG.update(config.model_dump())
    return CONFIG
