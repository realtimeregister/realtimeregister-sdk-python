# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class ContactScope(str, OpenEnum):
    """
    The scope for the usage of a contact:
    * `REGISTRY` - The contact is stored at the registry
    * `REGISTRY_PARTIAL` - Part of the contact is stored at the registry
    * `REGISTRAR` - The contact is only stored at the registrar
    * `IGNORED` - The contact is not used

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    REGISTRY = 'REGISTRY'
    REGISTRY_PARTIAL = 'REGISTRY_PARTIAL'
    REGISTRAR = 'REGISTRAR'
    IGNORED = 'IGNORED'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of ContactScope from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

