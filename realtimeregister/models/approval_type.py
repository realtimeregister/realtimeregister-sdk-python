# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class ApprovalType(str, OpenEnum):
    """
    Indicates for whom you are acting as a designated agent:
    * `NONE` - Not acting as designated agent
    * `OLD` - Designated agent for the old registrant
    * `NEW` - Designated agent for the new registrant
    * `BOTH` - Designated agent for both the old and the new registrant

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    NONE = 'NONE'
    OLD = 'OLD'
    NEW = 'NEW'
    BOTH = 'BOTH'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of ApprovalType from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

