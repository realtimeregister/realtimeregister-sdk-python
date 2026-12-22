# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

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

class UpdateCustomerCommand(BaseModel):
    """
    The command of a customer update process.
    """ # noqa: E501
    organization: Optional[StrictStr] = None
    name: Optional[StrictStr] = None
    gender: Optional[Gender] = None
    address_line: Optional[Annotated[List[StrictStr], Field(min_length=1, max_length=3)]] = Field(default=None, validation_alias="addressLine", serialization_alias="addressLine")
    postal_code: Optional[StrictStr] = Field(default=None, validation_alias="postalCode", serialization_alias="postalCode")
    city: Optional[StrictStr] = None
    state: Optional[StrictStr] = None
    country: Optional[StrictStr] = None
    email: Optional[Annotated[str, Field(min_length=6, strict=True, max_length=255)]] = None
    voice: Optional[Annotated[str, Field(min_length=4, strict=True, max_length=17)]] = None
    fax: Optional[Annotated[str, Field(strict=True, max_length=17)]] = None
    vat_number: Optional[StrictStr] = Field(default=None, validation_alias="vatNumber", serialization_alias="vatNumber")
    roles: Optional[List[StrictStr]] = None
    coc: Optional[StrictStr] = None
    features: Optional[List[CustomerFeature]] = None
    properties: Optional[Dict[str, StrictStr]] = None
    send_errp_notifications: Optional[StrictBool] = Field(default=None, validation_alias="sendErrpNotifications", serialization_alias="sendErrpNotifications")
    default_privacy_protect_setting: Optional[PrivacyProtectSetting] = Field(default=None, validation_alias="defaultPrivacyProtectSetting", serialization_alias="defaultPrivacyProtectSetting")
    abuse_contact: Optional[Annotated[str, Field(strict=True, max_length=40)]] = Field(default=None, validation_alias="abuseContact", serialization_alias="abuseContact")
    data_protection_officer: Optional[Annotated[str, Field(strict=True, max_length=40)]] = Field(default=None, validation_alias="dataProtectionOfficer", serialization_alias="dataProtectionOfficer")
    gdpr_representative: Optional[Annotated[str, Field(strict=True, max_length=40)]] = Field(default=None, validation_alias="gdprRepresentative", serialization_alias="gdprRepresentative")
    concurrency_limit: Optional[Annotated[int, Field(strict=True, ge=1)]] = Field(default=None, validation_alias="concurrencyLimit", serialization_alias="concurrencyLimit")
    allow_internal_transfer: Optional[StrictBool] = Field(default=None, validation_alias="allowInternalTransfer", serialization_alias="allowInternalTransfer")
    auto_add_client_transfer_prohibited: Optional[StrictBool] = Field(default=None, validation_alias="autoAddClientTransferProhibited", serialization_alias="autoAddClientTransferProhibited")
    plesk_account: Optional[StrictStr] = Field(default=None, validation_alias="pleskAccount", serialization_alias="pleskAccount")
    webhook_settings: Optional[WebhookSettings] = Field(default=None, validation_alias="webhookSettings", serialization_alias="webhookSettings")
    __properties: ClassVar[List[str]] = ["organization", "name", "gender", "addressLine", "postalCode", "city", "state", "country", "email", "voice", "fax", "vatNumber", "roles", "coc", "features", "properties", "sendErrpNotifications", "defaultPrivacyProtectSetting", "abuseContact", "dataProtectionOfficer", "gdprRepresentative", "concurrencyLimit", "allowInternalTransfer", "autoAddClientTransferProhibited", "pleskAccount", "webhookSettings"]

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
        """Create an instance of UpdateCustomerCommand from a JSON string"""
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
        """Create an instance of UpdateCustomerCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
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
            "roles": obj.get("roles"),
            "coc": obj.get("coc"),
            "features": obj.get("features"),
            "properties": obj.get("properties"),
            "sendErrpNotifications": obj.get("sendErrpNotifications"),
            "defaultPrivacyProtectSetting": obj.get("defaultPrivacyProtectSetting"),
            "abuseContact": obj.get("abuseContact"),
            "dataProtectionOfficer": obj.get("dataProtectionOfficer"),
            "gdprRepresentative": obj.get("gdprRepresentative"),
            "concurrencyLimit": obj.get("concurrencyLimit"),
            "allowInternalTransfer": obj.get("allowInternalTransfer"),
            "autoAddClientTransferProhibited": obj.get("autoAddClientTransferProhibited"),
            "pleskAccount": obj.get("pleskAccount"),
            "webhookSettings": WebhookSettings.from_dict(obj["webhookSettings"]) if obj.get("webhookSettings") is not None else None
        }))
        return _obj


