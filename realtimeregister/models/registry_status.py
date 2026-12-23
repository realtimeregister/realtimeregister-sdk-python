# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class RegistryStatus(str, OpenEnum):
    """
    RegistryStatus

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    CLIENT_APPROVED = 'CLIENT_APPROVED'
    CLIENT_CANCELLED = 'CLIENT_CANCELLED'
    CLIENT_REJECTED = 'CLIENT_REJECTED'
    SERVER_REJECTED = 'SERVER_REJECTED'
    PENDING = 'PENDING'
    SERVER_APPROVED = 'SERVER_APPROVED'
    SERVER_CANCELLED = 'SERVER_CANCELLED'
    APPROVAL_REQUIRED = 'APPROVAL_REQUIRED'
    APPROVAL_REQUESTED = 'APPROVAL_REQUESTED'
    COMPLETED = 'COMPLETED'
    FAILED = 'FAILED'
    CANCELLED = 'CANCELLED'
    RESTORE_REPORT_REQUIRED = 'RESTORE_REPORT_REQUIRED'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of RegistryStatus from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

