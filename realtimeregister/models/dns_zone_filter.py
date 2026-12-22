# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.dns_service import DnsService


class DnsZoneCondition(Filter):
    """A condition of `list_dns_zones`'s `filter`, made by a handle of DnsZoneFilter."""

    __slots__ = ()


class DnsZoneFilter:
    """The fields `list_dns_zones` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `DnsZoneFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("DnsZoneFilter holds field handles; it is not instantiated")

    id: ClassVar[NumberField[int, DnsZoneCondition]] = NumberField("id", DnsZoneCondition)
    """`id`, an integer. The listing can also order by it."""
    name: ClassVar[TextField[DnsZoneCondition]] = TextField("name", DnsZoneCondition)
    """`name`, a string. The listing can also order by it."""
    created_date: ClassVar[TimeField[DnsZoneCondition]] = TimeField("createdDate", DnsZoneCondition)
    """`createdDate`, a timestamp. The listing can also order by it."""
    updated_date: ClassVar[TimeField[DnsZoneCondition]] = TimeField("updatedDate", DnsZoneCondition)
    """`updatedDate`, a timestamp. The listing can also order by it."""
    deletion_date: ClassVar[TimeField[DnsZoneCondition]] = TimeField("deletionDate", DnsZoneCondition)
    """`deletionDate`, a timestamp. The listing can also order by it."""
    service: ClassVar[EnumField[DnsService, DnsZoneCondition]] = EnumField("service", DnsZoneCondition)
    """`service`, an enum value. The listing can also order by it."""
    template: ClassVar[TextField[DnsZoneCondition]] = TextField("template", DnsZoneCondition)
    """`template`, a string. The listing can also order by it."""
    master: ClassVar[TextField[DnsZoneCondition]] = TextField("master", DnsZoneCondition)
    """`master`, a string. The listing can also order by it."""
    dnssec: ClassVar[BooleanField[DnsZoneCondition]] = BooleanField("dnssec", DnsZoneCondition)
    """`dnssec`, a boolean. The listing can also order by it."""
    ns: ClassVar[TextField[DnsZoneCondition]] = TextField("ns", DnsZoneCondition)
    """`ns`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    managed: ClassVar[BooleanField[DnsZoneCondition]] = BooleanField("managed", DnsZoneCondition)
    """`managed`, a boolean. The listing can also order by it."""
    content: ClassVar[TextField[DnsZoneCondition]] = TextField("content", DnsZoneCondition)
    """`content`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    public_key: ClassVar[TextField[DnsZoneCondition]] = TextField("publicKey", DnsZoneCondition)
    """`publicKey`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""

    @staticmethod
    def field(name: str) -> TextField[DnsZoneCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, DnsZoneCondition)
