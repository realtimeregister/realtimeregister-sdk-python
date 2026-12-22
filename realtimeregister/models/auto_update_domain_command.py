# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.domain_command_ds_data import DomainCommandDsData
from realtimeregister.models.domain_command_key_data import DomainCommandKeyData
from realtimeregister.models.domain_contact import DomainContact
from realtimeregister.models.domain_status import DomainStatus
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class AutoUpdateDomainCommand(BaseModel):
    """
    The command of a domain autoUpdate process.
    """ # noqa: E501
    registrant: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = None
    contacts: Optional[List[DomainContact]] = None
    ns: Optional[Annotated[List[StrictStr], Field(max_length=13)]] = Field(default=None, description="List of name servers to use for the domain name")
    key_data: Optional[List[DomainCommandKeyData]] = Field(default=None, validation_alias="keyData", serialization_alias="keyData")
    ds_data: Optional[List[DomainCommandDsData]] = Field(default=None, validation_alias="dsData", serialization_alias="dsData")
    authcode: Optional[StrictStr] = None
    status: Optional[Annotated[List[DomainStatus], Field(min_length=1)]] = None
    auto_renew: Optional[StrictBool] = Field(default=None, validation_alias="autoRenew", serialization_alias="autoRenew")
    auto_renew_period: Optional[Annotated[int, Field(strict=True, ge=1)]] = Field(default=None, description="Auto renewal period in months", validation_alias="autoRenewPeriod", serialization_alias="autoRenewPeriod")
    __properties: ClassVar[List[str]] = ["registrant", "contacts", "ns", "keyData", "dsData", "authcode", "status", "autoRenew", "autoRenewPeriod"]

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
        """Create an instance of AutoUpdateDomainCommand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in contacts (list)
        _items = []
        if self.contacts:
            for _item_contacts in self.contacts:
                _items.append(_item_contacts.to_dict() if _item_contacts is not None else None)
            _dict['contacts'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in key_data (list)
        _items = []
        if self.key_data:
            for _item_key_data in self.key_data:
                _items.append(_item_key_data.to_dict() if _item_key_data is not None else None)
            _dict['keyData'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in ds_data (list)
        _items = []
        if self.ds_data:
            for _item_ds_data in self.ds_data:
                _items.append(_item_ds_data.to_dict() if _item_ds_data is not None else None)
            _dict['dsData'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of AutoUpdateDomainCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "registrant": obj.get("registrant"),
            "contacts": [DomainContact.from_dict(_item) for _item in obj["contacts"]] if obj.get("contacts") is not None else None,
            "ns": obj.get("ns"),
            "keyData": [DomainCommandKeyData.from_dict(_item) for _item in obj["keyData"]] if obj.get("keyData") is not None else None,
            "dsData": [DomainCommandDsData.from_dict(_item) for _item in obj["dsData"]] if obj.get("dsData") is not None else None,
            "authcode": obj.get("authcode"),
            "status": obj.get("status"),
            "autoRenew": obj.get("autoRenew"),
            "autoRenewPeriod": obj.get("autoRenewPeriod")
        }))
        return _obj


