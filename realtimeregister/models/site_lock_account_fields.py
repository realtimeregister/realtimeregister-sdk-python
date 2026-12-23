# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

SiteLockAccountFields = Union[Literal["created_date", "updated_date", "customer", "brand", "username", "sites"], FieldText]
"""What a `fields` selection of `SiteLockAccount` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "created_date": "createdDate",
    "updated_date": "updatedDate",
    "customer": "customer",
    "brand": "brand",
    "username": "username",
    "sites": "sites",
}
