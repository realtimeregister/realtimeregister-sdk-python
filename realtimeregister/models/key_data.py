# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class KeyData(BaseModel):
    """
    DNSSEC key data.
    """ # noqa: E501
    flags: StrictInt = Field(description="The DNSSEC flags: * `256` - Zone Signing Key (ZSK) * `257` - Key Signing Key (KSK) ")
    protocol: StrictInt = Field(description="The DNSSEC protocol: * `3` - Next Secure v3 (NSEC3) ")
    algorithm: StrictInt = Field(description="The DNSSEC algorithm * `3` - DSA/SHA1 * `5` - RSA/SHA-1 * `6` - DSA-NSEC3-SHA1 * `7` - RSASHA1-NSEC3-SHA1 * `8` - RSA/SHA-256 * `10` - RSA/SHA-512 * `12` - GOST R 34.10-2001 * `13` - ECDSA Curve P-256 with SHA-256 * `14` - ECDSA Curve P-384 with SHA-384 * `15` - Ed25519 * `16` - Ed448 * `17` - SM2 signing algorithm with SM3 hashing algorithm * `23` - GOST R 34.10.2012 ")
    public_key: StrictStr = Field(description="The base64 encoded public key", validation_alias="publicKey", serialization_alias="publicKey")
    __properties: ClassVar[List[str]] = ["flags", "protocol", "algorithm", "publicKey"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


    def to_str(self) -> str:
        """Returns the string representation of the model using alias"""
        return pprint.pformat(self.model_dump(by_alias=True))

    def to_json(self) -> str:
        """Returns the JSON representation of the model using alias"""
        return json.dumps(to_jsonable_python(self.to_dict()))

    @classmethod
    def from_json(cls, json_str: str) -> Optional[Self]:
        """Create an instance of KeyData from a JSON string"""
        return cls.from_dict(json.loads(json_str))

    def to_dict(self) -> Dict[str, Any]:
        """Return the dictionary representation of the model using alias.

        This has the following differences from calling pydantic's
        `self.model_dump(by_alias=True)`:

        * `None` is only added to the output dict for nullable fields that
          were set at model initialization. Other fields with value `None`
          are ignored.
        """
        excluded_fields: Set[str] = set([
        ])

        _dict = self.model_dump(
            by_alias=True,
            exclude=excluded_fields,
            exclude_none=True,
        )
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of KeyData from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "flags": obj.get("flags"),
            "protocol": obj.get("protocol") if obj.get("protocol") is not None else 3,
            "algorithm": obj.get("algorithm"),
            "publicKey": obj.get("publicKey")
        }))
        return _obj


