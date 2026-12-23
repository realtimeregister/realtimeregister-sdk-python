# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.certificate_type import CertificateType
from realtimeregister.models.ssl_validation_type import SslValidationType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SslCertificatePayload(BaseModel):
    """
    An SSL certificate in an expiry report
    """ # noqa: E501
    id: Optional[StrictInt] = Field(default=None, description="The ID of the certificate")
    validation_type: Optional[SslValidationType] = Field(default=None, description="The validation type of the certificate", validation_alias="validationType", serialization_alias="validationType")
    certificate_type: Optional[CertificateType] = Field(default=None, description="The type of the certificate", validation_alias="certificateType", serialization_alias="certificateType")
    product: Optional[StrictStr] = Field(default=None, description="The product of the certificate")
    domain_name: Optional[StrictStr] = Field(default=None, description="The domain name of the certificate", validation_alias="domainName", serialization_alias="domainName")
    organization: Optional[StrictStr] = Field(default=None, description="The organization of the certificate")
    address_line: Optional[List[StrictStr]] = Field(default=None, description="The address lines of the organization", validation_alias="addressLine", serialization_alias="addressLine")
    city: Optional[StrictStr] = Field(default=None, description="The city of the organization")
    state: Optional[StrictStr] = Field(default=None, description="The state of the organization")
    postal_code: Optional[StrictStr] = Field(default=None, description="The postal code of the organization", validation_alias="postalCode", serialization_alias="postalCode")
    country: Optional[StrictStr] = Field(default=None, description="The ISO 3166-1 alpha-2 country code of the organization")
    properties: Optional[Dict[str, StrictStr]] = Field(default=None, description="The additional properties of the certificate")
    provider_id: Optional[StrictStr] = Field(default=None, description="The ID of the certificate at the provider", validation_alias="providerId", serialization_alias="providerId")
    expiry_date: Optional[datetime] = Field(default=None, description="The end of the validity period of the certificate", validation_alias="expiryDate", serialization_alias="expiryDate")
    start_date: Optional[datetime] = Field(default=None, description="The start of the validity period of the certificate", validation_alias="startDate", serialization_alias="startDate")
    subscription_end_date: Optional[datetime] = Field(default=None, description="The end of the subscription of the certificate", validation_alias="subscriptionEndDate", serialization_alias="subscriptionEndDate")
    __properties: ClassVar[List[str]] = ["id", "validationType", "certificateType", "product", "domainName", "organization", "addressLine", "city", "state", "postalCode", "country", "properties", "providerId", "expiryDate", "startDate", "subscriptionEndDate"]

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
        """Create an instance of SslCertificatePayload from a JSON string"""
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
        # set to None if organization (nullable) is None
        # and model_fields_set contains the field
        if self.organization is None and "organization" in self.model_fields_set:
            _dict['organization'] = None

        # set to None if address_line (nullable) is None
        # and model_fields_set contains the field
        if self.address_line is None and "address_line" in self.model_fields_set:
            _dict['addressLine'] = None

        # set to None if city (nullable) is None
        # and model_fields_set contains the field
        if self.city is None and "city" in self.model_fields_set:
            _dict['city'] = None

        # set to None if state (nullable) is None
        # and model_fields_set contains the field
        if self.state is None and "state" in self.model_fields_set:
            _dict['state'] = None

        # set to None if postal_code (nullable) is None
        # and model_fields_set contains the field
        if self.postal_code is None and "postal_code" in self.model_fields_set:
            _dict['postalCode'] = None

        # set to None if subscription_end_date (nullable) is None
        # and model_fields_set contains the field
        if self.subscription_end_date is None and "subscription_end_date" in self.model_fields_set:
            _dict['subscriptionEndDate'] = None

        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SslCertificatePayload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "id": obj.get("id"),
            "validationType": obj.get("validationType"),
            "certificateType": obj.get("certificateType"),
            "product": obj.get("product"),
            "domainName": obj.get("domainName"),
            "organization": obj.get("organization"),
            "addressLine": obj.get("addressLine"),
            "city": obj.get("city"),
            "state": obj.get("state"),
            "postalCode": obj.get("postalCode"),
            "country": obj.get("country"),
            "properties": obj.get("properties"),
            "providerId": obj.get("providerId"),
            "expiryDate": obj.get("expiryDate"),
            "startDate": obj.get("startDate"),
            "subscriptionEndDate": obj.get("subscriptionEndDate")
        }))
        return _obj


