# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

SiteLockSiteOrder = Union[Literal["domain_name", "-domain_name", "created_date", "-created_date", "updated_date", "-updated_date", "renewal_date", "-renewal_date", "account", "-account", "plan", "-plan"], OrderText]
"""How `list_site_lock_sites` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "domain_name": "domainName",
    "-domain_name": "-domainName",
    "created_date": "createdDate",
    "-created_date": "-createdDate",
    "updated_date": "updatedDate",
    "-updated_date": "-updatedDate",
    "renewal_date": "renewalDate",
    "-renewal_date": "-renewalDate",
    "account": "account",
    "-account": "-account",
    "plan": "plan",
    "-plan": "-plan",
}
