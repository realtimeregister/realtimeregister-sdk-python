# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class TldFeature(str, OpenEnum):
    """
    A feature supported for the TLD:
    * `CREATE` - Create is supported for the TLD
    * `RENEW` - Explicit renew is supported by the registry. For registries that do not support explicit renewal we allow domains to be renewed up to one month in advance of expiry.
    * `TRANSFER` - Transfer is supported for the TLD
    * `RESTORE` - Restore is supported for the TLD
    * `UPDATE` - Update is supported for the TLD
    * `PRIVACY_PROTECT` - Privacy protect is supported for the TLD
    * `PUSH_TRANSFER` - Push transfer is supported for the TLD
    * `LOCAL_CONTACT` - A local contact is available for the TLD
    * `REGISTRY_LOCK` - Registry lock is supported for the TLD
    * `DELETE` - Delete is supported for the TLD

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    CREATE = 'CREATE'
    RENEW = 'RENEW'
    TRANSFER = 'TRANSFER'
    RESTORE = 'RESTORE'
    UPDATE = 'UPDATE'
    PRIVACY_PROTECT = 'PRIVACY_PROTECT'
    PUSH_TRANSFER = 'PUSH_TRANSFER'
    LOCAL_CONTACT = 'LOCAL_CONTACT'
    REGISTRY_LOCK = 'REGISTRY_LOCK'
    DELETE = 'DELETE'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of TldFeature from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

