# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

ContactFields = Union[Literal["customer", "brand", "handle", "organization", "name", "address_line", "postal_code", "city", "state", "country", "email", "voice", "fax", "created_date", "updated_date", "validations", "verifications", "disclosed_fields", "registries", "registry_accounts", "properties"], FieldText]
"""What a `fields` selection of `Contact` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "customer": "customer",
    "brand": "brand",
    "handle": "handle",
    "organization": "organization",
    "name": "name",
    "address_line": "addressLine",
    "postal_code": "postalCode",
    "city": "city",
    "state": "state",
    "country": "country",
    "email": "email",
    "voice": "voice",
    "fax": "fax",
    "created_date": "createdDate",
    "updated_date": "updatedDate",
    "validations": "validations",
    "verifications": "verifications",
    "disclosed_fields": "disclosedFields",
    "registries": "registries",
    "registry_accounts": "registryAccounts",
    "properties": "properties",
}
