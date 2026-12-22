# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.dns_service import DnsService
from realtimeregister.models.domain_status import DomainStatus


class DomainCondition(Filter):
    """A condition of `list_domains`'s `filter`, made by a handle of DomainFilter."""

    __slots__ = ()


class DomainFilter:
    """The fields `list_domains` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `DomainFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("DomainFilter holds field handles; it is not instantiated")

    domain_name: ClassVar[TextField[DomainCondition]] = TextField("domainName", DomainCondition)
    """`domainName`, a string. The listing can also order by it."""
    created_date: ClassVar[TimeField[DomainCondition]] = TimeField("createdDate", DomainCondition)
    """`createdDate`, a timestamp. The listing can also order by it."""
    updated_date: ClassVar[TimeField[DomainCondition]] = TimeField("updatedDate", DomainCondition)
    """`updatedDate`, a timestamp. The listing can also order by it."""
    expiry_date: ClassVar[TimeField[DomainCondition]] = TimeField("expiryDate", DomainCondition)
    """`expiryDate`, a timestamp. The listing can also order by it."""
    registrant: ClassVar[TextField[DomainCondition]] = TextField("registrant", DomainCondition)
    """`registrant`, a string. The listing can also order by it."""
    brand: ClassVar[TextField[DomainCondition]] = TextField("brand", DomainCondition)
    """`brand`, a string. The listing can also order by it."""
    auto_renew: ClassVar[BooleanField[DomainCondition]] = BooleanField("autoRenew", DomainCondition)
    """`autoRenew`, a boolean. The listing can also order by it."""
    child_hosts: ClassVar[TextField[DomainCondition]] = TextField("childHosts", DomainCondition)
    """`childHosts`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    language_code: ClassVar[TextField[DomainCondition]] = TextField("languageCode", DomainCondition)
    """`languageCode`, a string. The listing can also order by it."""
    ns: ClassVar[TextField[DomainCondition]] = TextField("ns", DomainCondition)
    """`ns`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    public_key: ClassVar[TextField[DomainCondition]] = TextField("publicKey", DomainCondition)
    """`publicKey`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    status: ClassVar[EnumField[DomainStatus, DomainCondition]] = EnumField("status", DomainCondition)
    """`status`, a list of values, each an enum value. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    admin: ClassVar[TextField[DomainCondition]] = TextField("admin", DomainCondition)
    """`admin`, a string."""
    billing: ClassVar[TextField[DomainCondition]] = TextField("billing", DomainCondition)
    """`billing`, a string."""
    tech: ClassVar[TextField[DomainCondition]] = TextField("tech", DomainCondition)
    """`tech`, a string."""
    dns_sec: ClassVar[BooleanField[DomainCondition]] = BooleanField("dnsSec", DomainCondition)
    """`dnsSec`, a boolean."""
    privacy_protect: ClassVar[BooleanField[DomainCondition]] = BooleanField("privacyProtect", DomainCondition)
    """`privacyProtect`, a boolean."""
    premium: ClassVar[BooleanField[DomainCondition]] = BooleanField("premium", DomainCondition)
    """`premium`, a boolean."""
    gateway: ClassVar[BooleanField[DomainCondition]] = BooleanField("gateway", DomainCondition)
    """`gateway`, a boolean."""
    tld: ClassVar[TextField[DomainCondition]] = TextField("tld", DomainCondition)
    """`tld`, a string. The listing can also order by it."""
    sld: ClassVar[TextField[DomainCondition]] = TextField("sld", DomainCondition)
    """`sld`, a string. The listing can also order by it."""
    auto_renew_period: ClassVar[NumberField[int, DomainCondition]] = NumberField("autoRenewPeriod", DomainCondition)
    """`autoRenewPeriod`, an integer."""
    registry_account: ClassVar[TextField[DomainCondition]] = TextField("registryAccount", DomainCondition)
    """`registryAccount`, a string. The listing can also order by it."""
    registry: ClassVar[TextField[DomainCondition]] = TextField("registry", DomainCondition)
    """`registry`, a string. The listing can also order by it."""
    zone: ClassVar[EnumField[DnsService, DomainCondition]] = EnumField("zone", DomainCondition)
    """`zone`, an enum value. The listing can also order by it."""
    template: ClassVar[TextField[DomainCondition]] = TextField("template", DomainCondition)
    """`template`, a string. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[DomainCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, DomainCondition)
