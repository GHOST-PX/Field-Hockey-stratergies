from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import data, surface

app = FastAPI(title="Field Hockey Predictive Strategies")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(data.router, prefix="/api/v1/data", tags=["data"])
app.include_router(surface.router, prefix="/api/v1/surface", tags=["surface"])

@app.get("/")
async def root():
    return {"message": "Field Hockey Predictive Strategies API"}
