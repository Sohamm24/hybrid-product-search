import hashlib
from typing import Any
from app.models.product import Product
from app.services.business_service import compute_popularity_score

def generate_id(row):
    key = "|".join(str(row[c]).strip().lower() for c in ("name", "quantity", "sub_category"))
    return hashlib.sha1(key.encode()).hexdigest()

def product_to_typesense_doc(product: Product) -> dict[str, Any]:
    """Map a Product ORM row to a Typesense document matching collections.schema."""
    doc: dict[str, Any] = {
        "id": product.id,
        "name": product.name,
        "category": product.category,
        "sub_category": product.sub_category,
        "category_id": product.category_id,
        "sub_category_id": product.sub_category_id,
        "price": float(product.price),
        "review": int(product.review or 0),
        "popularity_score": compute_popularity_score(product),
    }

    if product.ratings is not None:
        doc["ratings"] = float(product.ratings)
    if product.image is not None:
        doc["image"] = product.image
    if product.original_price is not None:
        doc["original_price"] = float(product.original_price)
    if product.quantity is not None:
        doc["quantity"] = product.quantity

    return doc