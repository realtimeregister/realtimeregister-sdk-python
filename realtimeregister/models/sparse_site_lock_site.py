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
from realtimeregister.models.site_lock_add_on import SiteLockAddOn
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseSiteLockSite(BaseModel):
    """
    A SiteLock site

    The shape a `fields` selection answers with: SiteLockSite with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full SiteLockSite and its guarantees back.
    """ # noqa: E501
    created_date: Optional[datetime] = Field(default=None, description="The date the site was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the site was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    account: Optional[StrictStr] = Field(default=None, description="The username of the account the site belongs to")
    domain_name: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=255)]] = Field(default=None, description="The domain name of the site", validation_alias="domainName", serialization_alias="domainName")
    plan: Optional[StrictStr] = Field(default=None, description="The SiteLock plan of the site")
    renewal_date: Optional[datetime] = Field(default=None, description="The date the site is renewed", validation_alias="renewalDate", serialization_alias="renewalDate")
    add_ons: Optional[List[SiteLockAddOn]] = Field(default=None, description="The add-ons of the site", validation_alias="addOns", serialization_alias="addOns")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer handle the account belongs to")
    __properties: ClassVar[List[str]] = ["createdDate", "updatedDate", "account", "domainName", "plan", "renewalDate", "addOns", "customer"]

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
        """Create an instance of SparseSiteLockSite from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in add_ons (list)
        _items = []
        if self.add_ons:
            for _item_add_ons in self.add_ons:
                _items.append(_item_add_ons.to_dict() if _item_add_ons is not None else None)
            _dict['addOns'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseSiteLockSite from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "account": obj.get("account"),
            "domainName": obj.get("domainName"),
            "plan": obj.get("plan"),
            "renewalDate": obj.get("renewalDate"),
            "addOns": [SiteLockAddOn.from_dict(_item) for _item in obj["addOns"]] if obj.get("addOns") is not None else None,
            "customer": obj.get("customer")
        }))
        return _obj


