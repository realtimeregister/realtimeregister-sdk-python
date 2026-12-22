# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class ContactVerificationProof(str, OpenEnum):
    """
    Type of document provided as proof during contact validation.

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    LOG_RECORD = 'LOG_RECORD'
    ID_CARD = 'ID_CARD'
    PASSPORT = 'PASSPORT'
    POPULATION_REGISTER = 'POPULATION_REGISTER'
    RESIDENCE_PERMIT = 'RESIDENCE_PERMIT'
    DRIVERS_LICENCE = 'DRIVERS_LICENCE'
    COMPANY_REGISTER = 'COMPANY_REGISTER'
    COMPANY_STATEMENT = 'COMPANY_STATEMENT'
    BANK_ACCOUNT = 'BANK_ACCOUNT'
    ONLINE_PAYMENT_ACCOUNT = 'ONLINE_PAYMENT_ACCOUNT'
    UTILITY_ACCOUNT = 'UTILITY_ACCOUNT'
    BANK_STATEMENT = 'BANK_STATEMENT'
    TAX_STATEMENT = 'TAX_STATEMENT'
    ADDRESS_DATABASE = 'ADDRESS_DATABASE'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of ContactVerificationProof from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

