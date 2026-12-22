# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401


class SiteLockSiteCondition(Filter):
    """A condition of `list_site_lock_sites`'s `filter`, made by a handle of SiteLockSiteFilter."""

    __slots__ = ()


class SiteLockSiteFilter:
    """The fields `list_site_lock_sites` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `SiteLockSiteFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("SiteLockSiteFilter holds field handles; it is not instantiated")

    domain_name: ClassVar[TextField[SiteLockSiteCondition]] = TextField("domainName", SiteLockSiteCondition)
    """`domainName`, a string. The listing can also order by it."""
    created_date: ClassVar[TimeField[SiteLockSiteCondition]] = TimeField("createdDate", SiteLockSiteCondition)
    """`createdDate`, a timestamp. The listing can also order by it."""
    updated_date: ClassVar[TimeField[SiteLockSiteCondition]] = TimeField("updatedDate", SiteLockSiteCondition)
    """`updatedDate`, a timestamp. The listing can also order by it."""
    renewal_date: ClassVar[TimeField[SiteLockSiteCondition]] = TimeField("renewalDate", SiteLockSiteCondition)
    """`renewalDate`, a timestamp. The listing can also order by it."""
    account: ClassVar[TextField[SiteLockSiteCondition]] = TextField("account", SiteLockSiteCondition)
    """`account`, a string. The listing can also order by it."""
    plan: ClassVar[TextField[SiteLockSiteCondition]] = TextField("plan", SiteLockSiteCondition)
    """`plan`, a string. The listing can also order by it."""
    add_on_id: ClassVar[NumberField[int, SiteLockSiteCondition]] = NumberField("addOnId", SiteLockSiteCondition)
    """`addOnId`, a list of values, each an integer. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    add_on_renewal_date: ClassVar[TimeField[SiteLockSiteCondition]] = TimeField("addOnRenewalDate", SiteLockSiteCondition)
    """`addOnRenewalDate`, a list of values, each a timestamp. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    add_on_product: ClassVar[TextField[SiteLockSiteCondition]] = TextField("addOnProduct", SiteLockSiteCondition)
    """`addOnProduct`, a string."""

    @staticmethod
    def field(name: str) -> TextField[SiteLockSiteCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, SiteLockSiteCondition)
