# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.ssl_dcv_validation_response import SslDcvValidationResponse
from realtimeregister.models.validation_status import ValidationStatus
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SslValidationResponse(BaseModel):
    """
    SslValidationResponse
    """ # noqa: E501
    organization: Optional[ValidationStatus] = None
    docs: Optional[ValidationStatus] = None
    voice: Optional[ValidationStatus] = None
    whois: Optional[ValidationStatus] = None
    agreement: Optional[ValidationStatus] = None
    dcv: Optional[List[SslDcvValidationResponse]] = None
    __properties: ClassVar[List[str]] = ["organization", "docs", "voice", "whois", "agreement", "dcv"]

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
        """Create an instance of SslValidationResponse from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in dcv (list)
        _items = []
        if self.dcv:
            for _item_dcv in self.dcv:
                _items.append(_item_dcv.to_dict() if _item_dcv is not None else None)
            _dict['dcv'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SslValidationResponse from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "organization": obj.get("organization"),
            "docs": obj.get("docs"),
            "voice": obj.get("voice"),
            "whois": obj.get("whois"),
            "agreement": obj.get("agreement"),
            "dcv": [SslDcvValidationResponse.from_dict(_item) for _item in obj["dcv"]] if obj.get("dcv") is not None else None
        }))
        return _obj


