# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class HostStatus(str, OpenEnum):
    """
    Status of a host.

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    OK = 'OK'
    INACTIVE = 'INACTIVE'
    LINKED = 'LINKED'
    PENDING_CREATE = 'PENDING_CREATE'
    PENDING_TRANSFER = 'PENDING_TRANSFER'
    PENDING_UPDATE = 'PENDING_UPDATE'
    CLIENT_UPDATE_PROHIBITED = 'CLIENT_UPDATE_PROHIBITED'
    SERVER_UPDATE_PROHIBITED = 'SERVER_UPDATE_PROHIBITED'
    PENDING_DELETE = 'PENDING_DELETE'
    CLIENT_DELETE_PROHIBITED = 'CLIENT_DELETE_PROHIBITED'
    SERVER_DELETE_PROHIBITED = 'SERVER_DELETE_PROHIBITED'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of HostStatus from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

