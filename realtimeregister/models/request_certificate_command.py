# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.certificate_approver import CertificateApprover
from realtimeregister.models.certificate_dcv import CertificateDcv
from realtimeregister.models.certificate_request_language import CertificateRequestLanguage
from realtimeregister.models.command_billable import CommandBillable
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class RequestCertificateCommand(BaseModel):
    """
    Command to request a certificate.
    """ # noqa: E501
    billables: Optional[List[CommandBillable]] = Field(default=None, description="Acknowledgment of billables for this request")
    csr: StrictStr = Field(description="A valid Certificate Signing Request")
    domain_name: Optional[Annotated[str, Field(min_length=4, strict=True, max_length=255)]] = Field(default=None, description="Overrides the common name in the CSR, see requiredFields/optionalFields in the SSL product metadata for supported usage", validation_alias="domainName", serialization_alias="domainName")
    dcv: Optional[List[CertificateDcv]] = Field(default=None, description="List of DCVs for this certificate")
    san: Optional[List[StrictStr]] = Field(default=None, description="List of SAN domains, overrides the alternative names in the CSR, only applicable for multi domain certificates")
    organization: Optional[StrictStr] = Field(default=None, description="The organization, overrides the Organization field in the CSR")
    state: Optional[StrictStr] = Field(default=None, description="The state, taken from the CSR when not explicitly passed")
    address: Optional[StrictStr] = Field(default=None, description="The address, see requiredFields/optionalFields in the SSL product metadata for supported usage")
    postal_code: Optional[StrictStr] = Field(default=None, description="The postal code, see requiredFields/optionalFields in the SSL product metadata for supported usage", validation_alias="postalCode", serialization_alias="postalCode")
    city: Optional[StrictStr] = Field(default=None, description="The city, overrides the City field in the CSR")
    coc: Optional[StrictStr] = Field(default=None, description="Chamber Of Commerce identifier, see requiredFields/optionalFields in the SSL product metadata for supported usage")
    approver: Optional[CertificateApprover] = Field(default=None, description="Approver of the certificate, see requiredFields/optionalFields in the SSL product metadata for usage.")
    language: Optional[CertificateRequestLanguage] = Field(default=None, description="Preferred language for validations, if not supplied a default is selected based on the country. Supported languages may differ per provider.")
    auth_key: Optional[StrictBool] = Field(default=None, description="Use auth key validation for direct issuance, see requiredFields/optionalFields in the SSL product metadata for supported usage", validation_alias="authKey", serialization_alias="authKey")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer handle")
    product: StrictStr = Field(description="The product defines the type of certificate to create")
    sa_email: Optional[Annotated[str, Field(min_length=6, strict=True, max_length=255)]] = Field(default=None, description="Recipient for the Subscriber Agreement, see requiredFields/optionalFields in the SSL product metadata for supported usage", validation_alias="saEmail", serialization_alias="saEmail")
    period: StrictInt = Field(description="The validity period of the certificate in months. Multi year certificates are delivered as a subscription service.")
    country: Optional[StrictStr] = Field(default=None, description="The country, taken from the CSR when not explicitly passed")
    unique_value: Optional[StrictStr] = Field(default=None, description="A unique value used for the file based domain control validation, when not supplied it is generated", validation_alias="uniqueValue", serialization_alias="uniqueValue")
    __properties: ClassVar[List[str]] = ["billables", "csr", "domainName", "dcv", "san", "organization", "state", "address", "postalCode", "city", "coc", "approver", "language", "authKey", "customer", "product", "saEmail", "period", "country", "uniqueValue"]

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
        """Create an instance of RequestCertificateCommand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in dcv (list)
        _items = []
        if self.dcv:
            for _item_dcv in self.dcv:
                _items.append(_item_dcv.to_dict() if _item_dcv is not None else None)
            _dict['dcv'] = _items
        # override the default output from pydantic by calling `to_dict()` of approver
        if self.approver:
            _dict['approver'] = self.approver.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of RequestCertificateCommand from a dict"""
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
            "csr": obj.get("csr"),
            "domainName": obj.get("domainName"),
            "dcv": [CertificateDcv.from_dict(_item) for _item in obj["dcv"]] if obj.get("dcv") is not None else None,
            "san": obj.get("san"),
            "organization": obj.get("organization"),
            "state": obj.get("state"),
            "address": obj.get("address"),
            "postalCode": obj.get("postalCode"),
            "city": obj.get("city"),
            "coc": obj.get("coc"),
            "approver": CertificateApprover.from_dict(obj["approver"]) if obj.get("approver") is not None else None,
            "language": obj.get("language"),
            "authKey": obj.get("authKey"),
            "customer": obj.get("customer"),
            "product": obj.get("product"),
            "saEmail": obj.get("saEmail"),
            "period": obj.get("period"),
            "country": obj.get("country"),
            "uniqueValue": obj.get("uniqueValue")
        })
        return _obj


