# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class DomainStatus(str, OpenEnum):
    """
    The domain status:
    * `OK` - Ok
    * `INACTIVE` - Inactive
    * `PENDING_TRANSFER` - Pending transfer
    * `PENDING_RENEW` - Pending renew
    * `PENDING_UPDATE` - Pending update
    * `DELETE_REQUESTED` - Delete requested
    * `PENDING_DELETE` - Pending delete
    * `ADD_PERIOD` - Add period
    * `RENEW_PERIOD` - Renew period
    * `AUTO_RENEW_PERIOD` - Auto renew period
    * `TRANSFER_PERIOD` - Transfer period
    * `REDEMPTION_PERIOD` - Redemption period
    * `PENDING_RESTORE` - Pending restore
    * `CLIENT_HOLD` - Client hold
    * `CLIENT_DELETE_PROHIBITED` - Client delete prohibited
    * `CLIENT_UPDATE_PROHIBITED` - Client update prohibited
    * `CLIENT_RENEW_PROHIBITED` - Client renew prohibited
    * `CLIENT_TRANSFER_PROHIBITED` - Client transfer prohibited
    * `REGISTRAR_HOLD` - Registrar hold
    * `REGISTRAR_DELETE_PROHIBITED` - Registrar delete prohibited
    * `REGISTRAR_UPDATE_PROHIBITED` - Registrar update prohibited
    * `REGISTRAR_RENEW_PROHIBITED` - Registrar renew prohibited
    * `REGISTRAR_TRANSFER_PROHIBITED` - Registrar transfer prohibited
    * `SERVER_HOLD` - Server hold
    * `SERVER_DELETE_PROHIBITED` - Server delete prohibited
    * `SERVER_UPDATE_PROHIBITED` - Server update prohibited
    * `SERVER_RENEW_PROHIBITED` - Server renew prohibited
    * `SERVER_TRANSFER_PROHIBITED` - Server transfer prohibited
    * `PENDING_VALIDATION` - Domain pending registrant validation
    * `PRIVACY_PROTECT_PROHIBITED` - Privacy protect prohibited
    * `EXPIRED` - Domain has expired
    * `IRTPC_TRANSFER_PROHIBITED` - Transfer prohibited due to IRTP-C

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    OK = 'OK'
    INACTIVE = 'INACTIVE'
    PENDING_TRANSFER = 'PENDING_TRANSFER'
    CLIENT_TRANSFER_PROHIBITED = 'CLIENT_TRANSFER_PROHIBITED'
    SERVER_TRANSFER_PROHIBITED = 'SERVER_TRANSFER_PROHIBITED'
    REGISTRAR_TRANSFER_PROHIBITED = 'REGISTRAR_TRANSFER_PROHIBITED'
    PENDING_RENEW = 'PENDING_RENEW'
    CLIENT_RENEW_PROHIBITED = 'CLIENT_RENEW_PROHIBITED'
    SERVER_RENEW_PROHIBITED = 'SERVER_RENEW_PROHIBITED'
    REGISTRAR_RENEW_PROHIBITED = 'REGISTRAR_RENEW_PROHIBITED'
    PENDING_UPDATE = 'PENDING_UPDATE'
    CLIENT_UPDATE_PROHIBITED = 'CLIENT_UPDATE_PROHIBITED'
    SERVER_UPDATE_PROHIBITED = 'SERVER_UPDATE_PROHIBITED'
    REGISTRAR_UPDATE_PROHIBITED = 'REGISTRAR_UPDATE_PROHIBITED'
    CLIENT_HOLD = 'CLIENT_HOLD'
    SERVER_HOLD = 'SERVER_HOLD'
    REGISTRAR_HOLD = 'REGISTRAR_HOLD'
    DELETE_REQUESTED = 'DELETE_REQUESTED'
    ADD_PERIOD = 'ADD_PERIOD'
    AUTO_RENEW_PERIOD = 'AUTO_RENEW_PERIOD'
    RENEW_PERIOD = 'RENEW_PERIOD'
    TRANSFER_PERIOD = 'TRANSFER_PERIOD'
    REDEMPTION_PERIOD = 'REDEMPTION_PERIOD'
    PENDING_RESTORE = 'PENDING_RESTORE'
    PENDING_DELETE = 'PENDING_DELETE'
    CLIENT_DELETE_PROHIBITED = 'CLIENT_DELETE_PROHIBITED'
    SERVER_DELETE_PROHIBITED = 'SERVER_DELETE_PROHIBITED'
    REGISTRAR_DELETE_PROHIBITED = 'REGISTRAR_DELETE_PROHIBITED'
    PENDING_VALIDATION = 'PENDING_VALIDATION'
    PRIVACY_PROTECT_PROHIBITED = 'PRIVACY_PROTECT_PROHIBITED'
    EXPIRED = 'EXPIRED'
    IRTPC_TRANSFER_PROHIBITED = 'IRTPC_TRANSFER_PROHIBITED'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of DomainStatus from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

