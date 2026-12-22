# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

DnsZoneOrder = Union[Literal["id", "-id", "name", "-name", "created_date", "-created_date", "updated_date", "-updated_date", "deletion_date", "-deletion_date", "service", "-service", "template", "-template", "master", "-master", "dnssec", "-dnssec", "managed", "-managed"], OrderText]
"""How `list_dns_zones` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "id": "id",
    "-id": "-id",
    "name": "name",
    "-name": "-name",
    "created_date": "createdDate",
    "-created_date": "-createdDate",
    "updated_date": "updatedDate",
    "-updated_date": "-updatedDate",
    "deletion_date": "deletionDate",
    "-deletion_date": "-deletionDate",
    "service": "service",
    "-service": "-service",
    "template": "template",
    "-template": "-template",
    "master": "master",
    "-master": "-master",
    "dnssec": "dnssec",
    "-dnssec": "-dnssec",
    "managed": "managed",
    "-managed": "-managed",
}
