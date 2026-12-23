# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.host_address_info import HostAddressInfo
from realtimeregister.models.host_status import HostStatus
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class HostInfo(BaseModel):
    """
    A host as known at the registry
    """ # noqa: E501
    host_name: StrictStr = Field(description="The host name", validation_alias="hostName", serialization_alias="hostName")
    addresses: Optional[List[HostAddressInfo]] = Field(default=None, description="The IP addresses of the host")
    created_date: Optional[datetime] = Field(default=None, description="The date the host was created, when the registry returns it", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the host was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    status: Optional[List[HostStatus]] = Field(default=None, description="The status of the host")
    superordinate_domain: Optional[StrictStr] = Field(default=None, description="The superordinate domain of the host", validation_alias="superordinateDomain", serialization_alias="superordinateDomain")
    __properties: ClassVar[List[str]] = ["hostName", "addresses", "createdDate", "updatedDate", "status", "superordinateDomain"]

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
        """Create an instance of HostInfo from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in addresses (list)
        _items = []
        if self.addresses:
            for _item_addresses in self.addresses:
                _items.append(_item_addresses.to_dict() if _item_addresses is not None else None)
            _dict['addresses'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of HostInfo from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "hostName": obj.get("hostName"),
            "addresses": [HostAddressInfo.from_dict(_item) for _item in obj["addresses"]] if obj.get("addresses") is not None else None,
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "status": obj.get("status"),
            "superordinateDomain": obj.get("superordinateDomain")
        }))
        return _obj


