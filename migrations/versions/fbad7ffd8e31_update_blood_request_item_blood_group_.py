"""update_blood_request_item_blood_group_enum

Revision ID: fbad7ffd8e31
Revises: 89f598930d62
Create Date: 2025-03-17 23:50:30.115677

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql
from app.model.enums import BloodGroup


# revision identifiers, used by Alembic.
revision: str = 'fbad7ffd8e31'
down_revision: Union[str, None] = '89f598930d62'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Step 1: Drop the existing enum type (if it exists)
    op.execute("DROP TYPE IF EXISTS bloodgroup CASCADE;")

    # Step 2: Create the new enum type with the correct values
    blood_group_enum = postgresql.ENUM(
        BloodGroup, 
        name="bloodgroup", 
        values_callable=lambda x: [e.value for e in x]  # Use enum values (e.g., 'A+')
    )
    blood_group_enum.create(op.get_bind())

    # Step 3: Add the `blood_group` column if it doesn't exist
    op.add_column(
        "blood_request_items",
        sa.Column("blood_group", blood_group_enum, nullable=False)
    )

    # Step 4: Alter the `blood_group` column to use the new enum type
    op.alter_column(
        "blood_request_items",
        "blood_group",
        type_=blood_group_enum,
        postgresql_using="blood_group::bloodgroup",
    )


def downgrade() -> None:
    # Step 1: Drop the new enum type
    op.execute("DROP TYPE IF EXISTS bloodgroup CASCADE;")

    # Step 2: Recreate the old enum type (if needed)
    # If you had a previous enum type, recreate it here
    # Example:
    # old_blood_group_enum = postgresql.ENUM(
    #     "A_POSITIVE", "B_POSITIVE", "A_NEGATIVE", "B_NEGATIVE",
    #     name="bloodgroup"
    # )
    # old_blood_group_enum.create(op.get_bind())

    # Step 3: Alter the `blood_group` column to use the old enum type
    # Example:
    # op.alter_column(
    #     "blood_request_items",
    #     "blood_group",
    #     type_=old_blood_group_enum,
    #     postgresql_using="blood_group::bloodgroup",
    # )
