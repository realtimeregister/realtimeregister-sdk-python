# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.domain_contact import DomainContact
from realtimeregister.models.domain_status import DomainStatus
from realtimeregister.models.domain_zone import DomainZone
from realtimeregister.models.ds_data import DsData
from realtimeregister.models.key_data import KeyData
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseDomain(BaseModel):
    """
    A domain and its registration details.

    The shape a `fields` selection answers with: Domain with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full Domain and its guarantees back.
    """ # noqa: E501
    domain_name: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=255)]] = Field(default=None, description="The domain name", validation_alias="domainName", serialization_alias="domainName")
    contacts: Optional[List[DomainContact]] = Field(default=None, description="Domain contacts and their role")
    key_data: Optional[List[KeyData]] = Field(default=None, description="DNSSEC Key data for domain", validation_alias="keyData", serialization_alias="keyData")
    ds_data: Optional[List[DsData]] = Field(default=None, description="DNSSEC DS data for domain", validation_alias="dsData", serialization_alias="dsData")
    roid: Optional[StrictStr] = Field(default=None, description="_Gateway_: The registry Repository Object Identifier")
    status: Optional[List[DomainStatus]] = Field(default=None, description="The domain status")
    authcode: Optional[StrictStr] = Field(default=None, description="The auth code of the domain name")
    created_date: Optional[datetime] = Field(default=None, description="The date the domain was created", validation_alias="createdDate", serialization_alias="createdDate")
    last_wdrp_notification_date: Optional[datetime] = Field(default=None, description="_Gateway_: The last WDRP notification date", validation_alias="lastWdrpNotificationDate", serialization_alias="lastWdrpNotificationDate")
    last_errp_notification_date: Optional[datetime] = Field(default=None, description="_Gateway_: The last ERRP notification date", validation_alias="lastErrpNotificationDate", serialization_alias="lastErrpNotificationDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the domain was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    expiry_date: Optional[datetime] = Field(default=None, description="The expiry date of the domain name, absent when the registry did not provide one", validation_alias="expiryDate", serialization_alias="expiryDate")
    language_code: Optional[StrictStr] = Field(default=None, description="For IDN domains, the TLD specific language code of the domain name", validation_alias="languageCode", serialization_alias="languageCode")
    auto_renew: Optional[StrictBool] = Field(default=None, description="If set to False, the domain will not be auto renewed upon expiration", validation_alias="autoRenew", serialization_alias="autoRenew")
    privacy_contact_id: Optional[StrictStr] = Field(default=None, description="_Gateway_: The ID of the privacy contact at the registry for this domain when applicable", validation_alias="privacyContactId", serialization_alias="privacyContactId")
    auto_renew_period: Optional[StrictInt] = Field(default=None, description="Auto renewal period in months", validation_alias="autoRenewPeriod", serialization_alias="autoRenewPeriod")
    premium_category: Optional[StrictStr] = Field(default=None, description="_Gateway_: The premium category the domain is assigned to at the registry", validation_alias="premiumCategory", serialization_alias="premiumCategory")
    zone: Optional[DomainZone] = None
    registrant: Optional[StrictStr] = Field(default=None, description="The handle of the registrant contact")
    ns: Optional[List[StrictStr]] = Field(default=None, description="List of name servers used by the domain name")
    child_hosts: Optional[List[StrictStr]] = Field(default=None, description="List of child hosts created under the domain name", validation_alias="childHosts", serialization_alias="childHosts")
    registry_account: Optional[StrictStr] = Field(default=None, description="_Gateway_: The registry account the domain name is in", validation_alias="registryAccount", serialization_alias="registryAccount")
    registry: Optional[StrictStr] = Field(default=None, description="The registry of the domain name")
    customer: Optional[StrictStr] = Field(default=None, description="The customer handle")
    privacy_protect: Optional[StrictBool] = Field(default=None, description="Privacy protect enabled", validation_alias="privacyProtect", serialization_alias="privacyProtect")
    premium: Optional[StrictBool] = Field(default=None, description="If set to True, the domain is a premium domain where extra fees apply")
    gateway: Optional[StrictBool] = Field(default=None, description="If set to True, the domain registered trough the gateway service")
    __properties: ClassVar[List[str]] = ["domainName", "contacts", "keyData", "dsData", "roid", "status", "authcode", "createdDate", "lastWdrpNotificationDate", "lastErrpNotificationDate", "updatedDate", "expiryDate", "languageCode", "autoRenew", "privacyContactId", "autoRenewPeriod", "premiumCategory", "zone", "registrant", "ns", "childHosts", "registryAccount", "registry", "customer", "privacyProtect", "premium", "gateway"]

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
        """Create an instance of SparseDomain from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of zone
        if self.zone:
            _dict['zone'] = self.zone.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseDomain from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "domainName": obj.get("domainName"),
            "contacts": [DomainContact.from_dict(_item) for _item in obj["contacts"]] if obj.get("contacts") is not None else None,
            "keyData": [KeyData.from_dict(_item) for _item in obj["keyData"]] if obj.get("keyData") is not None else None,
            "dsData": [DsData.from_dict(_item) for _item in obj["dsData"]] if obj.get("dsData") is not None else None,
            "roid": obj.get("roid"),
            "status": obj.get("status"),
            "authcode": obj.get("authcode"),
            "createdDate": obj.get("createdDate"),
            "lastWdrpNotificationDate": obj.get("lastWdrpNotificationDate"),
            "lastErrpNotificationDate": obj.get("lastErrpNotificationDate"),
            "updatedDate": obj.get("updatedDate"),
            "expiryDate": obj.get("expiryDate"),
            "languageCode": obj.get("languageCode"),
            "autoRenew": obj.get("autoRenew"),
            "privacyContactId": obj.get("privacyContactId"),
            "autoRenewPeriod": obj.get("autoRenewPeriod"),
            "premiumCategory": obj.get("premiumCategory"),
            "zone": DomainZone.from_dict(obj["zone"]) if obj.get("zone") is not None else None,
            "registrant": obj.get("registrant"),
            "ns": obj.get("ns"),
            "childHosts": obj.get("childHosts"),
            "registryAccount": obj.get("registryAccount"),
            "registry": obj.get("registry"),
            "customer": obj.get("customer"),
            "privacyProtect": obj.get("privacyProtect"),
            "premium": obj.get("premium"),
            "gateway": obj.get("gateway")
        }))
        return _obj


