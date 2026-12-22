# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401


class ValidationCategoryCondition(Filter):
    """A condition of `list_validation_categories`'s `filter`, made by a handle of ValidationCategoryFilter."""

    __slots__ = ()


class ValidationCategoryFilter:
    """The fields `list_validation_categories` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `ValidationCategoryFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("ValidationCategoryFilter holds field handles; it is not instantiated")

    name: ClassVar[TextField[ValidationCategoryCondition]] = TextField("name", ValidationCategoryCondition)
    """`name`, a string. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[ValidationCategoryCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, ValidationCategoryCondition)
