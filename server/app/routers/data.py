from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict

from ..services import data_service

router = APIRouter()


class EnvironmentalData(BaseModel):
    temperature: float
    humidity: float
    additional: Dict[str, float] | None = None


@router.post("/ingest")
async def ingest_data(payload: EnvironmentalData):
    """Ingest environmental data and store it via the service layer."""
    record = payload.dict()
    data_service.store_record(record)
    return {"status": "received", "data": record}


@router.get("/latest")
async def latest_data():
    """Return the latest ingested environmental record."""
    rec = data_service.get_latest()
    if rec is None:
        return {"status": "empty", "data": None}
    return {"status": "ok", "data": rec}
