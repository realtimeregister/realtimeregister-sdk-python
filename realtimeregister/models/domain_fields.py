# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

DomainFields = Union[Literal["domain_name", "contacts", "key_data", "ds_data", "roid", "status", "authcode", "created_date", "last_wdrp_notification_date", "last_errp_notification_date", "updated_date", "expiry_date", "language_code", "auto_renew", "privacy_contact_id", "auto_renew_period", "premium_category", "zone", "registrant", "ns", "child_hosts", "registry_account", "registry", "customer", "privacy_protect", "premium", "gateway"], FieldText]
"""What a `fields` selection of `Domain` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "domain_name": "domainName",
    "contacts": "contacts",
    "key_data": "keyData",
    "ds_data": "dsData",
    "roid": "roid",
    "status": "status",
    "authcode": "authcode",
    "created_date": "createdDate",
    "last_wdrp_notification_date": "lastWdrpNotificationDate",
    "last_errp_notification_date": "lastErrpNotificationDate",
    "updated_date": "updatedDate",
    "expiry_date": "expiryDate",
    "language_code": "languageCode",
    "auto_renew": "autoRenew",
    "privacy_contact_id": "privacyContactId",
    "auto_renew_period": "autoRenewPeriod",
    "premium_category": "premiumCategory",
    "zone": "zone",
    "registrant": "registrant",
    "ns": "ns",
    "child_hosts": "childHosts",
    "registry_account": "registryAccount",
    "registry": "registry",
    "customer": "customer",
    "privacy_protect": "privacyProtect",
    "premium": "premium",
    "gateway": "gateway",
}
