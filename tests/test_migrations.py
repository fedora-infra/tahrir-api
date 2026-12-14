from pathlib import Path

import pytest
import sqlalchemy as sa
from alembic import command
from alembic.config import Config
from sqlalchemy_helpers import Base

from tahrir_api import model

PARENT_REVISION = "034fa28d186e"

NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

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

CASCADING_FOREIGN_KEYS = [
    *OWNED_FOREIGN_KEYS,
    ("assertions", "badge_id", "badges"),
]

EXPECTED_INDEXES = {
    "authorizations": [["badge_id"], ["person_id"]],
    "invitations": [["badge_id"], ["created_by"]],
    "milestone": [["badge_id"], ["series_id"]],
    "assertions": [["badge_id"], ["person_id"]],
}

LEGACY_CONSTRAINT_NAMES = {
    ("authorizations", "badge_id"): "authorizations_badge_id_fkey",
    ("invitations", "badge_id"): "invitations_badge_id_fkey",
    ("milestone", "badge_id"): "milestone_badge_id_fkey",
    ("milestone", "series_id"): "milestone_series_id_fkey",
    ("current_values", "badge_id"): "fk_current_values_badge_id_badges",
    ("authorizations", "person_id"): "authorizations_person_id_fkey",
    ("assertions", "badge_id"): "assertions_badge_id_fkey",
    ("assertions", "person_id"): "assertions_person_id_fkey",
    ("invitations", "created_by"): "invitations_created_by_fkey",
    ("current_values", "person_id"): "fk_current_values_person_id_persons",
}


def _alembic_config(uri):
    migrations = Path(model.__file__).parent / "migrations"
    config = Config()
    config.set_main_option("script_location", migrations.as_posix())
    config.set_main_option("sqlalchemy.url", uri)
    return config


def _create_current_schema(uri):
    """A schema created by current code: naming convention + ON DELETE CASCADE."""
    engine = sa.create_engine(uri)
    Base.metadata.create_all(engine)
    engine.dispose()


def _create_child_schema(uri, *, naming_convention=None, legacy_names=None):
    """A pre-fix schema: no ON DELETE CASCADE on the owned foreign keys."""
    metadata = sa.MetaData(naming_convention=naming_convention)

    sa.Table("badges", metadata, sa.Column("id", sa.Unicode(128), primary_key=True))
    sa.Table("persons", metadata, sa.Column("id", sa.Integer, primary_key=True))
    sa.Table("series", metadata, sa.Column("id", sa.Unicode(128), primary_key=True))

    def constraint(table, column, parent, ondelete=None):
        kwargs = {}
        if legacy_names is not None:
            kwargs["name"] = legacy_names[(table, column)]
        if ondelete:
            kwargs["ondelete"] = ondelete
        return sa.ForeignKeyConstraint([column], [f"{parent}.id"], **kwargs)

    sa.Table(
        "authorizations",
        metadata,
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("badge_id", sa.Unicode(128), nullable=False, index=True),
        sa.Column("person_id", sa.Integer, nullable=False, index=True),
        constraint("authorizations", "badge_id", "badges"),
        constraint("authorizations", "person_id", "persons"),
    )
    sa.Table(
        "invitations",
        metadata,
        sa.Column("id", sa.Unicode(32), primary_key=True),
        sa.Column("badge_id", sa.Unicode(128), nullable=False, index=True),
        sa.Column("created_by", sa.Integer, nullable=False, index=True),
        constraint("invitations", "badge_id", "badges"),
        constraint("invitations", "created_by", "persons"),
    )
    unique_name = (
        "milestone_position_badge_id_series_id_key"
        if legacy_names is not None
        else "uq_milestone_position"
    )
    sa.Table(
        "milestone",
        metadata,
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("position", sa.Integer),
        sa.Column("badge_id", sa.Unicode(128), nullable=False, index=True),
        sa.Column("series_id", sa.Unicode(128), nullable=False, index=True),
        sa.UniqueConstraint("position", "badge_id", "series_id", name=unique_name),
        constraint("milestone", "badge_id", "badges"),
        constraint("milestone", "series_id", "series"),
    )
    sa.Table(
        "current_values",
        metadata,
        sa.Column("badge_id", sa.Unicode(128), primary_key=True),
        sa.Column("person_id", sa.Integer, primary_key=True),
        sa.Column("value", sa.Integer, nullable=False),
        sa.Column("last_update", sa.DateTime, nullable=False),
        constraint("current_values", "badge_id", "badges"),
        constraint("current_values", "person_id", "persons"),
    )
    sa.Table(
        "assertions",
        metadata,
        sa.Column("id", sa.Unicode(128), primary_key=True),
        sa.Column("badge_id", sa.Unicode(128), nullable=False, index=True),
        sa.Column("person_id", sa.Integer, nullable=False, index=True),
        constraint("assertions", "badge_id", "badges", ondelete="CASCADE"),
        constraint("assertions", "person_id", "persons"),
    )

    engine = sa.create_engine(uri)
    metadata.create_all(engine)
    engine.dispose()


def _create_legacy_schema(uri):
    _create_child_schema(uri, legacy_names=LEGACY_CONSTRAINT_NAMES)


def _create_naming_convention_schema(uri):
    _create_child_schema(uri, naming_convention=NAMING_CONVENTION)


def _assert_fks_ondelete(uri, foreign_keys, expected):
    engine = sa.create_engine(uri)
    try:
        inspector = sa.inspect(engine)
        for table, column, parent in foreign_keys:
            matching = [
                fk
                for fk in inspector.get_foreign_keys(table)
                if fk["constrained_columns"] == [column] and fk["referred_table"] == parent
            ]
            assert len(matching) == 1, f"{table}.{column}: {matching}"
            assert (matching[0].get("options") or {}).get("ondelete") == expected
    finally:
        engine.dispose()


def _assert_indexes_and_unique_constraints(uri):
    engine = sa.create_engine(uri)
    try:
        inspector = sa.inspect(engine)
        for table, expected_indexes in EXPECTED_INDEXES.items():
            actual_indexes = [index["column_names"] for index in inspector.get_indexes(table)]
            for expected in expected_indexes:
                assert expected in actual_indexes, f"{table}: {actual_indexes}"

        unique_constraints = [
            constraint["column_names"]
            for constraint in inspector.get_unique_constraints("milestone")
        ]
        assert ["position", "badge_id", "series_id"] in unique_constraints, unique_constraints
    finally:
        engine.dispose()


@pytest.mark.parametrize(
    "create_schema",
    [
        _create_legacy_schema,
        _create_naming_convention_schema,
        _create_current_schema,
    ],
    ids=["legacy-names", "naming-convention", "already-cascading"],
)
def test_owned_fk_cascade_migration(tmp_path, create_schema):
    """Upgrading and downgrading handles every constraint naming scheme."""
    uri = f"sqlite:///{tmp_path / 'migration.db'}"
    create_schema(uri)

    config = _alembic_config(uri)
    command.stamp(config, PARENT_REVISION)

    command.upgrade(config, "head")
    _assert_fks_ondelete(uri, CASCADING_FOREIGN_KEYS, "CASCADE")
    _assert_indexes_and_unique_constraints(uri)

    command.downgrade(config, PARENT_REVISION)
    _assert_fks_ondelete(uri, OWNED_FOREIGN_KEYS, None)
    _assert_fks_ondelete(uri, [("assertions", "badge_id", "badges")], "CASCADE")
    _assert_indexes_and_unique_constraints(uri)
