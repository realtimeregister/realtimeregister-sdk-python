# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.certificate_type import CertificateType
from realtimeregister.models.ssl_product_feature import SslProductFeature
from realtimeregister.models.ssl_validation_type import SslValidationType


class SslProductCondition(Filter):
    """A condition of `list_ssl_products`'s `filter`, made by a handle of SslProductFilter."""

    __slots__ = ()


class SslProductFilter:
    """The fields `list_ssl_products` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `SslProductFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("SslProductFilter holds field handles; it is not instantiated")

    product: ClassVar[TextField[SslProductCondition]] = TextField("product", SslProductCondition)
    """`product`, a string. The listing can also order by it."""
    brand: ClassVar[TextField[SslProductCondition]] = TextField("brand", SslProductCondition)
    """`brand`, a string. The listing can also order by it."""
    name: ClassVar[TextField[SslProductCondition]] = TextField("name", SslProductCondition)
    """`name`, a string. The listing can also order by it."""
    validation_type: ClassVar[EnumField[SslValidationType, SslProductCondition]] = EnumField("validationType", SslProductCondition)
    """`validationType`, an enum value. The listing can also order by it."""
    certificate_type: ClassVar[EnumField[CertificateType, SslProductCondition]] = EnumField("certificateType", SslProductCondition)
    """`certificateType`, an enum value. The listing can also order by it."""
    features: ClassVar[EnumField[SslProductFeature, SslProductCondition]] = EnumField("features", SslProductCondition)
    """`features`, a list of values, each an enum value. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    periods: ClassVar[NumberField[int, SslProductCondition]] = NumberField("periods", SslProductCondition)
    """`periods`, a list of values, each an integer. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    renew_from: ClassVar[TextField[SslProductCondition]] = TextField("renewFrom", SslProductCondition)
    """`renewFrom`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    warranty: ClassVar[NumberField[int, SslProductCondition]] = NumberField("warranty", SslProductCondition)
    """`warranty`, an integer. The listing can also order by it."""
    issue_time: ClassVar[TextField[SslProductCondition]] = TextField("issueTime", SslProductCondition)
    """`issueTime`, a string. The listing can also order by it."""
    included_domains: ClassVar[NumberField[int, SslProductCondition]] = NumberField("includedDomains", SslProductCondition)
    """`includedDomains`, an integer. The listing can also order by it."""
    max_domains: ClassVar[NumberField[int, SslProductCondition]] = NumberField("maxDomains", SslProductCondition)
    """`maxDomains`, an integer. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[SslProductCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, SslProductCondition)
