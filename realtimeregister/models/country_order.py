# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

CountryOrder = Union[Literal["code", "-code", "name", "-name"], OrderText]
"""How `list_countries` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "code": "code",
    "-code": "-code",
    "name": "name",
    "-name": "-name",
}
