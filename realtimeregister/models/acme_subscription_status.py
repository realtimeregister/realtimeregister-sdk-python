# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class AcmeSubscriptionStatus(str, OpenEnum):
    """
    The status of the ACME subscription
    * `ACTIVE` - ACME subscription is active
    * `SUSPENDED` - ACME subscription is suspended
    * `PENDING_ORGANIZATION_VALIDATION` - ACME subscription is pending completion of organization validation
    * `REVOKED` - ACME subscription is revoked

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    ACTIVE = 'ACTIVE'
    SUSPENDED = 'SUSPENDED'
    PENDING_ORGANIZATION_VALIDATION = 'PENDING_ORGANIZATION_VALIDATION'
    REVOKED = 'REVOKED'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of AcmeSubscriptionStatus from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

