# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class BillableAction(str, OpenEnum):
    """
    BillableAction

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    CREATE = 'CREATE'
    TRANSFER = 'TRANSFER'
    RENEW = 'RENEW'
    RESTORE = 'RESTORE'
    TRANSFER_RESTORE = 'TRANSFER_RESTORE'
    UPDATE = 'UPDATE'
    REGISTRANT_CHANGE = 'REGISTRANT_CHANGE'
    PRIVACY_PROTECT = 'PRIVACY_PROTECT'
    LOCAL_CONTACT = 'LOCAL_CONTACT'
    NEGATIVE_MARKUP = 'NEGATIVE_MARKUP'
    REQUEST = 'REQUEST'
    EXTRA_WILDCARD = 'EXTRA_WILDCARD'
    EXTRA_DOMAIN = 'EXTRA_DOMAIN'
    REGISTRY_LOCK = 'REGISTRY_LOCK'
    EXTRA_USER = 'EXTRA_USER'
    EXTRA_BRAND = 'EXTRA_BRAND'
    EXTRA_RECORDS = 'EXTRA_RECORDS'
    ROUNDING_REMAINDER = 'ROUNDING_REMAINDER'
    DOMAIN = 'DOMAIN'
    WILDCARD = 'WILDCARD'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of BillableAction from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

