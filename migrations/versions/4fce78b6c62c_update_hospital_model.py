"""update hospital model

Revision ID: 4fce78b6c62c
Revises: d6ffbef145bc
Create Date: 2025-03-01 19:06:40.248470

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4fce78b6c62c'
down_revision: Union[str, None] = 'd6ffbef145bc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Drop the address column from the hospitals table
    op.drop_column('hospitals', 'address')

def downgrade() -> None:
    # Add the address column back if rolling back
    op.add_column('hospitals', sa.Column('address', sa.String(length=255), nullable=True))