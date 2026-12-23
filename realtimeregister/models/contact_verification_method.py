# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class ContactVerificationMethod(str, OpenEnum):
    """
    Method used to validate a contact.

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    REACHABILITY = 'REACHABILITY'
    ELECTRONIC_DOCUMENT = 'ELECTRONIC_DOCUMENT'
    PHYSICAL_DOCUMENT = 'PHYSICAL_DOCUMENT'
    EID_AUTH = 'EID_AUTH'
    TRANSACTION = 'TRANSACTION'
    DATA = 'DATA'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of ContactVerificationMethod from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

