# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.provider_type import ProviderType


class ProviderCondition(Filter):
    """A condition of `list_providers`'s `filter`, made by a handle of ProviderFilter."""

    __slots__ = ()


class ProviderFilter:
    """The fields `list_providers` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `ProviderFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("ProviderFilter holds field handles; it is not instantiated")

    name: ClassVar[TextField[ProviderCondition]] = TextField("name", ProviderCondition)
    """`name`, a string. The listing can also order by it."""
    provider_type: ClassVar[EnumField[ProviderType, ProviderCondition]] = EnumField("providerType", ProviderCondition)
    """`providerType`, an enum value. The listing can also order by it."""
    tlds: ClassVar[TextField[ProviderCondition]] = TextField("tlds", ProviderCondition)
    """`tlds`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""

    @staticmethod
    def field(name: str) -> TextField[ProviderCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, ProviderCondition)
