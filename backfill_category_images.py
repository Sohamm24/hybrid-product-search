"""Backfill missing Category.image values from top-rated products in each category."""

import asyncio

from sqlalchemy import select, update

from app.config.logging import logging
from app.infrastructure.postgress.client import AsyncSessionLocal, close_db
from app.models.category import Category
from app.models.product import Product
import app.models.subcategory  # noqa: F401

logger = logging.getLogger(__name__)


async def backfill_category_images() -> int:
    """Populate Category.image where NULL using a product image from that category."""
    product_image_subq = (
        select(Product.image)
        .where(Product.category_id == Category.id, Product.image.is_not(None))
        .order_by(
            Product.ratings.desc().nulls_last(),
            Product.review.desc().nulls_last(),
        )
        .limit(1)
        .scalar_subquery()
    )

    stmt = (
        update(Category)
        .where(Category.image.is_(None))
        .values(image=product_image_subq)
        .returning(Category.id, Category.name, Category.image)
    )

    async with AsyncSessionLocal() as session:
        result = await session.execute(stmt)
        updated = result.all()
        await session.commit()

    populated = sum(1 for _, _, img in updated if img is not None)
    logger.info("Updated %d of %d categories without images", populated, len(updated))
    return populated


async def main() -> None:
    try:
        await backfill_category_images()
    finally:
        await close_db()


if __name__ == "__main__":
    asyncio.run(main())
