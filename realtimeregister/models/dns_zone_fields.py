# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

DnsZoneFields = Union[Literal["id", "created_date", "updated_date", "deletion_date", "customer", "name", "service", "template", "master", "ns", "key_data", "dnssec", "managed", "host_master", "refresh", "retry", "expire", "ttl", "default_records", "records"], FieldText]
"""What a `fields` selection of `DnsZone` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "id": "id",
    "created_date": "createdDate",
    "updated_date": "updatedDate",
    "deletion_date": "deletionDate",
    "customer": "customer",
    "name": "name",
    "service": "service",
    "template": "template",
    "master": "master",
    "ns": "ns",
    "key_data": "keyData",
    "dnssec": "dnssec",
    "managed": "managed",
    "host_master": "hostMaster",
    "refresh": "refresh",
    "retry": "retry",
    "expire": "expire",
    "ttl": "ttl",
    "default_records": "defaultRecords",
    "records": "records",
}
