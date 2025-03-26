"""seed super admin

Revision ID: fb88b27656d8
Revises: a9dac0bc6150
Create Date: 2025-03-26 22:27:27.236368

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy import text

from app.core.security import get_password_hash


# revision identifiers, used by Alembic.
revision: str = 'fb88b27656d8'
down_revision: Union[str, None] = 'a9dac0bc6150'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

HASHED_PASSWORD = get_password_hash("Pass@123")


def upgrade():
    # Create superadmin role
    op.execute(text("""
        INSERT INTO bloodbank_roles (name, permissions)
        VALUES ('superadmin', '{"*": ["create", "read", "update", "delete"]}')
    """))
    
    # Create superadmin user
    op.execute(text(f"""
        INSERT INTO bloodbank_users (
            email, password, user_token, is_active, is_superuser,
            first_name, last_name, role_id
        ) VALUES (
            'superadmin@bloodbank.com',
            '{HASHED_PASSWORD}',
            'superadmin_token',
            true,
            true,
            'Super',
            'Admin',
            (SELECT id FROM bloodbank_roles WHERE name = 'superadmin')
        )
    """))

def downgrade():
    # Remove both
    op.execute(text("DELETE FROM bloodbank_users WHERE email = 'superadmin@bloodbank.com'"))
    op.execute(text("DELETE FROM bloodbank_roles WHERE name = 'superadmin'"))