# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.brand_template_name import BrandTemplateName


class BrandTemplateCondition(Filter):
    """A condition of `list_brand_templates`'s `filter`, made by a handle of BrandTemplateFilter."""

    __slots__ = ()


class BrandTemplateFilter:
    """The fields `list_brand_templates` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `BrandTemplateFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("BrandTemplateFilter holds field handles; it is not instantiated")

    name: ClassVar[EnumField[BrandTemplateName, BrandTemplateCondition]] = EnumField("name", BrandTemplateCondition)
    """`name`, an enum value. The listing can also order by it."""
    subject: ClassVar[TextField[BrandTemplateCondition]] = TextField("subject", BrandTemplateCondition)
    """`subject`, a string. The listing can also order by it."""
    text: ClassVar[TextField[BrandTemplateCondition]] = TextField("text", BrandTemplateCondition)
    """`text`, a string. The listing can also order by it."""
    html: ClassVar[TextField[BrandTemplateCondition]] = TextField("html", BrandTemplateCondition)
    """`html`, a string. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[BrandTemplateCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, BrandTemplateCondition)
