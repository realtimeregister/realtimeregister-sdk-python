# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.ds_data_info import DsDataInfo
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class KeyDataInfo(BaseModel):
    """
    DNSSEC key data as known at the registry
    """ # noqa: E501
    flags: Optional[StrictInt] = Field(default=None, description="The DNSSEC flags")
    protocol: Optional[StrictInt] = Field(default=None, description="The DNSSEC protocol")
    algorithm: Optional[StrictInt] = Field(default=None, description="The DNSSEC algorithm")
    public_key: Optional[StrictStr] = Field(default=None, description="The base64 encoded public key", validation_alias="publicKey", serialization_alias="publicKey")
    ds_data: Optional[DsDataInfo] = Field(default=None, description="The DS data record corresponding to this key", validation_alias="dsData", serialization_alias="dsData")
    __properties: ClassVar[List[str]] = ["flags", "protocol", "algorithm", "publicKey", "dsData"]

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
        """Create an instance of KeyDataInfo from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of ds_data
        if self.ds_data:
            _dict['dsData'] = self.ds_data.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of KeyDataInfo from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "flags": obj.get("flags"),
            "protocol": obj.get("protocol"),
            "algorithm": obj.get("algorithm"),
            "publicKey": obj.get("publicKey"),
            "dsData": DsDataInfo.from_dict(obj["dsData"]) if obj.get("dsData") is not None else None
        }))
        return _obj


