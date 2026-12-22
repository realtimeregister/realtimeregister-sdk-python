# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.public_key_algorithm import PublicKeyAlgorithm
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class CsrInfoResponse(BaseModel):
    """
    The decoded contents of a Certificate Signing Request.
    """ # noqa: E501
    subject: Optional[StrictStr] = None
    country: Optional[StrictStr] = None
    state: Optional[StrictStr] = None
    locality: Optional[StrictStr] = None
    organization: Optional[StrictStr] = None
    organizational_unit: Optional[StrictStr] = Field(default=None, validation_alias="organizationalUnit", serialization_alias="organizationalUnit")
    common_name: Optional[StrictStr] = Field(default=None, validation_alias="commonName", serialization_alias="commonName")
    public_key_size: Optional[StrictInt] = Field(default=None, description="The public key size, in bits", validation_alias="publicKeySize", serialization_alias="publicKeySize")
    public_key_algorithm: Optional[PublicKeyAlgorithm] = Field(default=None, validation_alias="publicKeyAlgorithm", serialization_alias="publicKeyAlgorithm")
    street: Optional[List[StrictStr]] = None
    postal_code: Optional[StrictStr] = Field(default=None, validation_alias="postalCode", serialization_alias="postalCode")
    email_address: Optional[StrictStr] = Field(default=None, validation_alias="emailAddress", serialization_alias="emailAddress")
    alt_names: Optional[List[StrictStr]] = Field(default=None, validation_alias="altNames", serialization_alias="altNames")
    md5: Optional[StrictStr] = None
    sha256: Optional[StrictStr] = None
    __properties: ClassVar[List[str]] = ["subject", "country", "state", "locality", "organization", "organizationalUnit", "commonName", "publicKeySize", "publicKeyAlgorithm", "street", "postalCode", "emailAddress", "altNames", "md5", "sha256"]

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
        """Create an instance of CsrInfoResponse from a JSON string"""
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
        """Create an instance of CsrInfoResponse from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "subject": obj.get("subject"),
            "country": obj.get("country"),
            "state": obj.get("state"),
            "locality": obj.get("locality"),
            "organization": obj.get("organization"),
            "organizationalUnit": obj.get("organizationalUnit"),
            "commonName": obj.get("commonName"),
            "publicKeySize": obj.get("publicKeySize"),
            "publicKeyAlgorithm": obj.get("publicKeyAlgorithm"),
            "street": obj.get("street"),
            "postalCode": obj.get("postalCode"),
            "emailAddress": obj.get("emailAddress"),
            "altNames": obj.get("altNames"),
            "md5": obj.get("md5"),
            "sha256": obj.get("sha256")
        }))
        return _obj


