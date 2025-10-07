from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any

from ..services import predictive_service, data_service

router = APIRouter()


class PredictRequest(BaseModel):
    # Optional override; if not provided, use latest environmental record.
    environmental: Dict[str, Any] | None = None


@router.post("/strategy")
async def predict_strategy(payload: PredictRequest):
    env = payload.environmental or data_service.get_latest()
    if env is None:
        return {"status": "error", "message": "no environmental data available"}
    # call predictive service which may use a model or heuristics
    strategy = predictive_service.predict(env)
    return {"status": "ok", "strategy": strategy}
