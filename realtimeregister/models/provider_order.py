# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

ProviderOrder = Union[Literal["name", "-name", "provider_type", "-provider_type"], OrderText]
"""How `list_providers` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "name": "name",
    "-name": "-name",
    "provider_type": "providerType",
    "-provider_type": "-providerType",
}
