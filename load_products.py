# load excel products into database
import asyncio
from concurrent.futures import ThreadPoolExecutor
import httpx
import pandas as pd
from app.config.logging import logging
from app.utils.helper import generate_id
from app.utils.validator import validate_image

logger = logging.getLogger(__name__)

EXCEL_PATH = "products dataset.xlsx"
SERVER_URL = "http://localhost:8000" 

# Load products dataset into a DataFrame using calamine for faster, low memory Excel parsing
try:
    df = pd.read_excel(EXCEL_PATH,
                       usecols=["Image", "Name", "Original Price", "Price", "Review", "Category", "Ratings", "Quantity", "Sub-Category"],
                       engine="calamine")
except FileNotFoundError:
    logger.error(f"Excel file not found at: {EXCEL_PATH}")
    raise
except ValueError as e:
    logger.error(f"Schema mismatch in Excel file: {e}")
    raise
except Exception as e:
    logger.exception(f"Unexpected error reading Excel file: {e}")
    raise

# only original price has null values ( df.isna().sum() )

# Renaming columns 
df.rename(columns={
    "Image": "image",
    "Name": "name",
    "Original Price": "original_price",
    "Price": "price",
    "Review": "review",
    "Category": "category",
    "Ratings": "ratings",
    "Quantity": "quantity",
    "Sub-Category": "sub_category"
}, inplace=True)


# local vectorized operations for data cleaning and transformation

# original_price: coerce non-numeric to NaN, set <= 0 to None (null)
df["original_price"] = pd.to_numeric(df["original_price"], errors="coerce")
df["original_price"] = df["original_price"].where(df["original_price"] > 0, None)

# price: coerce non-numeric to NaN, drop rows where price is missing or <= 0
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df = df[df["price"] > 0].copy()

# ratings: coerce non-numeric to NaN, set values outside [0, 5] to None (null)
df["ratings"] = pd.to_numeric(df["ratings"], errors="coerce")
df["ratings"] = df["ratings"].where(df["ratings"].between(0, 5), None)

# Construct deterministic ID for each product record
df["id"] = df.apply(generate_id, axis=1)
before = len(df)
df = df.drop_duplicates("id", keep="last").copy()
logger.info("Removed %d duplicate rows", before - len(df))


# Concurrent Network Validation of Image URLs
with ThreadPoolExecutor(max_workers=20) as executor:
    df["image"] = df["image"].where(
        list(executor.map(validate_image, df["image"])),
        None
    )



async def upload_chunk(client, chunk, semaphore, attempts=4):
    async with semaphore:
        for attempt in range(1, attempts + 1):
            try:
                response = await client.post("/api/products/bulk", json=chunk)
                if response.is_success:  # any 2xx, not only 200
                    logger.info("Uploaded chunk of size %d", len(chunk))
                    return None
                error = f"{response.status_code}: {response.text[:200]}"
                retry = response.status_code == 429 or response.status_code >= 500
            except httpx.TransportError as e:  # timeout, connection error
                error, retry = repr(e), True

            if not retry or attempt == attempts:
                break
            await asyncio.sleep(2 ** attempt)

        logger.error("Failed to upload chunk: %s", error)
        return {"chunk": chunk, "error": error}


async def upload(df, size=500, concurrency=5):
    clean = df.astype(object).where(df.notna(), None)
    records = clean.to_dict(orient="records")
    semaphore = asyncio.Semaphore(concurrency)

    async with httpx.AsyncClient(base_url=SERVER_URL, timeout=30) as client:
        results = await asyncio.gather(*(
            upload_chunk(client, records[i:i + size], semaphore)
            for i in range(0, len(records), size)
        ))

    return [r for r in results if r] 


def main():
    failed = asyncio.run(upload(df))

    failed_rows = [
        {"id": p["id"], "name": p["name"], "error": f["error"]}
        for f in failed
        for p in f["chunk"]
    ]
    # written on every run, so an old file is never mistaken for a new one
    pd.DataFrame(failed_rows, columns=["id", "name", "error"]).to_csv("failed_ids.csv", index=False)

    if failed:
        raise SystemExit(f"{len(failed)} chunks failed, see failed_ids.csv")

    
if __name__ == "__main__":
    main()