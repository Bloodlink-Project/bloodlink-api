"""update blood request model

Revision ID: 89f598930d62
Revises: 32b96e8d5bda
Create Date: 2025-03-13 22:02:55.777245

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql
from app.model.enums import BloodRequestStatus


# revision identifiers, used by Alembic.
revision: str = '89f598930d62'
down_revision: Union[str, None] = '32b96e8d5bda'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Step 1: Create the ENUM type for BloodRequestStatus
    op.execute("CREATE TYPE bloodrequeststatus AS ENUM ('pending', 'approved', 'rejected', 'cancelled', 'fulfilled')")

    # Step 2: Alter the 'status' column to use the new ENUM type
    op.alter_column(
        'blood_request_groups',
        'status',
        existing_type=sa.String(length=50),
        type_=sa.Enum('pending', 'approved', 'rejected', 'cancelled', 'fulfilled', name='bloodrequeststatus'),
        server_default='pending',
        postgresql_using='status::bloodrequeststatus'
    )

    # Step 3: Add the new 'notes' column
    op.add_column(
        'blood_request_groups',
        sa.Column('notes', sa.String(length=500), nullable=True)
    )

def downgrade():
    # Step 1: Drop the 'notes' column
    op.drop_column('blood_request_groups', 'notes')

    # Step 2: Alter the 'status' column back to VARCHAR(50)
    op.alter_column(
        'blood_request_groups',
        'status',
        existing_type=sa.Enum('pending', 'approved', 'rejected', 'cancelled', 'fulfilled', name='bloodrequeststatus'),
        type_=sa.String(length=50),
        server_default='pending',
        postgresql_using='status::text'
    )

    # Step 3: Drop the ENUM type
    op.execute("DROP TYPE bloodrequeststatus")