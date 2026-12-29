import json
import logging

import typesense

from app.models.product import Product
from app.utils.helper import product_to_typesense_doc

logger = logging.getLogger(__name__)


async def index_products(
    client: typesense.AsyncClient,
    products: list[Product],
    collection_name: str = "products",
) -> int:
    """Upsert a batch of products into Typesense and return the count of succeeded docs."""
    if not products:
        return 0

    # convert Product rows to Typesense documents
    docs = [product_to_typesense_doc(product) for product in products]

    # upsert documents into Typesense using the import API (batch upsert)
    raw_results = await client.collections[collection_name].documents.import_(
        docs,
        {"action": "upsert", "batch_size": 100},
    )

    # parse the raw results and count succeeded documents
    if isinstance(raw_results, str):
        results = [json.loads(line) for line in raw_results.splitlines() if line.strip()]
    else:
        results = list(raw_results)

    succeeded = 0
    for item in results:
        if item.get("success"):
            succeeded += 1
        else:
            logger.warning("Typesense import failed for document: %s", item)

    return succeeded
