"""Allow NULL for license_document and location in hospitals

Revision ID: 234d034d82ee
Revises: 4fce78b6c62c
Create Date: 2025-03-03 22:27:18.685635

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '234d034d82ee'
down_revision: Union[str, None] = '4fce78b6c62c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column('hospitals', 'license_document',
                    existing_type=sa.String(length=500),
                    nullable=True)

    op.alter_column('hospitals', 'location',
                    existing_type=sa.String(length=255),
                    nullable=True)
def downgrade() -> None:
    op.alter_column('hospitals', 'license_document',
                        existing_type=sa.String(length=500),
                    nullable=False)
    op.alter_column('hospitals', 'location',
                    existing_type=sa.String(length=255),
                nullable=False)