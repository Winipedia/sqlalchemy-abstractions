"""Explicit references for reviewed dead code false positives."""

from sqlalchemy_abstractions.models import Model

_LIBRARY_USAGES = (
    Model,
    Model.id,
)
