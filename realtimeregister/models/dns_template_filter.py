# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401


class DnsTemplateCondition(Filter):
    """A condition of `list_dns_templates`'s `filter`, made by a handle of DnsTemplateFilter."""

    __slots__ = ()


class DnsTemplateFilter:
    """The fields `list_dns_templates` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `DnsTemplateFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("DnsTemplateFilter holds field handles; it is not instantiated")

    name: ClassVar[TextField[DnsTemplateCondition]] = TextField("name", DnsTemplateCondition)
    """`name`, a string. The listing can also order by it."""
    created_date: ClassVar[TimeField[DnsTemplateCondition]] = TimeField("createdDate", DnsTemplateCondition)
    """`createdDate`, a timestamp. The listing can also order by it."""
    updated_date: ClassVar[TimeField[DnsTemplateCondition]] = TimeField("updatedDate", DnsTemplateCondition)
    """`updatedDate`, a timestamp. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[DnsTemplateCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, DnsTemplateCondition)
