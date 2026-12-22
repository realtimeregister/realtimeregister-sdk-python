# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class DnsRecordType(str, OpenEnum):
    """
    Type of a DNS resource record.

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    A = 'A'
    MX = 'MX'
    CNAME = 'CNAME'
    AAAA = 'AAAA'
    URL = 'URL'
    MBOXFW = 'MBOXFW'
    HINFO = 'HINFO'
    NAPTR = 'NAPTR'
    NS = 'NS'
    SPF = 'SPF'
    SRV = 'SRV'
    TXT = 'TXT'
    SOA = 'SOA'
    CAA = 'CAA'
    TLSA = 'TLSA'
    ALIAS = 'ALIAS'
    DNSKEY = 'DNSKEY'
    CERT = 'CERT'
    DS = 'DS'
    LOC = 'LOC'
    SSHFP = 'SSHFP'
    URI = 'URI'
    HTTPS = 'HTTPS'
    OPENPGPKEY = 'OPENPGPKEY'
    SVCB = 'SVCB'
    SMIMEA = 'SMIMEA'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of DnsRecordType from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

