# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class RecursiveType(str, OpenEnum):
    """
    The recursion type for recursive registry calls:
    * `NONE` - No recursion
    * `AUTHCODE` - No recursion, also no partial info when auth code is invalid
    * `ALL` - All (Hosts & Contacts)
    * `CONTACTS` - Contacts used on the domain are queried
    * `HOSTS` - Child hosts of the domain are queried

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    AUTHCODE = 'AUTHCODE'
    NONE = 'NONE'
    ALL = 'ALL'
    CONTACTS = 'CONTACTS'
    HOSTS = 'HOSTS'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of RecursiveType from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

