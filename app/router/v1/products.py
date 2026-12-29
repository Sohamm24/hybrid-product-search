from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db
from app.services.database_service import upsert_products
from app.types import BulkProductUploadResponse, ProductCreate

router = APIRouter()


@router.post(
    "/bulk",
    response_model=BulkProductUploadResponse,
    status_code=status.HTTP_200_OK,
)
async def bulk_upsert_products(
    products: list[ProductCreate],
    db: AsyncSession = Depends(get_db),
) -> BulkProductUploadResponse:
    """Bulk upsert products along with their categories and sub-categories."""
    upserted = await upsert_products(db, products)
    return BulkProductUploadResponse(upserted=upserted)
