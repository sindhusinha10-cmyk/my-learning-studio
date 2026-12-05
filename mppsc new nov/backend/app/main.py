"""FastAPI application bootstrap for Step0 backend."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import step0_router

app = FastAPI(
    title="MPPSC Step0 Backend",
    version="0.1.0",
    description="PDF-to-Markdown deterministic conversion backend",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(step0_router, prefix="/api/v1/step0")


@app.get("/health")
async def health():
    return {"status": "ok"}
