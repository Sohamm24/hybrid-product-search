import math
from typing import Any

from app.models.product import Product


def compute_popularity_score(product: Product) -> float:
    """Compute a ranking score from ratings, review volume, and discount."""
    ratings = float(product.ratings or 0.0)
    reviews = max(0, int(product.review or 0))
    review_score = math.log1p(reviews)

    discount_ratio = 0.0
    if product.original_price and product.original_price > product.price:
        discount_ratio = (product.original_price - product.price) / product.original_price

    return round((ratings * 2.0) + review_score + (discount_ratio * 2.0), 4)


