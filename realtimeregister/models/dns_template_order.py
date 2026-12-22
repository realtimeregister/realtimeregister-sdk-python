# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

DnsTemplateOrder = Union[Literal["name", "-name", "created_date", "-created_date", "updated_date", "-updated_date"], OrderText]
"""How `list_dns_templates` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "name": "name",
    "-name": "-name",
    "created_date": "createdDate",
    "-created_date": "-createdDate",
    "updated_date": "updatedDate",
    "-updated_date": "-updatedDate",
}
