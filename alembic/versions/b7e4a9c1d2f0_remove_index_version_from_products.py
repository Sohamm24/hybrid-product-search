"""remove index_version from products

Revision ID: b7e4a9c1d2f0
Revises: a3f8c2e1b4d9
Create Date: 2026-12-29 11:53:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b7e4a9c1d2f0'
down_revision: Union[str, Sequence[str], None] = 'a3f8c2e1b4d9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.drop_column('products', 'index_version')


def downgrade() -> None:
    """Downgrade schema."""
    op.add_column(
        'products',
        sa.Column('index_version', sa.Integer(), server_default='0', nullable=False),
    )
