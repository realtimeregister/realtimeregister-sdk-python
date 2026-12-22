# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.customer_feature import CustomerFeature
from realtimeregister.models.gender import Gender
from realtimeregister.models.privacy_protect_setting import PrivacyProtectSetting
from realtimeregister.models.webhook_settings import WebhookSettings
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseCustomer(BaseModel):
    """
    A customer account

    The shape a `fields` selection answers with: Customer with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full Customer and its guarantees back.
    """ # noqa: E501
    handle: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer handle")
    organization: Optional[StrictStr] = Field(default=None, description="The name of the organization")
    name: Optional[StrictStr] = Field(default=None, description="The name of the person")
    gender: Optional[Gender] = Field(default=None, description="The gender of the person")
    address_line: Optional[Annotated[List[StrictStr], Field(min_length=1, max_length=3)]] = Field(default=None, description="The address lines", validation_alias="addressLine", serialization_alias="addressLine")
    postal_code: Optional[StrictStr] = Field(default=None, description="The postal code", validation_alias="postalCode", serialization_alias="postalCode")
    city: Optional[StrictStr] = Field(default=None, description="The city")
    state: Optional[StrictStr] = Field(default=None, description="The state or province")
    country: Optional[StrictStr] = Field(default=None, description="The ISO 3166-1 alpha-2 country code")
    email: Optional[Annotated[str, Field(min_length=6, strict=True, max_length=255)]] = Field(default=None, description="The email address")
    voice: Optional[Annotated[str, Field(min_length=4, strict=True, max_length=17)]] = Field(default=None, description="The telephone number")
    fax: Optional[Annotated[str, Field(min_length=4, strict=True, max_length=17)]] = Field(default=None, description="The fax number")
    vat_number: Optional[StrictStr] = Field(default=None, description="The VAT number", validation_alias="vatNumber", serialization_alias="vatNumber")
    coc: Optional[StrictStr] = Field(default=None, description="The chamber of commerce number")
    active: Optional[StrictBool] = Field(default=None, description="Whether the customer account is active")
    created_date: Optional[datetime] = Field(default=None, description="The date the customer was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the customer was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    roles: Optional[List[StrictStr]] = Field(default=None, description="The names of the roles of the customer")
    features: Optional[List[CustomerFeature]] = Field(default=None, description="The features enabled for the customer")
    default_privacy_protect_setting: Optional[PrivacyProtectSetting] = Field(default=None, description="Whether privacy protect is enabled by default on new domains", validation_alias="defaultPrivacyProtectSetting", serialization_alias="defaultPrivacyProtectSetting")
    abuse_contact: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The handle of the abuse contact", validation_alias="abuseContact", serialization_alias="abuseContact")
    data_protection_officer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The handle of the data protection officer", validation_alias="dataProtectionOfficer", serialization_alias="dataProtectionOfficer")
    gdpr_representative: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The handle of the GDPR representative", validation_alias="gdprRepresentative", serialization_alias="gdprRepresentative")
    allow_internal_transfer: Optional[StrictBool] = Field(default=None, description="Whether a domain in this account may be transferred to another registrant within the same account", validation_alias="allowInternalTransfer", serialization_alias="allowInternalTransfer")
    auto_add_client_transfer_prohibited: Optional[StrictBool] = Field(default=None, description="Whether the clientTransferProhibited status is added to new registrations and transfers", validation_alias="autoAddClientTransferProhibited", serialization_alias="autoAddClientTransferProhibited")
    plesk_account: Optional[StrictStr] = Field(default=None, description="The username or email address of the linked Plesk account", validation_alias="pleskAccount", serialization_alias="pleskAccount")
    webhook_settings: Optional[WebhookSettings] = Field(default=None, description="The settings for webhook notifications", validation_alias="webhookSettings", serialization_alias="webhookSettings")
    permissions: Optional[List[StrictStr]] = Field(default=None, description="The names of the permissions granted by the roles of the customer")
    __properties: ClassVar[List[str]] = ["handle", "organization", "name", "gender", "addressLine", "postalCode", "city", "state", "country", "email", "voice", "fax", "vatNumber", "coc", "active", "createdDate", "updatedDate", "roles", "features", "defaultPrivacyProtectSetting", "abuseContact", "dataProtectionOfficer", "gdprRepresentative", "allowInternalTransfer", "autoAddClientTransferProhibited", "pleskAccount", "webhookSettings", "permissions"]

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
        """Create an instance of SparseCustomer from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of webhook_settings
        if self.webhook_settings:
            _dict['webhookSettings'] = self.webhook_settings.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseCustomer from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "handle": obj.get("handle"),
            "organization": obj.get("organization"),
            "name": obj.get("name"),
            "gender": obj.get("gender"),
            "addressLine": obj.get("addressLine"),
            "postalCode": obj.get("postalCode"),
            "city": obj.get("city"),
            "state": obj.get("state"),
            "country": obj.get("country"),
            "email": obj.get("email"),
            "voice": obj.get("voice"),
            "fax": obj.get("fax"),
            "vatNumber": obj.get("vatNumber"),
            "coc": obj.get("coc"),
            "active": obj.get("active"),
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "roles": obj.get("roles"),
            "features": obj.get("features"),
            "defaultPrivacyProtectSetting": obj.get("defaultPrivacyProtectSetting"),
            "abuseContact": obj.get("abuseContact"),
            "dataProtectionOfficer": obj.get("dataProtectionOfficer"),
            "gdprRepresentative": obj.get("gdprRepresentative"),
            "allowInternalTransfer": obj.get("allowInternalTransfer"),
            "autoAddClientTransferProhibited": obj.get("autoAddClientTransferProhibited"),
            "pleskAccount": obj.get("pleskAccount"),
            "webhookSettings": WebhookSettings.from_dict(obj["webhookSettings"]) if obj.get("webhookSettings") is not None else None,
            "permissions": obj.get("permissions")
        }))
        return _obj


