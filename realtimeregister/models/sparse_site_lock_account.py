# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.sparse_site_lock_site import SparseSiteLockSite
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseSiteLockAccount(BaseModel):
    """
    A SiteLock account

    The shape a `fields` selection answers with: SiteLockAccount with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full SiteLockAccount and its guarantees back.
    """ # noqa: E501
    created_date: Optional[datetime] = Field(default=None, description="The date the account was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the account was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer the account belongs to")
    brand: Optional[StrictStr] = Field(default=None, description="The brand the account belongs to, absent on some older accounts")
    username: Optional[StrictStr] = Field(default=None, description="The username of the account")
    sites: Optional[List[SparseSiteLockSite]] = Field(default=None, description="The sites of the account")
    __properties: ClassVar[List[str]] = ["createdDate", "updatedDate", "customer", "brand", "username", "sites"]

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
        """Create an instance of SparseSiteLockAccount from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in sites (list)
        _items = []
        if self.sites:
            for _item_sites in self.sites:
                _items.append(_item_sites.to_dict() if _item_sites is not None else None)
            _dict['sites'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseSiteLockAccount from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "customer": obj.get("customer"),
            "brand": obj.get("brand"),
            "username": obj.get("username"),
            "sites": [SparseSiteLockSite.from_dict(_item) for _item in obj["sites"]] if obj.get("sites") is not None else None
        }))
        return _obj


