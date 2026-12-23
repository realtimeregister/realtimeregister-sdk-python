# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import json

from realtimeregister.tolerance import OpenEnum
from typing_extensions import Self


class CertificateFormat(str, OpenEnum):
    """
    The format to download the certificate in:
    * `ZIP` - A zip archive holding the certificate and its chain, one directory per server type
    * `CRT` - The certificate as PEM text
    * `CSR` - The certificate signing request as PEM text
    * `PKCS7` - The certificate and its chain as a PKCS#7 container in PEM text
    * `CA` - A json array of {Filename, Certificate} entries holding the chain
    * `CA_BUNDLE` - The chain as PEM text
    * `FULLCHAIN` - The certificate followed by its chain as PEM text

    A value the api sends that this client does not know yet reads as a member of its
    own, which keeps the value and has `is_known` False.
    """

    ZIP = 'ZIP'
    CRT = 'CRT'
    CSR = 'CSR'
    PKCS7 = 'PKCS7'
    CA = 'CA'
    CA_BUNDLE = 'CA_BUNDLE'
    FULLCHAIN = 'FULLCHAIN'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of CertificateFormat from a JSON string"""
        # no tolerant scope here: this is a public parser a caller can reach with their own
        # input, and a typo must stay a ValueError. Reading an answer opens the scope itself
        return cls(json.loads(json_str))

