import pytest
from sqlalchemy import inspect
from sqlalchemy.exc import NoInspectionAvailable
from sqlalchemy.orm import Mapper

from tahrir_api import model


def get_models_columns_with_defaults():
    models_columns_as_params = []

    for name, thing in model.__dict__.items():
        if isinstance(thing, type):
            try:
                inspected = inspect(thing)
            except NoInspectionAvailable:
                continue

            if isinstance(inspected, Mapper):
                for colname, column in inspected.c.items():
                    default = getattr(column, "default", None)
                    if default is None:
                        continue
                    if hasattr(default, "arg"):
                        models_columns_as_params.append(
                            pytest.param(column, id=f"{name}.{colname}")
                        )

    return models_columns_as_params


@pytest.mark.parametrize("column", get_models_columns_with_defaults())
def test_safe_column_default(column):
    if getattr(column.default, "is_callable", False):
        column.default.arg(None)


def _create_badge_with_children(api):
    """Create a badge with one of every kind of child row."""
    email = "cascade@example.com"
    issuer_id = api.add_issuer("TestOrigin", "TestIssuer", "TestOrg", "TestContact")
    api.add_person(email)
    team_id = api.create_team("CascadeTeam")
    series_id = api.create_series("CascadeSeries", "Testing delete", team_id)
    badge_id = api.add_badge(
        "CascadeBadge", "TestImage", "Testing delete", "TestCriteria", issuer_id
    )
    api.add_assertion(badge_id, email, None)
    api.add_authorization(badge_id, email)
    api.add_invitation(badge_id, created_by_email=email)
    api.set_current_value(badge_id, email, 1)
    api.create_milestone(1, badge_id, series_id)
    api.session.commit()
    return badge_id


def _assert_children_deleted(api, badge_id):
    for child_model in (
        model.Assertion,
        model.Authorization,
        model.Invitation,
        model.CurrentValue,
        model.Milestone,
    ):
        assert api.session.query(child_model).filter_by(badge_id=badge_id).count() == 0


def test_badge_assertion_cascade_delete(api):
    """
    Verify that deleting a badge automatically removes associated assertions.
    """
    session = api.session
    issuer_id = api.add_issuer("TestOrigin", "TestIssuer", "TestOrg", "TestContact")
    api.add_person("cascade@example.com")
    badge_id = api.add_badge(
        "CascadeBadge", "TestImage", "Testing delete", "TestCriteria", issuer_id
    )
    api.add_assertion(badge_id, "cascade@example.com", None)
    session.commit()

    assert session.query(model.Assertion).filter_by(badge_id=badge_id).count() == 1

    badge = api.get_badge(badge_id)
    session.delete(badge)
    session.commit()

    assert session.query(model.Assertion).filter_by(badge_id=badge_id).count() == 0


def test_badge_cascade_delete(api):
    """Deleting a badge removes every row that belongs to it."""
    badge_id = _create_badge_with_children(api)

    badge = api.get_badge(badge_id)
    api.session.delete(badge)
    api.session.commit()

    _assert_children_deleted(api, badge_id)


def test_badge_cascade_delete_with_loaded_children(api):
    """Deleting a badge whose child collections were loaded still works."""
    badge_id = _create_badge_with_children(api)

    badge = api.get_badge(badge_id)
    collections = ("assertions", "authorizations", "invitations", "current_values", "milestone")
    for collection in collections:
        assert len(getattr(badge, collection)) == 1

    api.session.delete(badge)
    api.session.commit()

    _assert_children_deleted(api, badge_id)


def _create_person_with_children(api):
    """Create a person with one of every kind of child row."""
    email = "person-cascade@example.com"
    issuer_id = api.add_issuer("TestOrigin", "TestIssuer", "TestOrg", "TestContact")
    badge_id = api.add_badge(
        "PersonCascadeBadge", "TestImage", "Testing delete", "TestCriteria", issuer_id
    )
    api.add_person(email)
    api.add_assertion(badge_id, email, None)
    api.add_authorization(badge_id, email)
    api.add_invitation(badge_id, created_by_email=email)
    api.set_current_value(badge_id, email, 1)
    api.session.commit()
    person = api.get_person(email)
    return email, person.id


def _assert_person_children_deleted(api, person_id):
    for child_model, column in (
        (model.Assertion, model.Assertion.person_id),
        (model.Authorization, model.Authorization.person_id),
        (model.Invitation, model.Invitation.created_by),
        (model.CurrentValue, model.CurrentValue.person_id),
    ):
        assert api.session.query(child_model).filter(column == person_id).count() == 0


def test_person_cascade_delete(api):
    """Deleting a person removes every row that belongs to them."""
    email, person_id = _create_person_with_children(api)

    assert api.delete_person(email) == email
    _assert_person_children_deleted(api, person_id)


def test_person_cascade_delete_with_loaded_children(api):
    """Deleting a person whose child collections were loaded still works."""
    email, person_id = _create_person_with_children(api)

    person = api.get_person(email)
    collections = ("assertions", "authorizations", "invitations", "current_values")
    for collection in collections:
        assert len(getattr(person, collection)) == 1

    api.session.delete(person)
    api.session.commit()

    _assert_person_children_deleted(api, person_id)
