# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class ProcessStatus(str, OpenEnum):
    """
    The status of the process:
    * `NEW` - New
    * `VALIDATED` - Validated
    * `RUNNING` - Running
    * `COMPLETED` - Completed
    * `INVALID` - Invalid
    * `CANCELLED` - Cancelled
    * `FAILED` - Failed
    * `IN_DOUBT` - In unresolved error state
    * `SCHEDULED` - Scheduled
    * `SUSPENDED` - Suspended

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    NEW = 'NEW'
    VALIDATED = 'VALIDATED'
    RUNNING = 'RUNNING'
    COMPLETED = 'COMPLETED'
    INVALID = 'INVALID'
    CANCELLED = 'CANCELLED'
    FAILED = 'FAILED'
    IN_DOUBT = 'IN_DOUBT'
    SCHEDULED = 'SCHEDULED'
    SUSPENDED = 'SUSPENDED'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of ProcessStatus from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

