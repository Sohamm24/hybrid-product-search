from typing import TYPE_CHECKING, Optional

from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.product import Base

if TYPE_CHECKING:
    from app.models.subcategory import SubCategory


class Category(Base):
    """SQLAlchemy ORM model for product categories."""

    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    image: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    sub_categories: Mapped[list["SubCategory"]] = relationship(
        back_populates="category",
        cascade="all, delete-orphan",
    )
