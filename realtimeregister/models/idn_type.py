# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class IdnType(str, OpenEnum):
    """
    The IDN standard the TLD applies:
    * `IDNA2003` - IDNA2003
    * `IDNA2008` - IDNA2008
    * `UTS46` - UTS46
    * `UTS46_2003` - UTS46 in 2003 mode
    * `UTS46_2003_TRANSITIONAL` - UTS46 in 2003 transitional mode
    * `IDNT` - IDNT

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    IDNA2003 = 'IDNA2003'
    IDNA2008 = 'IDNA2008'
    UTS46 = 'UTS46'
    UTS46_2003 = 'UTS46_2003'
    UTS46_2003_TRANSITIONAL = 'UTS46_2003_TRANSITIONAL'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of IdnType from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

