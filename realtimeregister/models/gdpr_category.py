# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class GdprCategory(str, OpenEnum):
    """
    Categorization specific to GDPR compliance:
    * `EU_BASED` - The registry is based in the EU
    * `ADEQUACY` - The registry is in a country with an adequacy decision
    * `DATA_EXPORT` - Data is exported outside the EU
    * `UNKNOWN` - The category is not known

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    EU_BASED = 'EU_BASED'
    ADEQUACY = 'ADEQUACY'
    DATA_EXPORT = 'DATA_EXPORT'
    UNKNOWN = 'UNKNOWN'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of GdprCategory from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

