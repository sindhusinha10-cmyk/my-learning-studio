"""Step0 API router."""

from fastapi import APIRouter

from app.api.step0 import router as step0_router

__all__ = ["step0_router"]
