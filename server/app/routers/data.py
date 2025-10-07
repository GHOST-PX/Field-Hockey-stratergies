from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict

router = APIRouter()

class EnvironmentalData(BaseModel):
    temperature: float
    humidity: float
    additional: Dict[str, float] | None = None

@router.post("/ingest")
async def ingest_data(payload: EnvironmentalData):
    # This should call a service layer to process and store the data
    return {"status": "received", "data": payload.dict()}
