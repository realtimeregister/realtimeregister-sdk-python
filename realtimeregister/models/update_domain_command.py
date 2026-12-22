# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.approval_type import ApprovalType
from realtimeregister.models.command_billable import CommandBillable
from realtimeregister.models.domain_contact import DomainContact
from realtimeregister.models.domain_status import DomainStatus
from realtimeregister.models.ds_data import DsData
from realtimeregister.models.key_data import KeyData
from realtimeregister.models.update_domain_command_zone import UpdateDomainCommandZone
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class UpdateDomainCommand(BaseModel):
    """
    Command to update a domain.
    """ # noqa: E501
    billables: Optional[List[CommandBillable]] = Field(default=None, description="Acknowledgment of billables for this request")
    registrant: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="New registrant handle for the domain")
    contacts: Optional[List[DomainContact]] = Field(default=None, description="Domain contacts and their role")
    ns: Optional[Annotated[List[StrictStr], Field(max_length=13)]] = Field(default=None, description="List of name servers to use for the domain name, to remove all name servers specify as empty list ([]). If a managed zone exists and the name servers are changed the managed zone is deleted after 7 days. If you want to change the vanity name servers of a zone, make sure the \"zone\" field is specified.")
    key_data: Optional[List[KeyData]] = Field(default=None, description="DNSSEC Key data for domain, to remove all key data records specify as empty list ([])", validation_alias="keyData", serialization_alias="keyData")
    ds_data: Optional[List[DsData]] = Field(default=None, description="DNSSEC DS data for domain, the system does not accept new DS data records, this field can only be used to remove DS data records. If a matching key data record is added the corresponding DS data record is automatically removed. To remove all DS data records specify as empty list ([])", validation_alias="dsData", serialization_alias="dsData")
    zone: Optional[UpdateDomainCommandZone] = Field(default=None, description="DNS template to use for the domain name, to remove an existing zone without creating a new one omit this field and specify the \"ns\" field as an empty list ([])")
    authcode: Optional[Annotated[str, Field(strict=True, max_length=64)]] = Field(default=None, description="The new auth code for the domain name, if specified as empty string (\"\") a new random auth code will be generated")
    status: Optional[List[DomainStatus]] = Field(default=None, description="New domain statuses, you can only add and remove CLIENT_* statuses, IRTPC_TRANSFER_PROHIBITED can only be removed, other statuses must remain unchanged.  _Gateway_ users with the `SET_REGISTRAR_STATUS` permission can add and remove REGISTRAR_* statuses on gateway accounts. Towards the registry these are mapped to CLIENT_* statuses.")
    auto_renew: Optional[StrictBool] = Field(default=None, description="The auto renew setting for the domain name", validation_alias="autoRenew", serialization_alias="autoRenew")
    privacy_protect: Optional[StrictBool] = Field(default=None, description="Privacy protect setting", validation_alias="privacyProtect", serialization_alias="privacyProtect")
    auto_renew_period: Optional[Annotated[int, Field(strict=True, ge=1)]] = Field(default=None, description="Auto renewal period in months. Registry specific values are available in metadata.", validation_alias="autoRenewPeriod", serialization_alias="autoRenewPeriod")
    designated_agent: Optional[ApprovalType] = Field(default=None, description="Indicates for whom you are acting as a designated agent. If a registry does not allow you to be designated agent or interaction with the registrant is still required this parameter is silently ignored. To use this field with any other value then \"NONE\" the requesting user must have the `DESIGNATED_AGENT` permission.", validation_alias="designatedAgent", serialization_alias="designatedAgent")
    __properties: ClassVar[List[str]] = ["billables", "registrant", "contacts", "ns", "keyData", "dsData", "zone", "authcode", "status", "autoRenew", "privacyProtect", "autoRenewPeriod", "designatedAgent"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        # only ever sent: a field it does not have is a mistake, not a newer api
        extra="forbid",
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
        """Create an instance of UpdateDomainCommand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in ds_data (list)
        _items = []
        if self.ds_data:
            for _item_ds_data in self.ds_data:
                _items.append(_item_ds_data.to_dict() if _item_ds_data is not None else None)
            _dict['dsData'] = _items
        # override the default output from pydantic by calling `to_dict()` of zone
        if self.zone:
            _dict['zone'] = self.zone.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of UpdateDomainCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # sent, and answered as the command of a process. Read as part of an answer, a field it
        # does not have is skipped as in any answer; built by code, it is refused, and a field
        # is named by its wire or its python name, as in the constructor (tolerance.py)
        if not tolerance.answering():
            obj = tolerance.sent_fields(cls, obj)

        _obj = cls.model_validate({
            "billables": [CommandBillable.from_dict(_item) for _item in obj["billables"]] if obj.get("billables") is not None else None,
            "registrant": obj.get("registrant"),
            "contacts": [DomainContact.from_dict(_item) for _item in obj["contacts"]] if obj.get("contacts") is not None else None,
            "ns": obj.get("ns"),
            "keyData": [KeyData.from_dict(_item) for _item in obj["keyData"]] if obj.get("keyData") is not None else None,
            "dsData": [DsData.from_dict(_item) for _item in obj["dsData"]] if obj.get("dsData") is not None else None,
            "zone": UpdateDomainCommandZone.from_dict(obj["zone"]) if obj.get("zone") is not None else None,
            "authcode": obj.get("authcode"),
            "status": obj.get("status"),
            "autoRenew": obj.get("autoRenew"),
            "privacyProtect": obj.get("privacyProtect"),
            "autoRenewPeriod": obj.get("autoRenewPeriod"),
            "designatedAgent": obj.get("designatedAgent")
        })
        return _obj


