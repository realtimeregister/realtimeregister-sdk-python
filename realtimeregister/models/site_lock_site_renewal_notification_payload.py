# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import ConfigDict, Field, StrictInt
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.notification_payload import NotificationPayload
from realtimeregister.models.quote import Quote
from realtimeregister.models.site_lock_site_payload import SiteLockSitePayload
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SiteLockSiteRenewalNotificationPayload(NotificationPayload):
    """
    The payload of a SiteLockSiteRenewalReportNotification
    """ # noqa: E501
    renew_sites: Optional[Dict[str, SiteLockSitePayload]] = Field(default=None, description="The sites that will be renewed, by domain name", validation_alias="renewSites", serialization_alias="renewSites")
    renew_quotes: Optional[Dict[str, Quote]] = Field(default=None, description="The renewal quote of each site that will be renewed, by domain name", validation_alias="renewQuotes", serialization_alias="renewQuotes")
    current_credit: Optional[Dict[str, StrictInt]] = Field(default=None, description="The current balance of each account of the customer, in cents, by currency", validation_alias="currentCredit", serialization_alias="currentCredit")
    quote_total: Optional[Dict[str, StrictInt]] = Field(default=None, description="The total of the renewal quotes, in cents, by currency", validation_alias="quoteTotal", serialization_alias="quoteTotal")
    __properties: ClassVar[List[str]] = ["data", "renewSites", "renewQuotes", "currentCredit", "quoteTotal"]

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
        """Create an instance of SiteLockSiteRenewalNotificationPayload from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each value in renew_sites (dict)
        _field_dict = {}
        if self.renew_sites:
            for _key_renew_sites in self.renew_sites:
                _field_dict[_key_renew_sites] = self.renew_sites[_key_renew_sites].to_dict() if self.renew_sites[_key_renew_sites] is not None else None
            _dict['renewSites'] = _field_dict
        # override the default output from pydantic by calling `to_dict()` of each value in renew_quotes (dict)
        _field_dict = {}
        if self.renew_quotes:
            for _key_renew_quotes in self.renew_quotes:
                _field_dict[_key_renew_quotes] = self.renew_quotes[_key_renew_quotes].to_dict() if self.renew_quotes[_key_renew_quotes] is not None else None
            _dict['renewQuotes'] = _field_dict
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SiteLockSiteRenewalNotificationPayload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "data": obj.get("data"),
            "renewSites": dict(
                (_k, SiteLockSitePayload.from_dict(_v))
                for _k, _v in obj["renewSites"].items()
            )
            if obj.get("renewSites") is not None
            else None,
            "renewQuotes": dict(
                (_k, Quote.from_dict(_v))
                for _k, _v in obj["renewQuotes"].items()
            )
            if obj.get("renewQuotes") is not None
            else None,
            "currentCredit": obj.get("currentCredit"),
            "quoteTotal": obj.get("quoteTotal")
        }))
        return _obj


