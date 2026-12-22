# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.contact_verification_claim import ContactVerificationClaim
from realtimeregister.models.contact_verification_method import ContactVerificationMethod
from realtimeregister.models.contact_verification_proof import ContactVerificationProof
from realtimeregister.models.disclosed_field import DisclosedField


class ContactCondition(Filter):
    """A condition of `list_contacts`'s `filter`, made by a handle of ContactFilter."""

    __slots__ = ()


class ContactFilter:
    """The fields `list_contacts` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `ContactFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("ContactFilter holds field handles; it is not instantiated")

    address_line: ClassVar[TextField[ContactCondition]] = TextField("addressLine", ContactCondition)
    """`addressLine`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    handle: ClassVar[TextField[ContactCondition]] = TextField("handle", ContactCondition)
    """`handle`, a string. The listing can also order by it."""
    organization: ClassVar[TextField[ContactCondition]] = TextField("organization", ContactCondition)
    """`organization`, a string. The listing can also order by it."""
    name: ClassVar[TextField[ContactCondition]] = TextField("name", ContactCondition)
    """`name`, a string. The listing can also order by it."""
    postal_code: ClassVar[TextField[ContactCondition]] = TextField("postalCode", ContactCondition)
    """`postalCode`, a string. The listing can also order by it."""
    city: ClassVar[TextField[ContactCondition]] = TextField("city", ContactCondition)
    """`city`, a string. The listing can also order by it."""
    state: ClassVar[TextField[ContactCondition]] = TextField("state", ContactCondition)
    """`state`, a string. The listing can also order by it."""
    country: ClassVar[TextField[ContactCondition]] = TextField("country", ContactCondition)
    """`country`, a string. The listing can also order by it."""
    registries: ClassVar[TextField[ContactCondition]] = TextField("registries", ContactCondition)
    """`registries`, a string."""
    email: ClassVar[TextField[ContactCondition]] = TextField("email", ContactCondition)
    """`email`, a string. The listing can also order by it."""
    voice: ClassVar[TextField[ContactCondition]] = TextField("voice", ContactCondition)
    """`voice`, a string. The listing can also order by it."""
    fax: ClassVar[TextField[ContactCondition]] = TextField("fax", ContactCondition)
    """`fax`, a string. The listing can also order by it."""
    brand: ClassVar[TextField[ContactCondition]] = TextField("brand", ContactCondition)
    """`brand`, a string. The listing can also order by it."""
    validation: ClassVar[TextField[ContactCondition]] = TextField("validation", ContactCondition)
    """`validation`, a string."""
    created_date: ClassVar[TimeField[ContactCondition]] = TimeField("createdDate", ContactCondition)
    """`createdDate`, a timestamp. The listing can also order by it."""
    updated_date: ClassVar[TimeField[ContactCondition]] = TimeField("updatedDate", ContactCondition)
    """`updatedDate`, a timestamp. The listing can also order by it."""
    disclosed_fields: ClassVar[EnumField[DisclosedField, ContactCondition]] = EnumField("disclosedFields", ContactCondition)
    """`disclosedFields`, a list of values, each an enum value. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    verification_claims: ClassVar[EnumField[ContactVerificationClaim, ContactCondition]] = EnumField("verificationClaims", ContactCondition)
    """`verificationClaims`, a list of values, each an enum value. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    verification_source: ClassVar[TextField[ContactCondition]] = TextField("verificationSource", ContactCondition)
    """`verificationSource`, a string."""
    verification_date: ClassVar[TimeField[ContactCondition]] = TimeField("verificationDate", ContactCondition)
    """`verificationDate`, a timestamp."""
    verification_method: ClassVar[EnumField[ContactVerificationMethod, ContactCondition]] = EnumField("verificationMethod", ContactCondition)
    """`verificationMethod`, an enum value."""
    verification_proof: ClassVar[EnumField[ContactVerificationProof, ContactCondition]] = EnumField("verificationProof", ContactCondition)
    """`verificationProof`, an enum value."""
    verification_external_id: ClassVar[TextField[ContactCondition]] = TextField("verificationExternalId", ContactCondition)
    """`verificationExternalId`, a string."""

    @staticmethod
    def field(name: str) -> TextField[ContactCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, ContactCondition)
