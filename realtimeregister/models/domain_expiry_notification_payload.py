# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.notification_payload import NotificationPayload
from realtimeregister.models.quote import Quote
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class DomainExpiryNotificationPayload(NotificationPayload):
    """
    The payload of a DomainExpiryReportNotification
    """ # noqa: E501
    renew_domains: Optional[Dict[str, datetime]] = Field(default=None, description="The domains that will be renewed automatically: their expiry date, by domain name", validation_alias="renewDomains", serialization_alias="renewDomains")
    renew_quotes: Optional[Dict[str, Quote]] = Field(default=None, description="The renewal quote of each domain that will be renewed, by domain name", validation_alias="renewQuotes", serialization_alias="renewQuotes")
    expire_domains: Optional[Dict[str, datetime]] = Field(default=None, description="The domains that will expire: their expiry date, by domain name", validation_alias="expireDomains", serialization_alias="expireDomains")
    renewal_windows: Optional[Dict[str, datetime]] = Field(default=None, description="The date before which each domain that will expire has to be renewed (its expiry date minus the expiry date offset of its registry), by domain name", validation_alias="renewalWindows", serialization_alias="renewalWindows")
    premium_domains: Optional[List[StrictStr]] = Field(default=None, description="The premium domains in the report", validation_alias="premiumDomains", serialization_alias="premiumDomains")
    current_credit: Optional[Dict[str, StrictInt]] = Field(default=None, description="The current balance of each account of the customer, in cents, by currency", validation_alias="currentCredit", serialization_alias="currentCredit")
    estimated_credit: Optional[Dict[str, StrictInt]] = Field(default=None, description="The estimated balance of each account of the customer at the end of the reporting period, in cents, by currency", validation_alias="estimatedCredit", serialization_alias="estimatedCredit")
    total_in_primary_currency: Optional[Dict[str, StrictInt]] = Field(default=None, description="The total of the renewal quotes in the primary currency of the customer: a single entry, the amount in cents by currency. Null when the customer has no primary currency.", validation_alias="totalInPrimaryCurrency", serialization_alias="totalInPrimaryCurrency")
    credit_critical: Optional[StrictBool] = Field(default=None, description="Whether the estimated balance is too low to cover the renewals", validation_alias="creditCritical", serialization_alias="creditCritical")
    quote_total: Optional[Dict[str, StrictInt]] = Field(default=None, description="The total of the renewal quotes, in cents, by currency", validation_alias="quoteTotal", serialization_alias="quoteTotal")
    __properties: ClassVar[List[str]] = ["data", "renewDomains", "renewQuotes", "expireDomains", "renewalWindows", "premiumDomains", "currentCredit", "estimatedCredit", "totalInPrimaryCurrency", "creditCritical", "quoteTotal"]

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
        """Create an instance of DomainExpiryNotificationPayload from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each value in renew_quotes (dict)
        _field_dict = {}
        if self.renew_quotes:
            for _key_renew_quotes in self.renew_quotes:
                _field_dict[_key_renew_quotes] = self.renew_quotes[_key_renew_quotes].to_dict() if self.renew_quotes[_key_renew_quotes] is not None else None
            _dict['renewQuotes'] = _field_dict
        # set to None if total_in_primary_currency (nullable) is None
        # and model_fields_set contains the field
        if self.total_in_primary_currency is None and "total_in_primary_currency" in self.model_fields_set:
            _dict['totalInPrimaryCurrency'] = None

        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of DomainExpiryNotificationPayload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "data": obj.get("data"),
            "renewDomains": obj.get("renewDomains"),
            "renewQuotes": dict(
                (_k, Quote.from_dict(_v))
                for _k, _v in obj["renewQuotes"].items()
            )
            if obj.get("renewQuotes") is not None
            else None,
            "expireDomains": obj.get("expireDomains"),
            "renewalWindows": obj.get("renewalWindows"),
            "premiumDomains": obj.get("premiumDomains"),
            "currentCredit": obj.get("currentCredit"),
            "estimatedCredit": obj.get("estimatedCredit"),
            "totalInPrimaryCurrency": obj.get("totalInPrimaryCurrency"),
            "creditCritical": obj.get("creditCritical"),
            "quoteTotal": obj.get("quoteTotal")
        }))
        return _obj


