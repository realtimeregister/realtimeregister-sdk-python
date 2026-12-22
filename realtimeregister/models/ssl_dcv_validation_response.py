# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.caa_record_status import CaaRecordStatus
from realtimeregister.models.dcv_type import DcvType
from realtimeregister.models.dns_record_type import DnsRecordType
from realtimeregister.models.risk_status import RiskStatus
from realtimeregister.models.validation_status import ValidationStatus
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SslDcvValidationResponse(BaseModel):
    """
    SslDcvValidationResponse
    """ # noqa: E501
    common_name: Optional[StrictStr] = Field(default=None, validation_alias="commonName", serialization_alias="commonName")
    type: Optional[DcvType] = None
    email: Optional[StrictStr] = None
    status: Optional[ValidationStatus] = None
    dns_record: Optional[StrictStr] = Field(default=None, validation_alias="dnsRecord", serialization_alias="dnsRecord")
    dns_type: Optional[DnsRecordType] = Field(default=None, validation_alias="dnsType", serialization_alias="dnsType")
    dns_contents: Optional[StrictStr] = Field(default=None, validation_alias="dnsContents", serialization_alias="dnsContents")
    file_location: Optional[StrictStr] = Field(default=None, validation_alias="fileLocation", serialization_alias="fileLocation")
    file_contents: Optional[StrictStr] = Field(default=None, validation_alias="fileContents", serialization_alias="fileContents")
    caa_record_status: Optional[CaaRecordStatus] = Field(default=None, validation_alias="caaRecordStatus", serialization_alias="caaRecordStatus")
    risk_status: Optional[RiskStatus] = Field(default=None, validation_alias="riskStatus", serialization_alias="riskStatus")
    __properties: ClassVar[List[str]] = ["commonName", "type", "email", "status", "dnsRecord", "dnsType", "dnsContents", "fileLocation", "fileContents", "caaRecordStatus", "riskStatus"]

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
        """Create an instance of SslDcvValidationResponse from a JSON string"""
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
        """Create an instance of SslDcvValidationResponse from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "commonName": obj.get("commonName"),
            "type": obj.get("type"),
            "email": obj.get("email"),
            "status": obj.get("status"),
            "dnsRecord": obj.get("dnsRecord"),
            "dnsType": obj.get("dnsType"),
            "dnsContents": obj.get("dnsContents"),
            "fileLocation": obj.get("fileLocation"),
            "fileContents": obj.get("fileContents"),
            "caaRecordStatus": obj.get("caaRecordStatus"),
            "riskStatus": obj.get("riskStatus")
        }))
        return _obj


