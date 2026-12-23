# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SyncDomainCommand(BaseModel):
    """
    The command of a domain sync process.
    """ # noqa: E501
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = None
    registry_name: Optional[StrictStr] = Field(default=None, validation_alias="registryName", serialization_alias="registryName")
    registry_account_login_name: Optional[StrictStr] = Field(default=None, validation_alias="registryAccountLoginName", serialization_alias="registryAccountLoginName")
    expiry_date: Optional[datetime] = Field(default=None, validation_alias="expiryDate", serialization_alias="expiryDate")
    registry_account_contact_id: Optional[StrictStr] = Field(default=None, validation_alias="registryAccountContactId", serialization_alias="registryAccountContactId")
    allow_delete_unregistered_domains: Optional[StrictBool] = Field(default=None, validation_alias="allowDeleteUnregisteredDomains", serialization_alias="allowDeleteUnregisteredDomains")
    registrant: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = None
    privacy_protect: Optional[StrictBool] = Field(default=None, validation_alias="privacyProtect", serialization_alias="privacyProtect")
    brand: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = None
    redemption_period_end_date: Optional[datetime] = Field(default=None, validation_alias="redemptionPeriodEndDate", serialization_alias="redemptionPeriodEndDate")
    pending_delete_period_end_date: Optional[datetime] = Field(default=None, validation_alias="pendingDeletePeriodEndDate", serialization_alias="pendingDeletePeriodEndDate")
    auto_renew: Optional[StrictBool] = Field(default=None, validation_alias="autoRenew", serialization_alias="autoRenew")
    __properties: ClassVar[List[str]] = ["customer", "registryName", "registryAccountLoginName", "expiryDate", "registryAccountContactId", "allowDeleteUnregisteredDomains", "registrant", "privacyProtect", "brand", "redemptionPeriodEndDate", "pendingDeletePeriodEndDate", "autoRenew"]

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
        """Create an instance of SyncDomainCommand from a JSON string"""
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
        """Create an instance of SyncDomainCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "customer": obj.get("customer"),
            "registryName": obj.get("registryName"),
            "registryAccountLoginName": obj.get("registryAccountLoginName"),
            "expiryDate": obj.get("expiryDate"),
            "registryAccountContactId": obj.get("registryAccountContactId"),
            "allowDeleteUnregisteredDomains": obj.get("allowDeleteUnregisteredDomains"),
            "registrant": obj.get("registrant"),
            "privacyProtect": obj.get("privacyProtect"),
            "brand": obj.get("brand"),
            "redemptionPeriodEndDate": obj.get("redemptionPeriodEndDate"),
            "pendingDeletePeriodEndDate": obj.get("pendingDeletePeriodEndDate"),
            "autoRenew": obj.get("autoRenew")
        }))
        return _obj


