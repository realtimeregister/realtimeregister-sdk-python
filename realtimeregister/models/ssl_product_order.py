# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

SslProductOrder = Union[Literal["product", "-product", "brand", "-brand", "name", "-name", "validation_type", "-validation_type", "certificate_type", "-certificate_type", "warranty", "-warranty", "issue_time", "-issue_time", "included_domains", "-included_domains", "max_domains", "-max_domains"], OrderText]
"""How `list_ssl_products` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "product": "product",
    "-product": "-product",
    "brand": "brand",
    "-brand": "-brand",
    "name": "name",
    "-name": "-name",
    "validation_type": "validationType",
    "-validation_type": "-validationType",
    "certificate_type": "certificateType",
    "-certificate_type": "-certificateType",
    "warranty": "warranty",
    "-warranty": "-warranty",
    "issue_time": "issueTime",
    "-issue_time": "-issueTime",
    "included_domains": "includedDomains",
    "-included_domains": "-includedDomains",
    "max_domains": "maxDomains",
    "-max_domains": "-maxDomains",
}
