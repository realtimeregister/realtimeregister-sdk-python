# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

CustomerFields = Union[Literal["handle", "organization", "name", "gender", "address_line", "postal_code", "city", "state", "country", "email", "voice", "fax", "vat_number", "coc", "active", "created_date", "updated_date", "roles", "features", "default_privacy_protect_setting", "abuse_contact", "data_protection_officer", "gdpr_representative", "allow_internal_transfer", "auto_add_client_transfer_prohibited", "plesk_account", "webhook_settings", "permissions"], FieldText]
"""What a `fields` selection of `Customer` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "handle": "handle",
    "organization": "organization",
    "name": "name",
    "gender": "gender",
    "address_line": "addressLine",
    "postal_code": "postalCode",
    "city": "city",
    "state": "state",
    "country": "country",
    "email": "email",
    "voice": "voice",
    "fax": "fax",
    "vat_number": "vatNumber",
    "coc": "coc",
    "active": "active",
    "created_date": "createdDate",
    "updated_date": "updatedDate",
    "roles": "roles",
    "features": "features",
    "default_privacy_protect_setting": "defaultPrivacyProtectSetting",
    "abuse_contact": "abuseContact",
    "data_protection_officer": "dataProtectionOfficer",
    "gdpr_representative": "gdprRepresentative",
    "allow_internal_transfer": "allowInternalTransfer",
    "auto_add_client_transfer_prohibited": "autoAddClientTransferProhibited",
    "plesk_account": "pleskAccount",
    "webhook_settings": "webhookSettings",
    "permissions": "permissions",
}
