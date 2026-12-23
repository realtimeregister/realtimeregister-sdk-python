# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

BrandFields = Union[Literal["customer", "handle", "organization", "address_line", "postal_code", "city", "state", "country", "email", "contact_email", "reply_to_email", "contact_url", "url", "voice", "fax", "privacy_contact", "created_date", "updated_date", "locale", "abuse_contact", "hide_optional_terms", "spf_invalid_since", "dkim_invalid_since", "missing_mail_record_since", "dkim_selector"], FieldText]
"""What a `fields` selection of `Brand` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "customer": "customer",
    "handle": "handle",
    "organization": "organization",
    "address_line": "addressLine",
    "postal_code": "postalCode",
    "city": "city",
    "state": "state",
    "country": "country",
    "email": "email",
    "contact_email": "contactEmail",
    "reply_to_email": "replyToEmail",
    "contact_url": "contactUrl",
    "url": "url",
    "voice": "voice",
    "fax": "fax",
    "privacy_contact": "privacyContact",
    "created_date": "createdDate",
    "updated_date": "updatedDate",
    "locale": "locale",
    "abuse_contact": "abuseContact",
    "hide_optional_terms": "hideOptionalTerms",
    "spf_invalid_since": "spfInvalidSince",
    "dkim_invalid_since": "dkimInvalidSince",
    "missing_mail_record_since": "missingMailRecordSince",
    "dkim_selector": "dkimSelector",
}
