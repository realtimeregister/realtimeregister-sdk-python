# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.certificate_type import CertificateType
from realtimeregister.models.ssl_product_feature import SslProductFeature
from realtimeregister.models.ssl_product_field import SslProductField
from realtimeregister.models.ssl_validation_type import SslValidationType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseSslProduct(BaseModel):
    """
    An SSL product

    The shape a `fields` selection answers with: SslProduct with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full SslProduct and its guarantees back.
    """ # noqa: E501
    product: Optional[StrictStr] = Field(default=None, description="SSL product identifier")
    brand: Optional[StrictStr] = Field(default=None, description="SSL supplier brand")
    name: Optional[StrictStr] = Field(default=None, description="Product name")
    validation_type: Optional[SslValidationType] = Field(default=None, description="The type of validation", validation_alias="validationType", serialization_alias="validationType")
    certificate_type: Optional[CertificateType] = Field(default=None, description="The type of certificate", validation_alias="certificateType", serialization_alias="certificateType")
    warranty: Optional[StrictInt] = Field(default=None, description="The maximum amount of insurance in US dollars that will be paid to end users when a certificate is issued in error")
    issue_time: Optional[StrictStr] = Field(default=None, description="An indication of the time required for issuing a certificate during business hours", validation_alias="issueTime", serialization_alias="issueTime")
    included_domains: Optional[StrictInt] = Field(default=None, description="Number of included domains (multi domain only)", validation_alias="includedDomains", serialization_alias="includedDomains")
    max_domains: Optional[StrictInt] = Field(default=None, description="Maximum number of domains (multi domain only)", validation_alias="maxDomains", serialization_alias="maxDomains")
    renewal_window: Optional[StrictInt] = Field(default=None, description="The amount of days before the certificate can be renewed", validation_alias="renewalWindow", serialization_alias="renewalWindow")
    features: Optional[List[SslProductFeature]] = Field(default=None, description="Features available")
    required_fields: Optional[List[SslProductField]] = Field(default=None, description="Certificate request fields that are required for this product", validation_alias="requiredFields", serialization_alias="requiredFields")
    optional_fields: Optional[List[SslProductField]] = Field(default=None, description="Certificate request fields that can optionally be specified for this product", validation_alias="optionalFields", serialization_alias="optionalFields")
    periods: Optional[List[StrictInt]] = Field(default=None, description="Periods available, in months")
    renew_from: Optional[List[StrictStr]] = Field(default=None, description="List of product identifiers that can renew to this product", validation_alias="renewFrom", serialization_alias="renewFrom")
    __properties: ClassVar[List[str]] = ["product", "brand", "name", "validationType", "certificateType", "warranty", "issueTime", "includedDomains", "maxDomains", "renewalWindow", "features", "requiredFields", "optionalFields", "periods", "renewFrom"]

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
        """Create an instance of SparseSslProduct from a JSON string"""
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
        """Create an instance of SparseSslProduct from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "product": obj.get("product"),
            "brand": obj.get("brand"),
            "name": obj.get("name"),
            "validationType": obj.get("validationType"),
            "certificateType": obj.get("certificateType"),
            "warranty": obj.get("warranty"),
            "issueTime": obj.get("issueTime"),
            "includedDomains": obj.get("includedDomains"),
            "maxDomains": obj.get("maxDomains"),
            "renewalWindow": obj.get("renewalWindow"),
            "features": obj.get("features"),
            "requiredFields": obj.get("requiredFields"),
            "optionalFields": obj.get("optionalFields"),
            "periods": obj.get("periods"),
            "renewFrom": obj.get("renewFrom")
        }))
        return _obj


