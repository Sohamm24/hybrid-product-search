from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ProductBase(BaseModel):
    id: str = Field(..., min_length=40, max_length=40)
    name: str = Field(..., min_length=1, max_length=255)
    image: Optional[str] = None
    original_price: Optional[float] = Field(default=None, gt=0)
    price: float = Field(..., gt=0)
    review: Optional[int] = Field(default=None, ge=0)
    category_id: Optional[int] = None
    category: str = Field(..., min_length=1, max_length=120)
    ratings: Optional[float] = Field(default=None, ge=0, le=5)
    quantity: str = Field(..., min_length=1, max_length=100)
    sub_category_id: Optional[int] = None
    sub_category: str = Field(..., min_length=1, max_length=120)


class ProductCreate(ProductBase):
    """Schema for incoming product records (e.g. POST /products/bulk)."""


class ProductRead(ProductBase):
    """Schema for returning product records from the API / ORM."""

    category_id: int
    sub_category_id: int
    model_config = ConfigDict(from_attributes=True)


class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    image: Optional[str] = None


class CategoryCreate(CategoryBase):
    """Schema for creating a category."""


class CategoryRead(CategoryBase):
    """Schema for returning a category from the API / ORM."""

    id: int
    model_config = ConfigDict(from_attributes=True)


class SubCategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    category_id: int


class SubCategoryCreate(SubCategoryBase):
    """Schema for creating a sub-category."""


class SubCategoryRead(SubCategoryBase):
    """Schema for returning a sub-category from the API / ORM."""

    id: int
    model_config = ConfigDict(from_attributes=True)


class BulkProductUploadResponse(BaseModel):
    """Response returned after bulk upserting products."""

    upserted: int

class BulkProductIndexingResponse(BaseModel):
    """Response returned after bulk indexing products."""

    indexed: int