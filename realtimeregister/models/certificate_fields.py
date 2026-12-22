# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

CertificateFields = Union[Literal["id", "provider", "contact", "customer", "validation_type", "certificate_type", "product", "csr", "domain_name", "organization", "department", "address_line", "city", "state", "postal_code", "country", "coc", "properties", "provider_id", "process", "expiry_date", "start_date", "subscription_end_date", "san", "status", "public_key_algorithm", "public_key_size", "certificate", "fingerprint"], FieldText]
"""What a `fields` selection of `Certificate` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "id": "id",
    "provider": "provider",
    "contact": "contact",
    "customer": "customer",
    "validation_type": "validationType",
    "certificate_type": "certificateType",
    "product": "product",
    "csr": "csr",
    "domain_name": "domainName",
    "organization": "organization",
    "department": "department",
    "address_line": "addressLine",
    "city": "city",
    "state": "state",
    "postal_code": "postalCode",
    "country": "country",
    "coc": "coc",
    "properties": "properties",
    "provider_id": "providerId",
    "process": "process",
    "expiry_date": "expiryDate",
    "start_date": "startDate",
    "subscription_end_date": "subscriptionEndDate",
    "san": "san",
    "status": "status",
    "public_key_algorithm": "publicKeyAlgorithm",
    "public_key_size": "publicKeySize",
    "certificate": "certificate",
    "fingerprint": "fingerprint",
}
