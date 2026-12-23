# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class RenewalOnTransfer(str, OpenEnum):
    """
    Indicates if a renewal is charged when a transfer is initiated:
    * `RENEW_UNLESS_GRACE` - A renewal is charged unless the domain is in a grace period
    * `NEW_PERIOD` - A new period is added and charged
    * `NO_CHANGE` - The expiry date does not change and nothing is charged
    * `RENEWAL` - A renewal is always charged

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    RENEW_UNLESS_GRACE = 'RENEW_UNLESS_GRACE'
    NEW_PERIOD = 'NEW_PERIOD'
    NO_CHANGE = 'NO_CHANGE'
    RENEWAL = 'RENEWAL'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of RenewalOnTransfer from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

