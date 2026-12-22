# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.contact_info import ContactInfo
from realtimeregister.models.domain_contact_info import DomainContactInfo
from realtimeregister.models.domain_status import DomainStatus
from realtimeregister.models.host_info import HostInfo
from realtimeregister.models.key_data_info import KeyDataInfo
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class DomainInfo(BaseModel):
    """
    A domain as known at the registry
    """ # noqa: E501
    domain_name: StrictStr = Field(description="Domain name", validation_alias="domainName", serialization_alias="domainName")
    period: Optional[StrictInt] = Field(default=None, description="The registration period of the domain in months")
    ns: Optional[List[HostInfo]] = Field(default=None, description="Name servers")
    child_hosts: Optional[List[HostInfo]] = Field(default=None, description="Child hosts, some registries do not list all child hosts if there are many", validation_alias="childHosts", serialization_alias="childHosts")
    registry_domain_id: Optional[StrictStr] = Field(default=None, description="Domain id at registry", validation_alias="registryDomainId", serialization_alias="registryDomainId")
    created_date: Optional[datetime] = Field(default=None, description="Created date", validation_alias="createdDate", serialization_alias="createdDate")
    expiry_date: Optional[datetime] = Field(default=None, description="Expiry date", validation_alias="expiryDate", serialization_alias="expiryDate")
    updated_date: Optional[datetime] = Field(default=None, description="Updated date", validation_alias="updatedDate", serialization_alias="updatedDate")
    transfer_date: Optional[datetime] = Field(default=None, description="Transfer date", validation_alias="transferDate", serialization_alias="transferDate")
    last_outgoing_transfer_date: Optional[datetime] = Field(default=None, description="Last outgoing transfer date", validation_alias="lastOutgoingTransferDate", serialization_alias="lastOutgoingTransferDate")
    last_incoming_transfer_date: Optional[datetime] = Field(default=None, description="Last incoming transfer date", validation_alias="lastIncomingTransferDate", serialization_alias="lastIncomingTransferDate")
    redemption_period_end_date: Optional[datetime] = Field(default=None, description="Redemption period end date", validation_alias="redemptionPeriodEndDate", serialization_alias="redemptionPeriodEndDate")
    pending_delete_period_end_date: Optional[datetime] = Field(default=None, description="Pending delete period end date", validation_alias="pendingDeletePeriodEndDate", serialization_alias="pendingDeletePeriodEndDate")
    auto_renew_grace_period_end_date: Optional[datetime] = Field(default=None, description="Auto renew grace period end date", validation_alias="autoRenewGracePeriodEndDate", serialization_alias="autoRenewGracePeriodEndDate")
    renew_grace_period_end_date: Optional[datetime] = Field(default=None, description="Renew grace period end date", validation_alias="renewGracePeriodEndDate", serialization_alias="renewGracePeriodEndDate")
    add_grace_period_end_date: Optional[datetime] = Field(default=None, description="Add grace period end date", validation_alias="addGracePeriodEndDate", serialization_alias="addGracePeriodEndDate")
    transfer_grace_period_end_date: Optional[datetime] = Field(default=None, description="Transfer grace period end date", validation_alias="transferGracePeriodEndDate", serialization_alias="transferGracePeriodEndDate")
    transfer_prohibited_period_end_date: Optional[datetime] = Field(default=None, description="Transfer prohibited period end date", validation_alias="transferProhibitedPeriodEndDate", serialization_alias="transferProhibitedPeriodEndDate")
    registrar: Optional[StrictStr] = Field(default=None, description="Registrar which domain is registered with.")
    last_registrar: Optional[StrictStr] = Field(default=None, description="Previous registrar which domain used to be registered with.", validation_alias="lastRegistrar", serialization_alias="lastRegistrar")
    status: Optional[List[DomainStatus]] = Field(default=None, description="The status of a domain")
    language_code: Optional[StrictStr] = Field(default=None, description="Languagecode of domain", validation_alias="languageCode", serialization_alias="languageCode")
    auto_renew: Optional[StrictBool] = Field(default=None, description="Whether domain is being automatically renewed.", validation_alias="autoRenew", serialization_alias="autoRenew")
    auth_code_valid_end_date: Optional[datetime] = Field(default=None, description="Authcode validity end date", validation_alias="authCodeValidEndDate", serialization_alias="authCodeValidEndDate")
    auto_renew_period: Optional[StrictInt] = Field(default=None, description="Auto renewal period in months", validation_alias="autoRenewPeriod", serialization_alias="autoRenewPeriod")
    domain_contacts: Optional[List[DomainContactInfo]] = Field(default=None, description="Domain contacts", validation_alias="domainContacts", serialization_alias="domainContacts")
    registrant: Optional[ContactInfo] = Field(default=None, description="Registrant contact")
    authcode: Optional[StrictStr] = Field(default=None, description="Authcode of domain. When a invalid auth code is supplied but it is possible to query the domain we will do that, except when type=AUTHCODE on the request. This means the supplied auth code is only valid when the response contains the same auth code.")
    key_data: Optional[List[KeyDataInfo]] = Field(default=None, description="Key data", validation_alias="keyData", serialization_alias="keyData")
    __properties: ClassVar[List[str]] = ["domainName", "period", "ns", "childHosts", "registryDomainId", "createdDate", "expiryDate", "updatedDate", "transferDate", "lastOutgoingTransferDate", "lastIncomingTransferDate", "redemptionPeriodEndDate", "pendingDeletePeriodEndDate", "autoRenewGracePeriodEndDate", "renewGracePeriodEndDate", "addGracePeriodEndDate", "transferGracePeriodEndDate", "transferProhibitedPeriodEndDate", "registrar", "lastRegistrar", "status", "languageCode", "autoRenew", "authCodeValidEndDate", "autoRenewPeriod", "domainContacts", "registrant", "authcode", "keyData"]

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
        """Create an instance of DomainInfo from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in ns (list)
        _items = []
        if self.ns:
            for _item_ns in self.ns:
                _items.append(_item_ns.to_dict() if _item_ns is not None else None)
            _dict['ns'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in child_hosts (list)
        _items = []
        if self.child_hosts:
            for _item_child_hosts in self.child_hosts:
                _items.append(_item_child_hosts.to_dict() if _item_child_hosts is not None else None)
            _dict['childHosts'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in domain_contacts (list)
        _items = []
        if self.domain_contacts:
            for _item_domain_contacts in self.domain_contacts:
                _items.append(_item_domain_contacts.to_dict() if _item_domain_contacts is not None else None)
            _dict['domainContacts'] = _items
        # override the default output from pydantic by calling `to_dict()` of registrant
        if self.registrant:
            _dict['registrant'] = self.registrant.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in key_data (list)
        _items = []
        if self.key_data:
            for _item_key_data in self.key_data:
                _items.append(_item_key_data.to_dict() if _item_key_data is not None else None)
            _dict['keyData'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of DomainInfo from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "domainName": obj.get("domainName"),
            "period": obj.get("period"),
            "ns": [HostInfo.from_dict(_item) for _item in obj["ns"]] if obj.get("ns") is not None else None,
            "childHosts": [HostInfo.from_dict(_item) for _item in obj["childHosts"]] if obj.get("childHosts") is not None else None,
            "registryDomainId": obj.get("registryDomainId"),
            "createdDate": obj.get("createdDate"),
            "expiryDate": obj.get("expiryDate"),
            "updatedDate": obj.get("updatedDate"),
            "transferDate": obj.get("transferDate"),
            "lastOutgoingTransferDate": obj.get("lastOutgoingTransferDate"),
            "lastIncomingTransferDate": obj.get("lastIncomingTransferDate"),
            "redemptionPeriodEndDate": obj.get("redemptionPeriodEndDate"),
            "pendingDeletePeriodEndDate": obj.get("pendingDeletePeriodEndDate"),
            "autoRenewGracePeriodEndDate": obj.get("autoRenewGracePeriodEndDate"),
            "renewGracePeriodEndDate": obj.get("renewGracePeriodEndDate"),
            "addGracePeriodEndDate": obj.get("addGracePeriodEndDate"),
            "transferGracePeriodEndDate": obj.get("transferGracePeriodEndDate"),
            "transferProhibitedPeriodEndDate": obj.get("transferProhibitedPeriodEndDate"),
            "registrar": obj.get("registrar"),
            "lastRegistrar": obj.get("lastRegistrar"),
            "status": obj.get("status"),
            "languageCode": obj.get("languageCode"),
            "autoRenew": obj.get("autoRenew"),
            "authCodeValidEndDate": obj.get("authCodeValidEndDate"),
            "autoRenewPeriod": obj.get("autoRenewPeriod"),
            "domainContacts": [DomainContactInfo.from_dict(_item) for _item in obj["domainContacts"]] if obj.get("domainContacts") is not None else None,
            "registrant": ContactInfo.from_dict(obj["registrant"]) if obj.get("registrant") is not None else None,
            "authcode": obj.get("authcode"),
            "keyData": [KeyDataInfo.from_dict(_item) for _item in obj["keyData"]] if obj.get("keyData") is not None else None
        }))
        return _obj


