# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class CustomerFeature(str, OpenEnum):
    """
    A feature that can be enabled for a customer

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    DOMAIN_ADD_PERIOD = 'DOMAIN_ADD_PERIOD'
    DOMAIN_RENEW_PERIOD = 'DOMAIN_RENEW_PERIOD'
    DOMAIN_AUTO_RENEW_PERIOD = 'DOMAIN_AUTO_RENEW_PERIOD'
    DOMAIN_TRANSFER_PERIOD = 'DOMAIN_TRANSFER_PERIOD'
    DOMAIN_EXCLUDE_PARKING = 'DOMAIN_EXCLUDE_PARKING'
    DOMAIN_EXCLUDE_AFTERMARKET = 'DOMAIN_EXCLUDE_AFTERMARKET'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of CustomerFeature from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

