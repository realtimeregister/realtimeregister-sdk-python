# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

ValidationCategoryFields = Union[Literal["name", "description", "fields", "terms", "max_age"], FieldText]
"""What a `fields` selection of `ValidationCategory` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "name": "name",
    "description": "description",
    "fields": "fields",
    "terms": "terms",
    "max_age": "maxAge",
}
