# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

AcmeSubscriptionFields = Union[Literal["id", "provider", "customer", "product", "organization", "address", "city", "state", "postal_code", "country", "approver", "expiry_date", "created_date", "updated_date", "period", "directory_url", "auto_renew", "org_valid_until", "status", "domain_names"], FieldText]
"""What a `fields` selection of `AcmeSubscription` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "id": "id",
    "provider": "provider",
    "customer": "customer",
    "product": "product",
    "organization": "organization",
    "address": "address",
    "city": "city",
    "state": "state",
    "postal_code": "postalCode",
    "country": "country",
    "approver": "approver",
    "expiry_date": "expiryDate",
    "created_date": "createdDate",
    "updated_date": "updatedDate",
    "period": "period",
    "directory_url": "directoryUrl",
    "auto_renew": "autoRenew",
    "org_valid_until": "orgValidUntil",
    "status": "status",
    "domain_names": "domainNames",
}
