# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401


class ProviderDowntimeWindowCondition(Filter):
    """A condition of `list_provider_downtime_windows`'s `filter`, made by a handle of ProviderDowntimeWindowFilter."""

    __slots__ = ()


class ProviderDowntimeWindowFilter:
    """The fields `list_provider_downtime_windows` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `ProviderDowntimeWindowFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("ProviderDowntimeWindowFilter holds field handles; it is not instantiated")

    id: ClassVar[NumberField[int, ProviderDowntimeWindowCondition]] = NumberField("id", ProviderDowntimeWindowCondition)
    """`id`, an integer. The listing can also order by it."""
    start_date: ClassVar[TimeField[ProviderDowntimeWindowCondition]] = TimeField("startDate", ProviderDowntimeWindowCondition)
    """`startDate`, a timestamp. The listing can also order by it."""
    end_date: ClassVar[TimeField[ProviderDowntimeWindowCondition]] = TimeField("endDate", ProviderDowntimeWindowCondition)
    """`endDate`, a timestamp. The listing can also order by it."""
    name: ClassVar[TextField[ProviderDowntimeWindowCondition]] = TextField("name", ProviderDowntimeWindowCondition)
    """`name`, a string. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[ProviderDowntimeWindowCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, ProviderDowntimeWindowCondition)
