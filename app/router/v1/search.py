from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def search_products():
    return "products"

@router.get("/autocomplete")
async def autocomplete_products():
    return "autocomplete"