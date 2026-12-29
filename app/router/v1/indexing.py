from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
import typesense
from typesense.exceptions import ObjectAlreadyExists, ObjectNotFound

from app.dependencies import get_db, get_typesense
from app.services.database_service import get_products_batch
from app.services.typesense_service import index_products
from app.types import BulkProductIndexingResponse
from app.infrastructure.typsense.collections import schema

router = APIRouter()


@router.post(
    "/bulk",
    response_model=BulkProductIndexingResponse,
    status_code=status.HTTP_200_OK,
)
async def bulk_index_products(
    typesense_client: typesense.AsyncClient = Depends(get_typesense),
    db: AsyncSession = Depends(get_db),
) -> BulkProductIndexingResponse:
    total_indexed = 0
    batch_size = 500
    last_id: str | None = None

    while True:
        batch = await get_products_batch(db, after_id=last_id, limit=batch_size)
        if not batch:
            break
        total_indexed += await index_products(typesense_client, batch)
        last_id = batch[-1].id

    return BulkProductIndexingResponse(indexed=total_indexed)


@router.post(
    "/schema",
    status_code=status.HTTP_200_OK,
    response_model=dict,
)
async def create_typesense_schema(
    typesense_client: typesense.AsyncClient = Depends(get_typesense),
) -> dict:

    collection_name = schema["name"]
   
    # if schema already present, return the existing schema
    try:
        return await typesense_client.collections[collection_name].retrieve()
    except ObjectNotFound:
        try:
            return await typesense_client.collections.create(schema)
        except ObjectAlreadyExists:
            return await typesense_client.collections[collection_name].retrieve()

        