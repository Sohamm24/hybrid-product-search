from collections.abc import AsyncGenerator

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession
import typesense

from app.infrastructure.postgress.client import AsyncSessionLocal


def get_typesense(request: Request) -> typesense.AsyncClient:
    return request.app.state.typesense


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session