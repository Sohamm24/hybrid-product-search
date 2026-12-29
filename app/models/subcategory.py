from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.product import Base

if TYPE_CHECKING:
    from app.models.category import Category


class SubCategory(Base):
    """SQLAlchemy ORM model for product sub-categories."""

    __tablename__ = "sub_categories"
    __table_args__ = (
        UniqueConstraint("name", "category_id", name="uq_subcategory_name_category"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    category: Mapped["Category"] = relationship(back_populates="sub_categories")
