"""Composable SQLAlchemy dataclass model bases and conventions."""

from typing import override

from inflection import underscore
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    MappedAsDataclass,
    declared_attr,
    mapped_column,
)


class DeclarativeDataclassModel(MappedAsDataclass, DeclarativeBase):
    """Base for SQLAlchemy declarative dataclass models."""


class AutoTableNameModel(DeclarativeDataclassModel):
    """Derive table names from model class names using snake case."""

    __abstract__ = True

    @declared_attr.directive
    @classmethod
    @override
    def __tablename__(cls) -> str:
        """Return the model's snake-case table name."""
        return underscore(cls.__name__)


class IdModel(DeclarativeDataclassModel):
    """Add an integer primary key excluded from the dataclass constructor."""

    __abstract__ = True

    id: Mapped[int] = mapped_column(init=False, primary_key=True)


class TableNameIdModel(AutoTableNameModel, IdModel):
    """Dataclass model base with automatic table names and integer IDs."""

    __abstract__ = True


class Model(TableNameIdModel):
    """Abstract Model base with automatic standard behavior."""

    __abstract__ = True
