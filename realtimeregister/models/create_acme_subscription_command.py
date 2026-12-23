# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.certificate_approver import CertificateApprover
from realtimeregister.models.command_billable import CommandBillable
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class CreateACMESubscriptionCommand(BaseModel):
    """
    Command to create an ACME subscription.
    """ # noqa: E501
    billables: Optional[List[CommandBillable]] = Field(default=None, description="Acknowledgment of billables for this request")
    domain_names: Optional[Annotated[List[StrictStr], Field(min_length=1)]] = Field(default=None, description="The domain names to include in the subscription", validation_alias="domainNames", serialization_alias="domainNames")
    organization: Optional[StrictStr] = Field(default=None, description="The organization, see requiredFields/optionalFields in the SSL product metadata for supported usage")
    country: Optional[StrictStr] = Field(default=None, description="The ISO 3166-1 alpha-2 country code, see requiredFields/optionalFields in the SSL product metadata for supported usage")
    state: Optional[StrictStr] = Field(default=None, description="The state, see requiredFields/optionalFields in the SSL product metadata for supported usage")
    address: Optional[StrictStr] = Field(default=None, description="The address, see requiredFields/optionalFields in the SSL product metadata for supported usage")
    postal_code: Optional[StrictStr] = Field(default=None, description="The postal code, see requiredFields/optionalFields in the SSL product metadata for supported usage", validation_alias="postalCode", serialization_alias="postalCode")
    city: Optional[StrictStr] = Field(default=None, description="The city, see requiredFields/optionalFields in the SSL product metadata for supported usage")
    approver: Optional[CertificateApprover] = Field(default=None, description="The approver of the ACME subscription, see requiredFields/optionalFields in the SSL product metadata for usage")
    auto_renew: Optional[StrictBool] = Field(default=None, description="Automatically renew the subscription", validation_alias="autoRenew", serialization_alias="autoRenew")
    product: StrictStr = Field(description="The product defines the type of certificate to create")
    period: StrictInt = Field(description="The validity period of the subscription in months")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer handle")
    __properties: ClassVar[List[str]] = ["billables", "domainNames", "organization", "country", "state", "address", "postalCode", "city", "approver", "autoRenew", "product", "period", "customer"]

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
        """Create an instance of CreateACMESubscriptionCommand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of approver
        if self.approver:
            _dict['approver'] = self.approver.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of CreateACMESubscriptionCommand from a dict"""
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
            "domainNames": obj.get("domainNames"),
            "organization": obj.get("organization"),
            "country": obj.get("country"),
            "state": obj.get("state"),
            "address": obj.get("address"),
            "postalCode": obj.get("postalCode"),
            "city": obj.get("city"),
            "approver": CertificateApprover.from_dict(obj["approver"]) if obj.get("approver") is not None else None,
            "autoRenew": obj.get("autoRenew"),
            "product": obj.get("product"),
            "period": obj.get("period"),
            "customer": obj.get("customer")
        })
        return _obj


