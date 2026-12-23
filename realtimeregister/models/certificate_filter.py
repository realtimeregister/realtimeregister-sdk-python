# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.certificate_status import CertificateStatus
from realtimeregister.models.certificate_type import CertificateType
from realtimeregister.models.public_key_algorithm import PublicKeyAlgorithm
from realtimeregister.models.ssl_validation_type import SslValidationType


class CertificateCondition(Filter):
    """A condition of `list_certificates`'s `filter`, made by a handle of CertificateFilter."""

    __slots__ = ()


class CertificateFilter:
    """The fields `list_certificates` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `CertificateFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("CertificateFilter holds field handles; it is not instantiated")

    id: ClassVar[NumberField[int, CertificateCondition]] = NumberField("id", CertificateCondition)
    """`id`, an integer. The listing can also order by it."""
    domain_name: ClassVar[TextField[CertificateCondition]] = TextField("domainName", CertificateCondition)
    """`domainName`, a string. The listing can also order by it."""
    validation_type: ClassVar[EnumField[SslValidationType, CertificateCondition]] = EnumField("validationType", CertificateCondition)
    """`validationType`, an enum value. The listing can also order by it."""
    certificate_type: ClassVar[EnumField[CertificateType, CertificateCondition]] = EnumField("certificateType", CertificateCondition)
    """`certificateType`, an enum value. The listing can also order by it."""
    product: ClassVar[TextField[CertificateCondition]] = TextField("product", CertificateCondition)
    """`product`, a string. The listing can also order by it."""
    organization: ClassVar[TextField[CertificateCondition]] = TextField("organization", CertificateCondition)
    """`organization`, a string. The listing can also order by it."""
    department: ClassVar[TextField[CertificateCondition]] = TextField("department", CertificateCondition)
    """`department`, a string. The listing can also order by it."""
    provider_id: ClassVar[TextField[CertificateCondition]] = TextField("providerId", CertificateCondition)
    """`providerId`, a string. The listing can also order by it."""
    postal_code: ClassVar[TextField[CertificateCondition]] = TextField("postalCode", CertificateCondition)
    """`postalCode`, a string. The listing can also order by it."""
    city: ClassVar[TextField[CertificateCondition]] = TextField("city", CertificateCondition)
    """`city`, a string. The listing can also order by it."""
    state: ClassVar[TextField[CertificateCondition]] = TextField("state", CertificateCondition)
    """`state`, a string. The listing can also order by it."""
    country: ClassVar[TextField[CertificateCondition]] = TextField("country", CertificateCondition)
    """`country`, a string. The listing can also order by it."""
    start_date: ClassVar[TimeField[CertificateCondition]] = TimeField("startDate", CertificateCondition)
    """`startDate`, a timestamp. The listing can also order by it."""
    expiry_date: ClassVar[TimeField[CertificateCondition]] = TimeField("expiryDate", CertificateCondition)
    """`expiryDate`, a timestamp. The listing can also order by it."""
    subscription_end_date: ClassVar[TimeField[CertificateCondition]] = TimeField("subscriptionEndDate", CertificateCondition)
    """`subscriptionEndDate`, a timestamp. The listing can also order by it."""
    contact: ClassVar[TextField[CertificateCondition]] = TextField("contact", CertificateCondition)
    """`contact`, a string. The listing can also order by it."""
    coc: ClassVar[TextField[CertificateCondition]] = TextField("coc", CertificateCondition)
    """`coc`, a string. The listing can also order by it."""
    status: ClassVar[EnumField[CertificateStatus, CertificateCondition]] = EnumField("status", CertificateCondition)
    """`status`, an enum value. The listing can also order by it."""
    public_key_algorithm: ClassVar[EnumField[PublicKeyAlgorithm, CertificateCondition]] = EnumField("publicKeyAlgorithm", CertificateCondition)
    """`publicKeyAlgorithm`, an enum value. The listing can also order by it."""
    public_key_size: ClassVar[NumberField[int, CertificateCondition]] = NumberField("publicKeySize", CertificateCondition)
    """`publicKeySize`, an integer. The listing can also order by it."""
    fingerprint: ClassVar[TextField[CertificateCondition]] = TextField("fingerprint", CertificateCondition)
    """`fingerprint`, a string. The listing can also order by it."""
    process: ClassVar[NumberField[int, CertificateCondition]] = NumberField("process", CertificateCondition)
    """`process`, an integer. The listing can also order by it."""
    address_line: ClassVar[TextField[CertificateCondition]] = TextField("addressLine", CertificateCondition)
    """`addressLine`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    san: ClassVar[TextField[CertificateCondition]] = TextField("san", CertificateCondition)
    """`san`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""

    @staticmethod
    def field(name: str) -> TextField[CertificateCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, CertificateCondition)
