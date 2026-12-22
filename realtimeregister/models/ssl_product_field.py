# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class SslProductField(str, OpenEnum):
    """
    A field that may be required or optional when ordering an SSL product.

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    DCV = 'dcv'
    ADDRESS = 'address'
    POSTALCODE = 'postalCode'
    SAN = 'san'
    APPROVER = 'approver'
    ORGANIZATION = 'organization'
    DEPARTMENT = 'department'
    CITY = 'city'
    COC = 'coc'
    SAEMAIL = 'saEmail'
    COUNTRY = 'country'
    STATE = 'state'
    DOMAINNAME = 'domainName'
    AUTHKEY = 'authKey'
    UNIQUEVALUE = 'uniqueValue'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of SslProductField from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

