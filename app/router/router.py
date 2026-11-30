from app.router.v1 import search
from fastapi import APIRouter

api_router = APIRouter()

api_router.include_router(
    search.router,
    prefix="/search",
    tags=["Search"]
)