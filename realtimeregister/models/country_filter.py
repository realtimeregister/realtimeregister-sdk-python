# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401


class CountryCondition(Filter):
    """A condition of `list_countries`'s `filter`, made by a handle of CountryFilter."""

    __slots__ = ()


class CountryFilter:
    """The fields `list_countries` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `CountryFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("CountryFilter holds field handles; it is not instantiated")

    code: ClassVar[TextField[CountryCondition]] = TextField("code", CountryCondition)
    """`code`, a string. The listing can also order by it."""
    name: ClassVar[TextField[CountryCondition]] = TextField("name", CountryCondition)
    """`name`, a string. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[CountryCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, CountryCondition)
