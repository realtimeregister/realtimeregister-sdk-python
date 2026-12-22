# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.certificate_status import CertificateStatus
from realtimeregister.models.certificate_type import CertificateType
from realtimeregister.models.public_key_algorithm import PublicKeyAlgorithm
from realtimeregister.models.ssl_provider import SslProvider
from realtimeregister.models.ssl_validation_type import SslValidationType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseCertificate(BaseModel):
    """
    An SSL certificate

    The shape a `fields` selection answers with: Certificate with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full Certificate and its guarantees back.
    """ # noqa: E501
    id: Optional[StrictInt] = Field(default=None, description="The certificate ID")
    provider: Optional[SslProvider] = Field(default=None, description="The SSL provider that issued the certificate")
    contact: Optional[StrictStr] = Field(default=None, description="The handle of the contact for the certificate")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer the certificate belongs to")
    validation_type: Optional[SslValidationType] = Field(default=None, description="The validation type of the certificate", validation_alias="validationType", serialization_alias="validationType")
    certificate_type: Optional[CertificateType] = Field(default=None, description="The type of certificate", validation_alias="certificateType", serialization_alias="certificateType")
    product: Optional[StrictStr] = Field(default=None, description="The product the certificate was requested with")
    csr: Optional[StrictStr] = Field(default=None, description="The Certificate Signing Request the certificate was issued for")
    domain_name: Optional[StrictStr] = Field(default=None, description="The common name of the certificate", validation_alias="domainName", serialization_alias="domainName")
    organization: Optional[StrictStr] = Field(default=None, description="The organization")
    department: Optional[StrictStr] = Field(default=None, description="The department")
    address_line: Optional[List[StrictStr]] = Field(default=None, description="The address lines", validation_alias="addressLine", serialization_alias="addressLine")
    city: Optional[StrictStr] = Field(default=None, description="The city")
    state: Optional[StrictStr] = Field(default=None, description="The state or province")
    postal_code: Optional[StrictStr] = Field(default=None, description="The postal code", validation_alias="postalCode", serialization_alias="postalCode")
    country: Optional[StrictStr] = Field(default=None, description="The ISO 3166-1 alpha-2 country code")
    coc: Optional[StrictStr] = Field(default=None, description="Chamber Of Commerce identifier")
    properties: Optional[Dict[str, StrictStr]] = Field(default=None, description="Provider specific certificate properties")
    provider_id: Optional[StrictStr] = Field(default=None, description="The ID of the certificate at the provider", validation_alias="providerId", serialization_alias="providerId")
    process: Optional[StrictInt] = Field(default=None, description="The ID of the process the certificate was requested with, absent for certificates from before 2020")
    expiry_date: Optional[datetime] = Field(default=None, description="The date the certificate expires", validation_alias="expiryDate", serialization_alias="expiryDate")
    start_date: Optional[datetime] = Field(default=None, description="The date the certificate becomes valid", validation_alias="startDate", serialization_alias="startDate")
    subscription_end_date: Optional[datetime] = Field(default=None, description="The date the subscription for the certificate ends", validation_alias="subscriptionEndDate", serialization_alias="subscriptionEndDate")
    san: Optional[List[StrictStr]] = Field(default=None, description="The subject alternative names of the certificate")
    status: Optional[CertificateStatus] = Field(default=None, description="The status of the certificate")
    public_key_algorithm: Optional[PublicKeyAlgorithm] = Field(default=None, description="The public key algorithm of the certificate", validation_alias="publicKeyAlgorithm", serialization_alias="publicKeyAlgorithm")
    public_key_size: Optional[StrictInt] = Field(default=None, description="The public key size of the certificate, in bits", validation_alias="publicKeySize", serialization_alias="publicKeySize")
    certificate: Optional[StrictStr] = Field(default=None, description="The issued certificate, PEM encoded")
    fingerprint: Optional[StrictStr] = Field(default=None, description="The fingerprint of the certificate")
    __properties: ClassVar[List[str]] = ["id", "provider", "contact", "customer", "validationType", "certificateType", "product", "csr", "domainName", "organization", "department", "addressLine", "city", "state", "postalCode", "country", "coc", "properties", "providerId", "process", "expiryDate", "startDate", "subscriptionEndDate", "san", "status", "publicKeyAlgorithm", "publicKeySize", "certificate", "fingerprint"]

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
        """Create an instance of SparseCertificate from a JSON string"""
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
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseCertificate from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "id": obj.get("id"),
            "provider": obj.get("provider"),
            "contact": obj.get("contact"),
            "customer": obj.get("customer"),
            "validationType": obj.get("validationType"),
            "certificateType": obj.get("certificateType"),
            "product": obj.get("product"),
            "csr": obj.get("csr"),
            "domainName": obj.get("domainName"),
            "organization": obj.get("organization"),
            "department": obj.get("department"),
            "addressLine": obj.get("addressLine"),
            "city": obj.get("city"),
            "state": obj.get("state"),
            "postalCode": obj.get("postalCode"),
            "country": obj.get("country"),
            "coc": obj.get("coc"),
            "properties": obj.get("properties"),
            "providerId": obj.get("providerId"),
            "process": obj.get("process"),
            "expiryDate": obj.get("expiryDate"),
            "startDate": obj.get("startDate"),
            "subscriptionEndDate": obj.get("subscriptionEndDate"),
            "san": obj.get("san"),
            "status": obj.get("status"),
            "publicKeyAlgorithm": obj.get("publicKeyAlgorithm"),
            "publicKeySize": obj.get("publicKeySize"),
            "certificate": obj.get("certificate"),
            "fingerprint": obj.get("fingerprint")
        }))
        return _obj


