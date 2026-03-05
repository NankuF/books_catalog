from fastapi import FastAPI

from app.api.v1 import api_v1_router

app = FastAPI()

app.include_router(api_v1_router, prefix="/api/v1", tags=["api_v1"])


@app.get("/")
async def root():
    return {"message": "test"}
