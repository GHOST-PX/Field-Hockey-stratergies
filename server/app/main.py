from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import data, surface, predict

app = FastAPI(title="Field Hockey Predictive Strategies")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(data.router, prefix="/api/v1/data", tags=["data"])
app.include_router(surface.router, prefix="/api/v1/surface", tags=["surface"])
app.include_router(predict.router, prefix="/api/v1/predict", tags=["predict"])

@app.get("/")
async def root():
    return {"message": "Field Hockey Predictive Strategies API"}
