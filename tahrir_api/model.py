from __future__ import annotations

import datetime
import hashlib
import time
import uuid
from collections.abc import Callable
from typing import Any

import arrow
import pygments
import simplejson
from sqlalchemy import (
    Column,
    DateTime,
    false,
    ForeignKey,
    select,
    Table,
    true,
    Unicode,
    UniqueConstraint,
)
from sqlalchemy.engine import ExecutionContext
from sqlalchemy.orm import object_session, relationship
from sqlalchemy.types import Boolean, Float, Integer
from sqlalchemy_helpers import Base as DeclarativeBase


class Issuer(DeclarativeBase):
    __tablename__ = "issuers"
    id = Column(Integer, unique=True, primary_key=True)
    origin = Column(Unicode(128), nullable=False)
    name = Column(Unicode(128), nullable=False, unique=True)
    org = Column(Unicode(128), nullable=False)
    contact = Column(Unicode(128), nullable=False)
    badges = relationship("Badge", backref="issuer")
    created_on = Column(DateTime, nullable=False, default=datetime.datetime.now)

    def __str__(self) -> str:
        return str(self.name)

    def as_dict(self) -> dict[str, Any]:
        return dict(
            origin=self.origin,
            name=self.name,
            org=self.org,
            contact=self.contact,
            created_on=time.mktime(self.created_on.timetuple()),
        )


def generate_default_id(context: ExecutionContext | None) -> str | None:
    # Allow flask_admin to peek without crashing.
    if not context:
        return None
    return context.current_parameters["name"].lower().replace(" ", "-")


badge_tags = Table(
    "badge_tags",
    DeclarativeBase.metadata,
    Column("badge_id", Unicode(128), ForeignKey("badges.id"), primary_key=True),
    Column("tag_id", Integer, ForeignKey("tags.id"), primary_key=True),
)

series_tags = Table(
    "series_tags",
    DeclarativeBase.metadata,
    Column("series_id", Unicode(128), ForeignKey("series.id"), primary_key=True),
    Column("tag_id", Integer, ForeignKey("tags.id"), primary_key=True),
)


class Tag(DeclarativeBase):
    __tablename__ = "tags"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(Unicode(128), nullable=False, unique=True)

    def __str__(self) -> str:
        return str(self.name)

    def as_dict(self) -> dict[str, Any]:
        return dict(name=self.name)


class Badge(DeclarativeBase):
    __tablename__ = "badges"
    id = Column(Unicode(128), primary_key=True, default=generate_default_id)
    name = Column(Unicode(128), nullable=False, unique=True)
    image = Column(Unicode(128), nullable=False)
    stl = Column(Unicode(128))
    description = Column(Unicode(128), nullable=False)
    criteria = Column(Unicode(128), nullable=False)
    issuer_id = Column(Integer, ForeignKey("issuers.id"), nullable=False, index=True)
    milestone = relationship(
        "Milestone", backref="badge", cascade="all, delete-orphan", passive_deletes=True
    )
    authorizations = relationship(
        "Authorization", backref="badge", cascade="all, delete-orphan", passive_deletes=True
    )
    assertions = relationship(
        "Assertion", backref="badge", cascade="all, delete-orphan", passive_deletes=True
    )
    invitations = relationship(
        "Invitation", backref="badge", cascade="all, delete-orphan", passive_deletes=True
    )
    current_values = relationship(
        "CurrentValue", back_populates="badge", cascade="all, delete-orphan", passive_deletes=True
    )
    created_on = Column(DateTime, nullable=False, default=datetime.datetime.now)
    tags = relationship("Tag", secondary=badge_tags, backref="badges")
    legacy = Column(Boolean, default=False, nullable=False, server_default=false())
    new_artwork = Column(Boolean, default=True, nullable=False, server_default=true())
    rarity_id = Column(Integer, ForeignKey("rarities.id"), nullable=True)
    rarity = relationship("Rarity", back_populates="badges")

    def __str__(self) -> str:
        return str(self.name)

    def as_dict(self) -> dict[str, Any]:
        if self.image.startswith("http"):
            image = self.image
        else:
            image = "/pngs/" + self.image
        return dict(
            version="0.5.0",
            name=self.name,
            image=image,
            description=self.description,
            criteria=self.criteria,
            issuer=self.issuer.as_dict(),
            created_on=time.mktime(self.created_on.timetuple()),
            tags=[tag.name for tag in self.tags],
            legacy=self.legacy,
            new_artwork=self.new_artwork,
            rarity=self.rarity.as_dict() if self.rarity else None,
        )

    def authorized(self, person: Person) -> bool:
        """Return true if a given person is authorized to admin a badge"""
        for authz in self.authorizations:
            if authz.person == person:
                return True

        return False


class Team(DeclarativeBase):
    __tablename__ = "team"
    id = Column(Unicode(128), primary_key=True, default=generate_default_id)
    name = Column(Unicode(128), nullable=False, unique=True)
    series = relationship("Series", backref="team")
    created_on = Column(DateTime, nullable=False, default=datetime.datetime.now)

    def as_dict(self) -> dict[str, Any]:
        return dict(id=self.id, name=self.name, created_on=str(self.created_on))


class Series(DeclarativeBase):
    __tablename__ = "series"
    id = Column(Unicode(128), primary_key=True, default=generate_default_id)
    name = Column(Unicode(128), nullable=False, unique=True)
    description = Column(Unicode(128), nullable=False)
    created_on = Column(DateTime, nullable=False, default=datetime.datetime.now)
    last_updated = Column(
        DateTime,
        nullable=False,
        default=datetime.datetime.now,
        onupdate=datetime.datetime.now,
    )
    tags = relationship("Tag", secondary=series_tags, backref="series")
    milestone = relationship("Milestone", backref="series")
    team_id = Column(Unicode(128), ForeignKey("team.id"), nullable=False, index=True)

    def as_dict(self) -> dict[str, Any]:
        return dict(
            id=self.id,
            name=self.name,
            created_on=str(self.created_on),
            last_updated=str(self.last_updated),
            team=self.team.as_dict(),
            tags=[tag.name for tag in self.tags],
        )


class Milestone(DeclarativeBase):
    __tablename__ = "milestone"
    __table_args__ = (UniqueConstraint("position", "badge_id", "series_id"),)
    id = Column(Integer, unique=True, primary_key=True)
    position = Column(Integer, default=None)
    badge_id = Column(
        Unicode(128), ForeignKey("badges.id", ondelete="CASCADE"), nullable=False, index=True
    )
    series_id = Column(Unicode(128), ForeignKey("series.id"), nullable=False, index=True)

    def as_dict(self) -> dict[str, Any]:
        return dict(
            position=self.position,
            badge=self.badge.as_dict(),
            series_id=self.series.id,
        )


class Person(DeclarativeBase):
    __tablename__ = "persons"
    id = Column(Integer, unique=True, primary_key=True)
    email = Column(Unicode(128), nullable=False, unique=True)
    _avatar = Column(Unicode(128), nullable=True)
    authorizations = relationship(
        "Authorization", backref="person", cascade="all, delete-orphan", passive_deletes=True
    )
    assertions = relationship(
        "Assertion", backref="person", cascade="all, delete-orphan", passive_deletes=True
    )
    invitations = relationship(
        "Invitation", backref="person", cascade="all, delete-orphan", passive_deletes=True
    )
    current_values = relationship(
        "CurrentValue", back_populates="person", cascade="all, delete-orphan", passive_deletes=True
    )
    nickname = Column(Unicode(128), unique=True)
    website = Column(Unicode(128))
    bio = Column(Unicode(140))
    created_on = Column(DateTime, nullable=False, default=datetime.datetime.now)
    last_login = Column(DateTime, nullable=True, default=None)
    opt_out = Column(Boolean, nullable=False, default=False)
    # An integer that organizes the users by the number of
    # badges they have ever been awarded.  A value of None
    # indicates that they have not been ranked yet at all.
    rank = Column(Integer, default=None)

    def __repr__(self) -> str:
        return f"<Person: '{self.nickname} <{self.email}>'"

    @property
    def email_sha1(self) -> str:
        return hashlib.sha1(self.email.encode("utf-8")).hexdigest()

    @property
    def avatar(self) -> str:
        return self._avatar or self.email

    def __str__(self) -> str:
        return str(self.email)

    def as_dict(self) -> dict[str, Any]:
        return dict(
            email=self.email,
            id=self.id,
            nickname=self.nickname,
            website=self.website,
            bio=self.bio,
            rank=self.rank,
        )


def invitation_id_default() -> str:
    return hashlib.md5(salt_default().encode("utf-8")).hexdigest()


class Invitation(DeclarativeBase):
    """This is a temporary invitation to receive a badge.

    The idea is that a user can create a "You made my day" badge, and
    then award it to another user.  However, instead of just directly
    associating the righthand user with the badge, we "invite" them
    to accept it.

    """

    __tablename__ = "invitations"
    id = Column(Unicode(32), primary_key=True, unique=True, default=invitation_id_default)
    created_on = Column(DateTime, nullable=False)
    expires_on = Column(DateTime, nullable=False)
    badge_id = Column(
        Unicode(128), ForeignKey("badges.id", ondelete="CASCADE"), nullable=False, index=True
    )
    created_by = Column(
        Integer, ForeignKey("persons.id", ondelete="CASCADE"), nullable=False, index=True
    )

    @property
    def expired(self) -> bool:
        return datetime.datetime.now() > self.expires_on

    @property
    def expires_on_relative(self) -> str:
        return arrow.get(self.expires_on).humanize()


class Authorization(DeclarativeBase):
    __tablename__ = "authorizations"
    id = Column(Integer, primary_key=True)
    badge_id = Column(
        Unicode(128), ForeignKey("badges.id", ondelete="CASCADE"), nullable=False, index=True
    )
    person_id = Column(
        Integer, ForeignKey("persons.id", ondelete="CASCADE"), nullable=False, index=True
    )


class CurrentValue(DeclarativeBase):
    """The current "value" that a user has for a badge they don't yet have.

    Most of the time this is going to be a message count.
    """

    __tablename__ = "current_values"
    badge_id = Column(
        Unicode(128),
        ForeignKey("badges.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
    person_id = Column(
        Integer, ForeignKey("persons.id", ondelete="CASCADE"), primary_key=True, nullable=False
    )
    value = Column(Integer, nullable=False)
    last_update = Column(DateTime, nullable=False)

    badge = relationship("Badge", back_populates="current_values")
    person = relationship("Person", back_populates="current_values")


def recipient_default(context: ExecutionContext | None) -> str | None:
    # Allow flask_admin to peek without crashing.
    if not context:
        return None
    person_id = context.current_parameters["person_id"]
    salt = context.current_parameters["salt"]
    person_email = context.connection.scalar(select(Person.email).where(Person.id == person_id))
    return get_assertion_recipient(person_email, salt)


def get_assertion_recipient(email: str, salt: str) -> str:
    return hashlib.sha256((email + salt).encode("utf-8")).hexdigest()


def salt_default() -> str:
    return str(uuid.uuid4())


def assertion_id_default(context: ExecutionContext | None) -> str | None:
    # Allow flask_admin to peek without crashing.
    if not context:
        return None
    person_id = context.current_parameters["person_id"]
    badge_id = context.current_parameters["badge_id"]
    return f"{badge_id} -> {person_id}"


class Assertion(DeclarativeBase):
    __tablename__ = "assertions"
    id = Column(Unicode(128), primary_key=True, unique=True, default=assertion_id_default)
    badge_id = Column(
        Unicode(128), ForeignKey("badges.id", ondelete="CASCADE"), nullable=False, index=True
    )
    person_id = Column(
        Integer, ForeignKey("persons.id", ondelete="CASCADE"), nullable=False, index=True
    )
    salt = Column(Unicode(128), nullable=False, default=salt_default)
    issued_on = Column(DateTime, nullable=False, default=datetime.datetime.now)

    # An optional link back to the event that warranted the award
    issued_for = Column(Unicode(256))

    recipient = Column(Unicode(256), nullable=False, default=recipient_default)

    def __str__(self) -> str:
        return str(self.badge) + "<->" + str(self.person)

    @property
    def _recipient(self) -> str:
        return f"sha256${self.recipient}"

    def as_dict(self) -> dict[str, Any]:
        result = dict(recipient=self._recipient, salt=self.salt, badge=self.badge.as_dict())
        # Eliminate this check since I made issued_on not nullable?
        if self.issued_on:
            result["issued_on"] = self.issued_on.strftime("%Y-%m-%d")
        return result

    def __getitem__(self, key: str) -> Callable[[], Any]:
        if key not in ("pygments", "delete"):
            raise KeyError
        return getattr(self, f"__{key}__")()

    def __delete__(self) -> Callable[[], None]:
        session = object_session(self)
        return lambda: session.delete(self)

    def __pygments__(self) -> str:
        html_args = {"full": False}
        pretty_encoder = simplejson.encoder.JSONEncoder(indent=2)
        html = pygments.highlight(
            pretty_encoder.encode(self.as_dict()),
            pygments.lexers.JavascriptLexer(),
            pygments.formatters.HtmlFormatter(**html_args),
        ).strip()
        return html


class Rarity(DeclarativeBase):
    __tablename__ = "rarities"

    id = Column(Integer, primary_key=True)
    name = Column(Unicode(8), nullable=False, unique=True)
    lower_limit = Column(Float, nullable=False)
    upper_limit = Column(Float, nullable=False)

    badges = relationship("Badge", back_populates="rarity")

    def __repr__(self) -> str:
        return f"<Rarity: '{self.name}' ({self.lower_limit}-{self.upper_limit})>"

    def as_dict(self) -> dict[str, Any]:
        return dict(
            name=self.name,
            lower_limit=self.lower_limit,
            upper_limit=self.upper_limit,
        )
