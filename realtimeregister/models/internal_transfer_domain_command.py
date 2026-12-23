# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.approval_type import ApprovalType
from realtimeregister.models.command_billable import CommandBillable
from realtimeregister.models.command_zone import CommandZone
from realtimeregister.models.domain_command_key_data import DomainCommandKeyData
from realtimeregister.models.domain_contact import DomainContact
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class InternalTransferDomainCommand(BaseModel):
    """
    The command of a domain incomingInternalTransfer process.
    """ # noqa: E501
    billables: Optional[List[CommandBillable]] = Field(default=None, description="Acknowledgment of billables for this request")
    customer: Annotated[str, Field(min_length=3, strict=True, max_length=40)]
    registrant: Annotated[str, Field(min_length=3, strict=True, max_length=40)] = Field(description="The handle of the contact to use as registrant")
    contacts: Optional[List[DomainContact]] = None
    ns: Optional[Annotated[List[StrictStr], Field(max_length=13)]] = Field(default=None, description="List of name servers to use for the domain name")
    key_data: Optional[List[DomainCommandKeyData]] = Field(default=None, validation_alias="keyData", serialization_alias="keyData")
    zone: Optional[CommandZone] = None
    authcode: Optional[StrictStr] = None
    period: Optional[Annotated[int, Field(strict=True, ge=0)]] = Field(default=None, description="The registration period in months, validation is TLD specific")
    auto_renew: Optional[StrictBool] = Field(default=None, validation_alias="autoRenew", serialization_alias="autoRenew")
    privacy_protect: Optional[StrictBool] = Field(default=None, validation_alias="privacyProtect", serialization_alias="privacyProtect")
    designated_agent: Optional[ApprovalType] = Field(default=None, validation_alias="designatedAgent", serialization_alias="designatedAgent")
    __properties: ClassVar[List[str]] = ["billables", "customer", "registrant", "contacts", "ns", "keyData", "zone", "authcode", "period", "autoRenew", "privacyProtect", "designatedAgent"]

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
        """Create an instance of InternalTransferDomainCommand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in billables (list)
        _items = []
        if self.billables:
            for _item_billables in self.billables:
                _items.append(_item_billables.to_dict() if _item_billables is not None else None)
            _dict['billables'] = _items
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
        # override the default output from pydantic by calling `to_dict()` of zone
        if self.zone:
            _dict['zone'] = self.zone.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of InternalTransferDomainCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "billables": [CommandBillable.from_dict(_item) for _item in obj["billables"]] if obj.get("billables") is not None else None,
            "customer": obj.get("customer"),
            "registrant": obj.get("registrant"),
            "contacts": [DomainContact.from_dict(_item) for _item in obj["contacts"]] if obj.get("contacts") is not None else None,
            "ns": obj.get("ns"),
            "keyData": [DomainCommandKeyData.from_dict(_item) for _item in obj["keyData"]] if obj.get("keyData") is not None else None,
            "zone": CommandZone.from_dict(obj["zone"]) if obj.get("zone") is not None else None,
            "authcode": obj.get("authcode"),
            "period": obj.get("period"),
            "autoRenew": obj.get("autoRenew"),
            "privacyProtect": obj.get("privacyProtect"),
            "designatedAgent": obj.get("designatedAgent")
        }))
        return _obj


