# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

DomainOrder = Union[Literal["domain_name", "-domain_name", "created_date", "-created_date", "updated_date", "-updated_date", "expiry_date", "-expiry_date", "registrant", "-registrant", "brand", "-brand", "auto_renew", "-auto_renew", "language_code", "-language_code", "tld", "-tld", "sld", "-sld", "registry_account", "-registry_account", "registry", "-registry", "zone", "-zone", "template", "-template"], OrderText]
"""How `list_domains` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "domain_name": "domainName",
    "-domain_name": "-domainName",
    "created_date": "createdDate",
    "-created_date": "-createdDate",
    "updated_date": "updatedDate",
    "-updated_date": "-updatedDate",
    "expiry_date": "expiryDate",
    "-expiry_date": "-expiryDate",
    "registrant": "registrant",
    "-registrant": "-registrant",
    "brand": "brand",
    "-brand": "-brand",
    "auto_renew": "autoRenew",
    "-auto_renew": "-autoRenew",
    "language_code": "languageCode",
    "-language_code": "-languageCode",
    "tld": "tld",
    "-tld": "-tld",
    "sld": "sld",
    "-sld": "-sld",
    "registry_account": "registryAccount",
    "-registry_account": "-registryAccount",
    "registry": "registry",
    "-registry": "-registry",
    "zone": "zone",
    "-zone": "-zone",
    "template": "template",
    "-template": "-template",
}
