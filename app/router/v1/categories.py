from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db
from app.services.database_service import get_popular_categories
from app.types import CategoryRead

router = APIRouter()


@router.get("/", response_model=list[CategoryRead])
async def list_popular_categories(
    limit: int = Query(default=16, ge=1, le=50),
    db: AsyncSession = Depends(get_db),
) -> list[CategoryRead]:
    """Return the most popular categories ordered by product count and reviews."""
    categories = await get_popular_categories(db, limit=limit)
    return [CategoryRead.model_validate(c) for c in categories]
