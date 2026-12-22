# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401


class SiteLockAccountCondition(Filter):
    """A condition of `list_site_lock_accounts`'s `filter`, made by a handle of SiteLockAccountFilter."""

    __slots__ = ()


class SiteLockAccountFilter:
    """The fields `list_site_lock_accounts` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `SiteLockAccountFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("SiteLockAccountFilter holds field handles; it is not instantiated")

    brand: ClassVar[TextField[SiteLockAccountCondition]] = TextField("brand", SiteLockAccountCondition)
    """`brand`, a string. The listing can also order by it."""
    username: ClassVar[TextField[SiteLockAccountCondition]] = TextField("username", SiteLockAccountCondition)
    """`username`, a string. The listing can also order by it."""
    created_date: ClassVar[TimeField[SiteLockAccountCondition]] = TimeField("createdDate", SiteLockAccountCondition)
    """`createdDate`, a timestamp. The listing can also order by it."""
    updated_date: ClassVar[TimeField[SiteLockAccountCondition]] = TimeField("updatedDate", SiteLockAccountCondition)
    """`updatedDate`, a timestamp. The listing can also order by it."""
    site: ClassVar[TextField[SiteLockAccountCondition]] = TextField("site", SiteLockAccountCondition)
    """`site`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    plan: ClassVar[TextField[SiteLockAccountCondition]] = TextField("plan", SiteLockAccountCondition)
    """`plan`, a string."""

    @staticmethod
    def field(name: str) -> TextField[SiteLockAccountCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, SiteLockAccountCondition)
