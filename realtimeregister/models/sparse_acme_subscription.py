# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.acme_subscription_status import AcmeSubscriptionStatus
from realtimeregister.models.certificate_approver import CertificateApprover
from realtimeregister.models.ssl_provider import SslProvider
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseAcmeSubscription(BaseModel):
    """
    An ACME subscription

    The shape a `fields` selection answers with: AcmeSubscription with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full AcmeSubscription and its guarantees back.
    """ # noqa: E501
    id: Optional[StrictInt] = Field(default=None, description="The ID of the subscription")
    provider: Optional[SslProvider] = Field(default=None, description="The SSL provider of the subscription")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer the subscription belongs to")
    product: Optional[StrictStr] = Field(default=None, description="The product the subscription was created with")
    organization: Optional[StrictStr] = Field(default=None, description="The organization or individual name")
    address: Optional[StrictStr] = Field(default=None, description="The street address")
    city: Optional[StrictStr] = Field(default=None, description="The city")
    state: Optional[StrictStr] = Field(default=None, description="The state or province")
    postal_code: Optional[StrictStr] = Field(default=None, description="The postal or ZIP code", validation_alias="postalCode", serialization_alias="postalCode")
    country: Optional[StrictStr] = Field(default=None, description="The ISO 3166-1 alpha-2 country code")
    approver: Optional[CertificateApprover] = Field(default=None, description="The approver of the ACME subscription, see requiredFields/optionalFields in the SSL product metadata for usage")
    expiry_date: Optional[datetime] = Field(default=None, description="The date the subscription expires", validation_alias="expiryDate", serialization_alias="expiryDate")
    created_date: Optional[datetime] = Field(default=None, description="The date the subscription was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the subscription was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    period: Optional[StrictInt] = Field(default=None, description="The validity period of the subscription in months")
    directory_url: Optional[StrictStr] = Field(default=None, description="The ACME directory endpoint", validation_alias="directoryUrl", serialization_alias="directoryUrl")
    auto_renew: Optional[StrictBool] = Field(default=None, description="Whether the subscription is renewed automatically", validation_alias="autoRenew", serialization_alias="autoRenew")
    org_valid_until: Optional[datetime] = Field(default=None, description="The date the organization validation expires, for OV and EV subscriptions", validation_alias="orgValidUntil", serialization_alias="orgValidUntil")
    status: Optional[AcmeSubscriptionStatus] = Field(default=None, description="The status of the subscription")
    domain_names: Optional[List[StrictStr]] = Field(default=None, description="The domain names included in the subscription", validation_alias="domainNames", serialization_alias="domainNames")
    __properties: ClassVar[List[str]] = ["id", "provider", "customer", "product", "organization", "address", "city", "state", "postalCode", "country", "approver", "expiryDate", "createdDate", "updatedDate", "period", "directoryUrl", "autoRenew", "orgValidUntil", "status", "domainNames"]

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
        """Create an instance of SparseAcmeSubscription from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of approver
        if self.approver:
            _dict['approver'] = self.approver.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseAcmeSubscription from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "id": obj.get("id"),
            "provider": obj.get("provider"),
            "customer": obj.get("customer"),
            "product": obj.get("product"),
            "organization": obj.get("organization"),
            "address": obj.get("address"),
            "city": obj.get("city"),
            "state": obj.get("state"),
            "postalCode": obj.get("postalCode"),
            "country": obj.get("country"),
            "approver": CertificateApprover.from_dict(obj["approver"]) if obj.get("approver") is not None else None,
            "expiryDate": obj.get("expiryDate"),
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "period": obj.get("period"),
            "directoryUrl": obj.get("directoryUrl"),
            "autoRenew": obj.get("autoRenew"),
            "orgValidUntil": obj.get("orgValidUntil"),
            "status": obj.get("status"),
            "domainNames": obj.get("domainNames")
        }))
        return _obj


