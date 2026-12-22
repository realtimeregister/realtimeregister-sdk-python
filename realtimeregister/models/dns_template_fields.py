# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

DnsTemplateFields = Union[Literal["created_date", "updated_date", "name", "customer", "host_master", "refresh", "retry", "expire", "ttl", "default_records", "records"], FieldText]
"""What a `fields` selection of `DnsTemplate` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "created_date": "createdDate",
    "updated_date": "updatedDate",
    "name": "name",
    "customer": "customer",
    "host_master": "hostMaster",
    "refresh": "refresh",
    "retry": "retry",
    "expire": "expire",
    "ttl": "ttl",
    "default_records": "defaultRecords",
    "records": "records",
}
