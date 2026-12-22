# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

CountryFields = Union[Literal["postal_code_pattern", "postal_code_example", "code", "name"], FieldText]
"""What a `fields` selection of `Country` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "postal_code_pattern": "postalCodePattern",
    "postal_code_example": "postalCodeExample",
    "code": "code",
    "name": "name",
}
