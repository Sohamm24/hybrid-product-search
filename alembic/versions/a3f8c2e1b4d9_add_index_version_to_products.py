"""add index_version to products

Revision ID: a3f8c2e1b4d9
Revises: d8c5bd70889a
Create Date: 2026-12-29 11:38:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a3f8c2e1b4d9'
down_revision: Union[str, Sequence[str], None] = 'd8c5bd70889a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        'products',
        sa.Column('index_version', sa.Integer(), server_default='0', nullable=False),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('products', 'index_version')
