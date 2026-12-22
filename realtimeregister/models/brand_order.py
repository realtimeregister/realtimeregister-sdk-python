# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

BrandOrder = Union[Literal["handle", "-handle", "locale", "-locale", "hide_optional_terms", "-hide_optional_terms", "organization", "-organization", "postal_code", "-postal_code", "city", "-city", "state", "-state", "country", "-country", "contact_url", "-contact_url", "url", "-url", "email", "-email", "contact_email", "-contact_email", "reply_to_email", "-reply_to_email", "voice", "-voice", "fax", "-fax", "privacy_contact", "-privacy_contact", "abuse_contact", "-abuse_contact", "created_date", "-created_date", "updated_date", "-updated_date", "spf_invalid_since", "-spf_invalid_since", "dkim_invalid_since", "-dkim_invalid_since", "dkim_selector", "-dkim_selector"], OrderText]
"""How `list_brands` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "handle": "handle",
    "-handle": "-handle",
    "locale": "locale",
    "-locale": "-locale",
    "hide_optional_terms": "hideOptionalTerms",
    "-hide_optional_terms": "-hideOptionalTerms",
    "organization": "organization",
    "-organization": "-organization",
    "postal_code": "postalCode",
    "-postal_code": "-postalCode",
    "city": "city",
    "-city": "-city",
    "state": "state",
    "-state": "-state",
    "country": "country",
    "-country": "-country",
    "contact_url": "contactUrl",
    "-contact_url": "-contactUrl",
    "url": "url",
    "-url": "-url",
    "email": "email",
    "-email": "-email",
    "contact_email": "contactEmail",
    "-contact_email": "-contactEmail",
    "reply_to_email": "replyToEmail",
    "-reply_to_email": "-replyToEmail",
    "voice": "voice",
    "-voice": "-voice",
    "fax": "fax",
    "-fax": "-fax",
    "privacy_contact": "privacyContact",
    "-privacy_contact": "-privacyContact",
    "abuse_contact": "abuseContact",
    "-abuse_contact": "-abuseContact",
    "created_date": "createdDate",
    "-created_date": "-createdDate",
    "updated_date": "updatedDate",
    "-updated_date": "-updatedDate",
    "spf_invalid_since": "spfInvalidSince",
    "-spf_invalid_since": "-spfInvalidSince",
    "dkim_invalid_since": "dkimInvalidSince",
    "-dkim_invalid_since": "-dkimInvalidSince",
    "dkim_selector": "dkimSelector",
    "-dkim_selector": "-dkimSelector",
}
