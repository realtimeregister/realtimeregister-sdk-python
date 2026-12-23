# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import ConfigDict, Field, StrictInt
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.acme_subscription_payload import AcmeSubscriptionPayload
from realtimeregister.models.notification_payload import NotificationPayload
from realtimeregister.models.quote import Quote
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class AcmeSubscriptionExpiryNotificationPayload(NotificationPayload):
    """
    The payload of an AcmeSubscriptionExpiryReportNotification
    """ # noqa: E501
    renew_subscriptions: Optional[List[AcmeSubscriptionPayload]] = Field(default=None, description="The subscriptions that will be renewed automatically", validation_alias="renewSubscriptions", serialization_alias="renewSubscriptions")
    renew_quotes: Optional[Dict[str, Quote]] = Field(default=None, description="The renewal quote of each subscription that will be renewed, by subscription ID", validation_alias="renewQuotes", serialization_alias="renewQuotes")
    expire_subscriptions: Optional[List[AcmeSubscriptionPayload]] = Field(default=None, description="The subscriptions that will expire", validation_alias="expireSubscriptions", serialization_alias="expireSubscriptions")
    current_credit: Optional[Dict[str, StrictInt]] = Field(default=None, description="The current balance of each account of the customer, in cents, by currency", validation_alias="currentCredit", serialization_alias="currentCredit")
    quote_total: Optional[Dict[str, StrictInt]] = Field(default=None, description="The total of the renewal quotes, in cents, by currency", validation_alias="quoteTotal", serialization_alias="quoteTotal")
    __properties: ClassVar[List[str]] = ["data", "renewSubscriptions", "renewQuotes", "expireSubscriptions", "currentCredit", "quoteTotal"]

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
        """Create an instance of AcmeSubscriptionExpiryNotificationPayload from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in renew_subscriptions (list)
        _items = []
        if self.renew_subscriptions:
            for _item_renew_subscriptions in self.renew_subscriptions:
                _items.append(_item_renew_subscriptions.to_dict() if _item_renew_subscriptions is not None else None)
            _dict['renewSubscriptions'] = _items
        # override the default output from pydantic by calling `to_dict()` of each value in renew_quotes (dict)
        _field_dict = {}
        if self.renew_quotes:
            for _key_renew_quotes in self.renew_quotes:
                _field_dict[_key_renew_quotes] = self.renew_quotes[_key_renew_quotes].to_dict() if self.renew_quotes[_key_renew_quotes] is not None else None
            _dict['renewQuotes'] = _field_dict
        # override the default output from pydantic by calling `to_dict()` of each item in expire_subscriptions (list)
        _items = []
        if self.expire_subscriptions:
            for _item_expire_subscriptions in self.expire_subscriptions:
                _items.append(_item_expire_subscriptions.to_dict() if _item_expire_subscriptions is not None else None)
            _dict['expireSubscriptions'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of AcmeSubscriptionExpiryNotificationPayload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "data": obj.get("data"),
            "renewSubscriptions": [AcmeSubscriptionPayload.from_dict(_item) for _item in obj["renewSubscriptions"]] if obj.get("renewSubscriptions") is not None else None,
            "renewQuotes": dict(
                (_k, Quote.from_dict(_v))
                for _k, _v in obj["renewQuotes"].items()
            )
            if obj.get("renewQuotes") is not None
            else None,
            "expireSubscriptions": [AcmeSubscriptionPayload.from_dict(_item) for _item in obj["expireSubscriptions"]] if obj.get("expireSubscriptions") is not None else None,
            "currentCredit": obj.get("currentCredit"),
            "quoteTotal": obj.get("quoteTotal")
        }))
        return _obj


