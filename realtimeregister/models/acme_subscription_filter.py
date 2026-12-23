# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.acme_subscription_status import AcmeSubscriptionStatus


class AcmeSubscriptionCondition(Filter):
    """A condition of `list_acme_subscriptions`'s `filter`, made by a handle of AcmeSubscriptionFilter."""

    __slots__ = ()


class AcmeSubscriptionFilter:
    """The fields `list_acme_subscriptions` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `AcmeSubscriptionFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("AcmeSubscriptionFilter holds field handles; it is not instantiated")

    id: ClassVar[NumberField[int, AcmeSubscriptionCondition]] = NumberField("id", AcmeSubscriptionCondition)
    """`id`, an integer. The listing can also order by it."""
    domain_names: ClassVar[TextField[AcmeSubscriptionCondition]] = TextField("domainNames", AcmeSubscriptionCondition)
    """`domainNames`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    product: ClassVar[TextField[AcmeSubscriptionCondition]] = TextField("product", AcmeSubscriptionCondition)
    """`product`, a string. The listing can also order by it."""
    organization: ClassVar[TextField[AcmeSubscriptionCondition]] = TextField("organization", AcmeSubscriptionCondition)
    """`organization`, a string. The listing can also order by it."""
    postal_code: ClassVar[TextField[AcmeSubscriptionCondition]] = TextField("postalCode", AcmeSubscriptionCondition)
    """`postalCode`, a string. The listing can also order by it."""
    city: ClassVar[TextField[AcmeSubscriptionCondition]] = TextField("city", AcmeSubscriptionCondition)
    """`city`, a string. The listing can also order by it."""
    state: ClassVar[TextField[AcmeSubscriptionCondition]] = TextField("state", AcmeSubscriptionCondition)
    """`state`, a string. The listing can also order by it."""
    address: ClassVar[TextField[AcmeSubscriptionCondition]] = TextField("address", AcmeSubscriptionCondition)
    """`address`, a string. The listing can also order by it."""
    status: ClassVar[EnumField[AcmeSubscriptionStatus, AcmeSubscriptionCondition]] = EnumField("status", AcmeSubscriptionCondition)
    """`status`, an enum value. The listing can also order by it."""
    country: ClassVar[TextField[AcmeSubscriptionCondition]] = TextField("country", AcmeSubscriptionCondition)
    """`country`, a string. The listing can also order by it."""
    expiry_date: ClassVar[TimeField[AcmeSubscriptionCondition]] = TimeField("expiryDate", AcmeSubscriptionCondition)
    """`expiryDate`, a timestamp. The listing can also order by it."""
    created_date: ClassVar[TimeField[AcmeSubscriptionCondition]] = TimeField("createdDate", AcmeSubscriptionCondition)
    """`createdDate`, a timestamp. The listing can also order by it."""
    updated_date: ClassVar[TimeField[AcmeSubscriptionCondition]] = TimeField("updatedDate", AcmeSubscriptionCondition)
    """`updatedDate`, a timestamp. The listing can also order by it."""
    period: ClassVar[NumberField[int, AcmeSubscriptionCondition]] = NumberField("period", AcmeSubscriptionCondition)
    """`period`, an integer. The listing can also order by it."""
    directory_url: ClassVar[TextField[AcmeSubscriptionCondition]] = TextField("directoryUrl", AcmeSubscriptionCondition)
    """`directoryUrl`, a string. The listing can also order by it."""
    auto_renew: ClassVar[BooleanField[AcmeSubscriptionCondition]] = BooleanField("autoRenew", AcmeSubscriptionCondition)
    """`autoRenew`, a boolean. The listing can also order by it."""
    org_valid_until: ClassVar[TimeField[AcmeSubscriptionCondition]] = TimeField("orgValidUntil", AcmeSubscriptionCondition)
    """`orgValidUntil`, a timestamp. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[AcmeSubscriptionCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, AcmeSubscriptionCondition)
