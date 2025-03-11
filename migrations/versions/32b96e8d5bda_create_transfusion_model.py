"""create transfusion model

Revision ID: 32b96e8d5bda
Revises: 234d034d82ee
Create Date: 2025-03-04 23:37:15.985601

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

from app.model.enums import BloodGroup


# revision identifiers, used by Alembic.
revision: str = '32b96e8d5bda'
down_revision: Union[str, None] = '234d034d82ee'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.alter_column(
        "blood_request_items",
        "blood_group",
        existing_type=sa.String(length=3),
        type_=sa.Enum(BloodGroup, name="bloodgroup"),
        postgresql_using="blood_group::bloodgroup",
        existing_nullable=False,
    )

def downgrade():
    op.alter_column(
        "blood_request_items",
        "blood_group",
        existing_type=sa.Enum(BloodGroup, name="bloodgroup"),
        type_=sa.String(length=3),
        existing_nullable=False,
        postgresql_using="blood_group::text"
    )
