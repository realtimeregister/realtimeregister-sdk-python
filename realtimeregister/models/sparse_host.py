# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.host_address import HostAddress
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseHost(BaseModel):
    """
    A host (name server).

    The shape a `fields` selection answers with: Host with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full Host and its guarantees back.
    """ # noqa: E501
    host_name: Optional[Annotated[str, Field(min_length=4, strict=True, max_length=255)]] = Field(default=None, description="The host name", validation_alias="hostName", serialization_alias="hostName")
    created_date: Optional[datetime] = Field(default=None, description="The date the host was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the host was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    addresses: Optional[List[HostAddress]] = Field(default=None, description="The IP addresses of the host, absent when it has none")
    __properties: ClassVar[List[str]] = ["hostName", "createdDate", "updatedDate", "addresses"]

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
        """Create an instance of SparseHost from a JSON string"""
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
        """Create an instance of SparseHost from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "hostName": obj.get("hostName"),
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "addresses": [HostAddress.from_dict(_item) for _item in obj["addresses"]] if obj.get("addresses") is not None else None
        }))
        return _obj


