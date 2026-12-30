"""add owner id to tasks

Revision ID: 18824f3da2a3
Revises: 
Create Date: 2026-12-30 11:58:50.958617

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '18824f3da2a3'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Add owner_id as nullable temporarily
    op.add_column(
        "tasks",
        sa.Column("owner_id", sa.Integer(), nullable=True)
    )

    # 2. Assign existing tasks to Megha (user ID 2)
    op.execute(
        "UPDATE tasks SET owner_id = 2 WHERE owner_id IS NULL"
    )

    # 3. Make owner_id mandatory
    op.alter_column(
        "tasks",
        "owner_id",
        existing_type=sa.Integer(),
        nullable=False
    )

    # 4. Add an index
    op.create_index(
        "ix_tasks_owner_id",
        "tasks",
        ["owner_id"],
        unique=False
    )

    # 5. Add a named foreign key
    op.create_foreign_key(
        "fk_tasks_owner_id_users",
        "tasks",
        "users",
        ["owner_id"],
        ["id"]
    )


def downgrade() -> None:
    op.drop_constraint(
        "fk_tasks_owner_id_users",
        "tasks",
        type_="foreignkey"
    )

    op.drop_index(
        "ix_tasks_owner_id",
        table_name="tasks"
    )

    op.drop_column("tasks", "owner_id")
