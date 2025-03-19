"""make user id uuid

Revision ID: 95d459f65003
Revises: fbad7ffd8e31
Create Date: 2025-03-19 00:26:50.245582

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "95d459f65003"
down_revision: Union[str, None] = "fbad7ffd8e31"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "user",
        sa.Column(
            "new_id",
            sa.UUID(),
            nullable=False,
            server_default=sa.text("gen_random_uuid()"),
        ),
    )
    op.execute('UPDATE "user" SET new_id = gen_random_uuid()')
    # op.drop_constraint("users_pkey", "user", type_="primary")
    op.drop_column("user", "id")
    op.alter_column("user", "new_id", new_column_name="id")
    op.create_primary_key("users_pkey", "user", ["id"])


def downgrade() -> None:
    op.add_column(
        "user", sa.Column("old_id", sa.Integer(), nullable=False, autoincrement=True)
    )
    op.execute(
        """
        CREATE SEQUENCE users_old_id_seq;
        ALTER TABLE "user" ALTER COLUMN old_id SET DEFAULT nextval('users_old_id_seq');
        UPDATE "user" SET old_id = nextval('users_old_id_seq');
        """
    )
    # op.drop_constraint("users_pkey", "user", type_="primary")
    op.drop_column("user", "id")
    op.alter_column("user", "old_id", new_column_name="id")
    op.create_primary_key("users_pkey", "user", ["id"])
