"""Make Donation Status Enum

Revision ID: ab1b43aa697f
Revises: ba42467462e6
Create Date: 2025-04-10 03:24:37.351872

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ab1b43aa697f'
down_revision: Union[str, None] = 'ba42467462e6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create the enum type first
    donation_status_enum = sa.Enum(
        'stored', 'tested', 'quarantined', 'reserved', 
        'transferred', 'used', 'expired', 
        name='donationstatus'
    )
    donation_status_enum.create(op.get_bind())
    
    # Then add the column
    op.add_column('donations', 
        sa.Column('status', donation_status_enum, nullable=True)
    )

def downgrade() -> None:
    # First drop the column
    op.drop_column('donations', 'status')
    # Then drop the enum type
    sa.Enum(name='donationstatus').drop(op.get_bind())