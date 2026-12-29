from sqlalchemy import func, select, tuple_
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.category import Category
from app.models.product import Product
from app.models.subcategory import SubCategory
from app.types import ProductCreate


async def upsert_categories(
    db: AsyncSession,
    category_names: set[str],
) -> dict[str, int]:
    """Insert missing categories (skip existing by name) and return {name: id}."""
    names = sorted({name.strip() for name in category_names if name and name.strip()})
    if not names:
        return {}

    stmt = (
        pg_insert(Category)
        .values([{"name": name} for name in names])
        .on_conflict_do_nothing(index_elements=[Category.name])
    )
    await db.execute(stmt)

    result = await db.execute(
        select(Category.id, Category.name).where(Category.name.in_(names))
    )
    return {name: cat_id for cat_id, name in result.all()}


async def upsert_subcategories(
    db: AsyncSession,
    subcategory_pairs: set[tuple[str, int]],
) -> dict[tuple[str, int], int]:
    """Insert missing subcategories (skip existing by (name, category_id)) and return {(name, category_id): id}."""
    pairs = sorted(
        {(name.strip(), cat_id) for name, cat_id in subcategory_pairs if name and name.strip()}
    )
    if not pairs:
        return {}

    stmt = (
        pg_insert(SubCategory)
        .values([{"name": name, "category_id": cat_id} for name, cat_id in pairs])
        .on_conflict_do_nothing(constraint="uq_subcategory_name_category")
    )
    await db.execute(stmt)

    result = await db.execute(
        select(SubCategory.id, SubCategory.name, SubCategory.category_id).where(
            tuple_(SubCategory.name, SubCategory.category_id).in_(pairs)
        )
    )
    return {(name, cat_id): sub_id for sub_id, name, cat_id in result.all()}


async def upsert_products(
    db: AsyncSession,
    products: list[ProductCreate],
) -> int:
    """Upsert categories, subcategories, and products in a single transaction."""
    if not products:
        return 0

    try:
        category_map = await upsert_categories(
            db, {p.category for p in products}
        )
        subcategory_map = await upsert_subcategories(
            db,
            {(p.sub_category, category_map[p.category.strip()]) for p in products},
        )

        rows = []
        for p in products:
            cat_name = p.category.strip()
            sub_name = p.sub_category.strip()
            cat_id = category_map[cat_name]
            sub_id = subcategory_map[(sub_name, cat_id)]

            rows.append(
                {
                    "id": p.id,
                    "name": p.name,
                    "image": p.image,
                    "original_price": p.original_price,
                    "price": p.price,
                    "review": p.review,
                    "category_id": cat_id,
                    "category": cat_name,
                    "ratings": p.ratings,
                    "quantity": p.quantity,
                    "sub_category_id": sub_id,
                    "sub_category": sub_name,
                }
            )

        insert_stmt = pg_insert(Product).values(rows)
        upsert_stmt = insert_stmt.on_conflict_do_update(
            index_elements=[Product.id],
            set_={
                "name": insert_stmt.excluded.name,
                "image": insert_stmt.excluded.image,
                "original_price": insert_stmt.excluded.original_price,
                "price": insert_stmt.excluded.price,
                "review": insert_stmt.excluded.review,
                "category_id": insert_stmt.excluded.category_id,
                "category": insert_stmt.excluded.category,
                "ratings": insert_stmt.excluded.ratings,
                "quantity": insert_stmt.excluded.quantity,
                "sub_category_id": insert_stmt.excluded.sub_category_id,
                "sub_category": insert_stmt.excluded.sub_category,
            },
        )
        await db.execute(upsert_stmt)
        await db.commit()
        return len(rows)
    except Exception:
        await db.rollback()
        raise


async def get_popular_categories(
    db: AsyncSession,
    limit: int = 16,
) -> list[Category]:
    """Fetch the most popular categories ordered by product count and total reviews."""
    stmt = (
        select(Category)
        .join(Product, Product.category_id == Category.id)
        .group_by(Category.id)
        .order_by(
            func.count(Product.id).desc(),
            func.coalesce(func.sum(Product.review), 0).desc(),
        )
        .limit(limit)
    )
    result = await db.execute(stmt)
    return list(result.scalars().all())


async def get_products_batch(
    db: AsyncSession,
    after_id: str | None = None,
    limit: int = 500,
) -> list[Product]:
    """Fetch a batch of products ordered by id using keyset pagination."""
    stmt = select(Product).order_by(Product.id).limit(limit)
    if after_id is not None:
        stmt = stmt.where(Product.id > after_id)

    result = await db.execute(stmt)
    return list(result.scalars().all())
  
