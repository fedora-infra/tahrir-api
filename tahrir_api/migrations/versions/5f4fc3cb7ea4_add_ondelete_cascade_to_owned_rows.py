"""add ondelete cascade to owned rows

Revision ID: 5f4fc3cb7ea4
Revises: 034fa28d186e
Create Date: 2026-12-14 09:29:03.066317
"""

from collections import defaultdict

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "5f4fc3cb7ea4"
down_revision = "034fa28d186e"
branch_labels = None
depends_on = None

# Keep in sync with sqlalchemy_helpers.NAMING_CONVENTION. It lets batch mode
# name unnamed constraints (as SQLite often reports them) before dropping them.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

# (table, column, parent table)
OWNED_FOREIGN_KEYS = [
    ("authorizations", "badge_id", "badges"),
    ("invitations", "badge_id", "badges"),
    ("milestone", "badge_id", "badges"),
    ("current_values", "badge_id", "badges"),
    ("authorizations", "person_id", "persons"),
    ("assertions", "person_id", "persons"),
    ("invitations", "created_by", "persons"),
    ("current_values", "person_id", "persons"),
]


def _find_foreign_key(foreign_keys, table, column, parent):
    for foreign_key in foreign_keys:
        if foreign_key["constrained_columns"] == [column] and (
            foreign_key["referred_table"] == parent
        ):
            return foreign_key
    raise RuntimeError(f"No foreign key found for {table}.{column} -> {parent}.id")


def _alter_foreign_keys(ondelete):
    targets_by_table = defaultdict(list)
    for table, column, parent in OWNED_FOREIGN_KEYS:
        targets_by_table[table].append((column, parent))

    for table, targets in targets_by_table.items():
        foreign_keys = sa.inspect(op.get_bind()).get_foreign_keys(table)
        alterations = []
        for column, parent in targets:
            foreign_key = _find_foreign_key(foreign_keys, table, column, parent)
            current_ondelete = (foreign_key.get("options") or {}).get("ondelete")
            if ondelete and (current_ondelete or "").upper() == "CASCADE":
                # Fresh databases are created from the model and are already correct.
                continue
            if not ondelete and (current_ondelete or "").upper() != "CASCADE":
                continue
            name = foreign_key.get("name") or f"fk_{table}_{column}_{parent}"
            alterations.append((name, column, parent))

        if not alterations:
            continue

        with op.batch_alter_table(
            table, schema=None, naming_convention=NAMING_CONVENTION
        ) as batch_op:
            for name, column, parent in alterations:
                batch_op.drop_constraint(name, type_="foreignkey")
                if ondelete:
                    batch_op.create_foreign_key(name, parent, [column], ["id"], ondelete=ondelete)
                else:
                    batch_op.create_foreign_key(name, parent, [column], ["id"])


def upgrade():
    _alter_foreign_keys("CASCADE")


def downgrade():
    _alter_foreign_keys(None)
