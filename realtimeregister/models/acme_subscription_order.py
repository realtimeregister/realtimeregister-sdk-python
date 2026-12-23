# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

AcmeSubscriptionOrder = Union[Literal["id", "-id", "product", "-product", "organization", "-organization", "postal_code", "-postal_code", "city", "-city", "state", "-state", "address", "-address", "status", "-status", "country", "-country", "expiry_date", "-expiry_date", "created_date", "-created_date", "updated_date", "-updated_date", "period", "-period", "directory_url", "-directory_url", "auto_renew", "-auto_renew", "org_valid_until", "-org_valid_until"], OrderText]
"""How `list_acme_subscriptions` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "id": "id",
    "-id": "-id",
    "product": "product",
    "-product": "-product",
    "organization": "organization",
    "-organization": "-organization",
    "postal_code": "postalCode",
    "-postal_code": "-postalCode",
    "city": "city",
    "-city": "-city",
    "state": "state",
    "-state": "-state",
    "address": "address",
    "-address": "-address",
    "status": "status",
    "-status": "-status",
    "country": "country",
    "-country": "-country",
    "expiry_date": "expiryDate",
    "-expiry_date": "-expiryDate",
    "created_date": "createdDate",
    "-created_date": "-createdDate",
    "updated_date": "updatedDate",
    "-updated_date": "-updatedDate",
    "period": "period",
    "-period": "-period",
    "directory_url": "directoryUrl",
    "-directory_url": "-directoryUrl",
    "auto_renew": "autoRenew",
    "-auto_renew": "-autoRenew",
    "org_valid_until": "orgValidUntil",
    "-org_valid_until": "-orgValidUntil",
}
