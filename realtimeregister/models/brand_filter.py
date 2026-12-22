# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401


class BrandCondition(Filter):
    """A condition of `list_brands`'s `filter`, made by a handle of BrandFilter."""

    __slots__ = ()


class BrandFilter:
    """The fields `list_brands` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `BrandFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("BrandFilter holds field handles; it is not instantiated")

    handle: ClassVar[TextField[BrandCondition]] = TextField("handle", BrandCondition)
    """`handle`, a string. The listing can also order by it."""
    locale: ClassVar[EnumField[str, BrandCondition]] = EnumField("locale", BrandCondition)
    """`locale`, an enum value. One of `en-US`, `nl-NL`, `ko-KR`, `tr-TR`, `it-IT`, `fr-FR`, `uk-UA`, `da-DK`, `es-ES`, `pt-PT`, `de-DE`, `fi-FI`, `et-ET`, `ru-RU`, `sv-SE`, `nb-NO`, `hi-IN`, `id-ID`, `ja-JP`, `nl-BE`, `pl-PL`, `lt-LT`, `pt-BR`, `ro-RO`. The listing can also order by it."""
    hide_optional_terms: ClassVar[BooleanField[BrandCondition]] = BooleanField("hideOptionalTerms", BrandCondition)
    """`hideOptionalTerms`, a boolean. The listing can also order by it."""
    organization: ClassVar[TextField[BrandCondition]] = TextField("organization", BrandCondition)
    """`organization`, a string. The listing can also order by it."""
    address_line: ClassVar[TextField[BrandCondition]] = TextField("addressLine", BrandCondition)
    """`addressLine`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    postal_code: ClassVar[TextField[BrandCondition]] = TextField("postalCode", BrandCondition)
    """`postalCode`, a string. The listing can also order by it."""
    city: ClassVar[TextField[BrandCondition]] = TextField("city", BrandCondition)
    """`city`, a string. The listing can also order by it."""
    state: ClassVar[TextField[BrandCondition]] = TextField("state", BrandCondition)
    """`state`, a string. The listing can also order by it."""
    country: ClassVar[TextField[BrandCondition]] = TextField("country", BrandCondition)
    """`country`, a string. The listing can also order by it."""
    contact_url: ClassVar[TextField[BrandCondition]] = TextField("contactUrl", BrandCondition)
    """`contactUrl`, a string. The listing can also order by it."""
    url: ClassVar[TextField[BrandCondition]] = TextField("url", BrandCondition)
    """`url`, a string. The listing can also order by it."""
    email: ClassVar[TextField[BrandCondition]] = TextField("email", BrandCondition)
    """`email`, a string. The listing can also order by it."""
    contact_email: ClassVar[TextField[BrandCondition]] = TextField("contactEmail", BrandCondition)
    """`contactEmail`, a string. The listing can also order by it."""
    reply_to_email: ClassVar[TextField[BrandCondition]] = TextField("replyToEmail", BrandCondition)
    """`replyToEmail`, a string. The listing can also order by it."""
    voice: ClassVar[TextField[BrandCondition]] = TextField("voice", BrandCondition)
    """`voice`, a string. The listing can also order by it."""
    fax: ClassVar[TextField[BrandCondition]] = TextField("fax", BrandCondition)
    """`fax`, a string. The listing can also order by it."""
    privacy_contact: ClassVar[TextField[BrandCondition]] = TextField("privacyContact", BrandCondition)
    """`privacyContact`, a string. The listing can also order by it."""
    abuse_contact: ClassVar[TextField[BrandCondition]] = TextField("abuseContact", BrandCondition)
    """`abuseContact`, a string. The listing can also order by it."""
    created_date: ClassVar[TimeField[BrandCondition]] = TimeField("createdDate", BrandCondition)
    """`createdDate`, a timestamp. The listing can also order by it."""
    updated_date: ClassVar[TimeField[BrandCondition]] = TimeField("updatedDate", BrandCondition)
    """`updatedDate`, a timestamp. The listing can also order by it."""
    spf_invalid_since: ClassVar[TimeField[BrandCondition]] = TimeField("spfInvalidSince", BrandCondition)
    """`spfInvalidSince`, a timestamp. The listing can also order by it."""
    dkim_invalid_since: ClassVar[TimeField[BrandCondition]] = TimeField("dkimInvalidSince", BrandCondition)
    """`dkimInvalidSince`, a timestamp. The listing can also order by it."""
    dkim_selector: ClassVar[TextField[BrandCondition]] = TextField("dkimSelector", BrandCondition)
    """`dkimSelector`, a string. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[BrandCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, BrandCondition)
