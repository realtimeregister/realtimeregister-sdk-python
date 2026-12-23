# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

BrandTemplateOrder = Union[Literal["name", "-name", "subject", "-subject", "text", "-text", "html", "-html"], OrderText]
"""How `list_brand_templates` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "name": "name",
    "-name": "-name",
    "subject": "subject",
    "-subject": "-subject",
    "text": "text",
    "-text": "-text",
    "html": "html",
    "-html": "-html",
}
