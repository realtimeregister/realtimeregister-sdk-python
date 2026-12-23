# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

CertificateOrder = Union[Literal["id", "-id", "domain_name", "-domain_name", "validation_type", "-validation_type", "certificate_type", "-certificate_type", "product", "-product", "organization", "-organization", "department", "-department", "provider_id", "-provider_id", "postal_code", "-postal_code", "city", "-city", "state", "-state", "country", "-country", "start_date", "-start_date", "expiry_date", "-expiry_date", "subscription_end_date", "-subscription_end_date", "contact", "-contact", "coc", "-coc", "status", "-status", "public_key_algorithm", "-public_key_algorithm", "public_key_size", "-public_key_size", "fingerprint", "-fingerprint", "process", "-process"], OrderText]
"""How `list_certificates` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "id": "id",
    "-id": "-id",
    "domain_name": "domainName",
    "-domain_name": "-domainName",
    "validation_type": "validationType",
    "-validation_type": "-validationType",
    "certificate_type": "certificateType",
    "-certificate_type": "-certificateType",
    "product": "product",
    "-product": "-product",
    "organization": "organization",
    "-organization": "-organization",
    "department": "department",
    "-department": "-department",
    "provider_id": "providerId",
    "-provider_id": "-providerId",
    "postal_code": "postalCode",
    "-postal_code": "-postalCode",
    "city": "city",
    "-city": "-city",
    "state": "state",
    "-state": "-state",
    "country": "country",
    "-country": "-country",
    "start_date": "startDate",
    "-start_date": "-startDate",
    "expiry_date": "expiryDate",
    "-expiry_date": "-expiryDate",
    "subscription_end_date": "subscriptionEndDate",
    "-subscription_end_date": "-subscriptionEndDate",
    "contact": "contact",
    "-contact": "-contact",
    "coc": "coc",
    "-coc": "-coc",
    "status": "status",
    "-status": "-status",
    "public_key_algorithm": "publicKeyAlgorithm",
    "-public_key_algorithm": "-publicKeyAlgorithm",
    "public_key_size": "publicKeySize",
    "-public_key_size": "-publicKeySize",
    "fingerprint": "fingerprint",
    "-fingerprint": "-fingerprint",
    "process": "process",
    "-process": "-process",
}
