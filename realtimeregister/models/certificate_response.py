# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.ssl_validation_response import SslValidationResponse
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class CertificateResponse(BaseModel):
    """
    A requested, renewed or reissued certificate.
    """ # noqa: E501
    validations: Optional[SslValidationResponse] = None
    requires_attention: Optional[StrictBool] = Field(default=None, validation_alias="requiresAttention", serialization_alias="requiresAttention")
    one_time_link: Optional[StrictStr] = Field(default=None, validation_alias="oneTimeLink", serialization_alias="oneTimeLink")
    common_name: Optional[StrictStr] = Field(default=None, validation_alias="commonName", serialization_alias="commonName")
    provider_id: Optional[StrictStr] = Field(default=None, validation_alias="providerId", serialization_alias="providerId")
    certificate_id: Optional[StrictInt] = Field(default=None, validation_alias="certificateId", serialization_alias="certificateId")
    __properties: ClassVar[List[str]] = ["validations", "requiresAttention", "oneTimeLink", "commonName", "providerId", "certificateId"]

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
        """Create an instance of CertificateResponse from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of validations
        if self.validations:
            _dict['validations'] = self.validations.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of CertificateResponse from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "validations": SslValidationResponse.from_dict(obj["validations"]) if obj.get("validations") is not None else None,
            "requiresAttention": obj.get("requiresAttention"),
            "oneTimeLink": obj.get("oneTimeLink"),
            "commonName": obj.get("commonName"),
            "providerId": obj.get("providerId"),
            "certificateId": obj.get("certificateId")
        }))
        return _obj


