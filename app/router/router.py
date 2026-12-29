from app.router.v1 import categories, indexing, products, search
from fastapi import APIRouter

api_router = APIRouter()

api_router.include_router(
    search.router,
    prefix="/search",
    tags=["Search"]
)

api_router.include_router(
    products.router,
    prefix="/products",
    tags=["Products"]
)

api_router.include_router(
    categories.router,
    prefix="/categories",
    tags=["Categories"]
)

api_router.include_router(
    indexing.router,
    prefix="/indexing",
    tags=["Indexing"]
)
