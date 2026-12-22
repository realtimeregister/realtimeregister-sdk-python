# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class DnsService(str, OpenEnum):
    """
    The DNS service
    BASIC: Basic, free DNS
    PREMIUM: Premium DNS

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    BASIC = 'BASIC'
    PREMIUM = 'PREMIUM'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of DnsService from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

