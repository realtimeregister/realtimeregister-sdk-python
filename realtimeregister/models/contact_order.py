# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

ContactOrder = Union[Literal["handle", "-handle", "organization", "-organization", "name", "-name", "postal_code", "-postal_code", "city", "-city", "state", "-state", "country", "-country", "email", "-email", "voice", "-voice", "fax", "-fax", "brand", "-brand", "created_date", "-created_date", "updated_date", "-updated_date"], OrderText]
"""How `list_contacts` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "handle": "handle",
    "-handle": "-handle",
    "organization": "organization",
    "-organization": "-organization",
    "name": "name",
    "-name": "-name",
    "postal_code": "postalCode",
    "-postal_code": "-postalCode",
    "city": "city",
    "-city": "-city",
    "state": "state",
    "-state": "-state",
    "country": "country",
    "-country": "-country",
    "email": "email",
    "-email": "-email",
    "voice": "voice",
    "-voice": "-voice",
    "fax": "fax",
    "-fax": "-fax",
    "brand": "brand",
    "-brand": "-brand",
    "created_date": "createdDate",
    "-created_date": "-createdDate",
    "updated_date": "updatedDate",
    "-updated_date": "-updatedDate",
}
