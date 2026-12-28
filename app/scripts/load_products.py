# load excel products into database
import sys
from pathlib import Path
import pandas as pd
from app.config.logging import logging


PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

logger = logging.getLogger(__name__)
EXCEL_PATH = PROJECT_ROOT / "products dataset.xlsx"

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


