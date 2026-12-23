# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

RegistryFields = Union[Literal["name", "provider_type", "tlds"], FieldText]
"""What a `fields` selection of `Registry` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "name": "name",
    "provider_type": "providerType",
    "tlds": "tlds",
}
