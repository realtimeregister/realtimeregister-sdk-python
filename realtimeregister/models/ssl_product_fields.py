# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

SslProductFields = Union[Literal["product", "brand", "name", "validation_type", "certificate_type", "warranty", "issue_time", "included_domains", "max_domains", "renewal_window", "features", "required_fields", "optional_fields", "periods", "renew_from"], FieldText]
"""What a `fields` selection of `SslProduct` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "product": "product",
    "brand": "brand",
    "name": "name",
    "validation_type": "validationType",
    "certificate_type": "certificateType",
    "warranty": "warranty",
    "issue_time": "issueTime",
    "included_domains": "includedDomains",
    "max_domains": "maxDomains",
    "renewal_window": "renewalWindow",
    "features": "features",
    "required_fields": "requiredFields",
    "optional_fields": "optionalFields",
    "periods": "periods",
    "renew_from": "renewFrom",
}
