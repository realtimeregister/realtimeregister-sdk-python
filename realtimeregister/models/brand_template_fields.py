# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

BrandTemplateFields = Union[Literal["contexts", "brand", "name", "subject", "text", "html", "media"], FieldText]
"""What a `fields` selection of `BrandTemplate` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "contexts": "contexts",
    "brand": "brand",
    "name": "name",
    "subject": "subject",
    "text": "text",
    "html": "html",
    "media": "media",
}
