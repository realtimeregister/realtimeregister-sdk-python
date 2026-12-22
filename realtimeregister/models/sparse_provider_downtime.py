# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.provider import Provider
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseProviderDowntime(BaseModel):
    """
    A scheduled provider downtime window

    The shape a `fields` selection answers with: ProviderDowntime with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full ProviderDowntime and its guarantees back.
    """ # noqa: E501
    id: Optional[StrictInt] = Field(default=None, description="The downtime ID")
    provider: Optional[Provider] = Field(default=None, description="The provider the downtime applies to")
    start_date: Optional[datetime] = Field(default=None, description="The start date of the downtime", validation_alias="startDate", serialization_alias="startDate")
    end_date: Optional[datetime] = Field(default=None, description="The end date of the downtime", validation_alias="endDate", serialization_alias="endDate")
    reason: Optional[StrictStr] = Field(default=None, description="Reason of downtime")
    __properties: ClassVar[List[str]] = ["id", "provider", "startDate", "endDate", "reason"]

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
        """Create an instance of SparseProviderDowntime from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of provider
        if self.provider:
            _dict['provider'] = self.provider.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseProviderDowntime from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "id": obj.get("id"),
            "provider": Provider.from_dict(obj["provider"]) if obj.get("provider") is not None else None,
            "startDate": obj.get("startDate"),
            "endDate": obj.get("endDate"),
            "reason": obj.get("reason")
        }))
        return _obj


