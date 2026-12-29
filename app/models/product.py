from typing import TYPE_CHECKING, Optional

from sqlalchemy import Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.models.category import Category
    from app.models.subcategory import SubCategory


class Base(DeclarativeBase):
    pass


class Product(Base):

    __tablename__ = "products"

    id: Mapped[str] = mapped_column(String(40), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    image: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    original_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    review: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    category: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    ratings: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    quantity: Mapped[str] = mapped_column(String(100), nullable=False)
    sub_category_id: Mapped[int] = mapped_column(
        ForeignKey("sub_categories.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    sub_category: Mapped[str] = mapped_column(String(120), nullable=False, index=True)

    category_ref: Mapped["Category"] = relationship()
    sub_category_ref: Mapped["SubCategory"] = relationship()
