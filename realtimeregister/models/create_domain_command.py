# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.command_billable import CommandBillable
from realtimeregister.models.command_zone import CommandZone
from realtimeregister.models.domain_contact import DomainContact
from realtimeregister.models.key_data import KeyData
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class CreateDomainCommand(BaseModel):
    """
    Command to create a domain.
    """ # noqa: E501
    billables: Optional[List[CommandBillable]] = Field(default=None, description="Acknowledgment of billables for this request")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer handle")
    registrant: Annotated[str, Field(min_length=3, strict=True, max_length=40)] = Field(description="The handle of the contact to use as registrant")
    language_code: Optional[Annotated[str, Field(min_length=1, strict=True, max_length=10)]] = Field(default=None, description="For IDN domains, the TLD specific language code for the domain name", validation_alias="languageCode", serialization_alias="languageCode")
    contacts: Optional[List[DomainContact]] = Field(default=None, description="Domain contacts and their role")
    ns: Optional[Annotated[List[StrictStr], Field(max_length=13)]] = Field(default=None, description="List of name servers to use for the domain name")
    zone: Optional[CommandZone] = Field(default=None, description="DNS template to use for the domain name, transform an existing zone of the specified service into a managed zone or creates a new managed zone if not found. Vanity name servers can be specified on the \"ns\" field.")
    authcode: Optional[Annotated[str, Field(strict=True, max_length=64)]] = Field(default=None, description="The auth code for the domain name")
    period: Optional[Annotated[int, Field(strict=True, ge=1)]] = Field(default=None, description="The initial registration period for the domain name in months, defaults to the minimum period allowed by the registry")
    auto_renew: Optional[StrictBool] = Field(default=None, description="If set to False, the domain will not be auto renewed upon expiration, defaults to True", validation_alias="autoRenew", serialization_alias="autoRenew")
    key_data: Optional[List[KeyData]] = Field(default=None, description="DNSSEC Key data for domain", validation_alias="keyData", serialization_alias="keyData")
    privacy_protect: Optional[StrictBool] = Field(default=None, description="If set to True, privacy protect will be enabled, defaults to the 'Privacy Protect' setting in your account", validation_alias="privacyProtect", serialization_alias="privacyProtect")
    skip_validation: Optional[StrictBool] = Field(default=None, description="If set to True, contact validation will not be started. If validation is required before activation the domain will not be activated and get the PENDING_VALIDATION status. The domain will automatically be activated if validation is completed at a later time. This option cannot be used for TLD's that require pre validation.", validation_alias="skipValidation", serialization_alias="skipValidation")
    launch_phase: Optional[Annotated[str, Field(strict=True, max_length=64)]] = Field(default=None, description="The launch phase the domain is to be registered in, this field is only required if the TLD is not in General Availability yet", validation_alias="launchPhase", serialization_alias="launchPhase")
    __properties: ClassVar[List[str]] = ["billables", "customer", "registrant", "languageCode", "contacts", "ns", "zone", "authcode", "period", "autoRenew", "keyData", "privacyProtect", "skipValidation", "launchPhase"]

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
        """Create an instance of CreateDomainCommand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of zone
        if self.zone:
            _dict['zone'] = self.zone.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in key_data (list)
        _items = []
        if self.key_data:
            for _item_key_data in self.key_data:
                _items.append(_item_key_data.to_dict() if _item_key_data is not None else None)
            _dict['keyData'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of CreateDomainCommand from a dict"""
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
            "customer": obj.get("customer"),
            "registrant": obj.get("registrant"),
            "languageCode": obj.get("languageCode"),
            "contacts": [DomainContact.from_dict(_item) for _item in obj["contacts"]] if obj.get("contacts") is not None else None,
            "ns": obj.get("ns"),
            "zone": CommandZone.from_dict(obj["zone"]) if obj.get("zone") is not None else None,
            "authcode": obj.get("authcode"),
            "period": obj.get("period"),
            "autoRenew": obj.get("autoRenew"),
            "keyData": [KeyData.from_dict(_item) for _item in obj["keyData"]] if obj.get("keyData") is not None else None,
            "privacyProtect": obj.get("privacyProtect"),
            "skipValidation": obj.get("skipValidation"),
            "launchPhase": obj.get("launchPhase")
        })
        return _obj


