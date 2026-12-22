# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.notification_payload import NotificationPayload
from realtimeregister.models.quote_billable import QuoteBillable
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class ChargeCustomerProcessNotificationPayload(NotificationPayload):
    """
    The payload of a generic Notification with eventType ChargeCustomerEvent
    """ # noqa: E501
    currency: Optional[StrictStr] = Field(default=None, description="The currency of the charge")
    billables: Optional[List[QuoteBillable]] = Field(default=None, description="The billables charged")
    negative_currencies: Optional[List[StrictStr]] = Field(default=None, description="The currencies of the accounts that have a negative balance after the charge", validation_alias="negativeCurrencies", serialization_alias="negativeCurrencies")
    total: Optional[StrictInt] = Field(default=None, description="The total of the charge, in cents")
    account_negative_after_charge: Optional[StrictBool] = Field(default=None, description="Whether an account has a negative balance after the charge", validation_alias="accountNegativeAfterCharge", serialization_alias="accountNegativeAfterCharge")
    __properties: ClassVar[List[str]] = ["data", "currency", "billables", "negativeCurrencies", "total", "accountNegativeAfterCharge"]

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
        """Create an instance of ChargeCustomerProcessNotificationPayload from a JSON string"""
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
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ChargeCustomerProcessNotificationPayload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "data": obj.get("data"),
            "currency": obj.get("currency"),
            "billables": [QuoteBillable.from_dict(_item) for _item in obj["billables"]] if obj.get("billables") is not None else None,
            "negativeCurrencies": obj.get("negativeCurrencies"),
            "total": obj.get("total"),
            "accountNegativeAfterCharge": obj.get("accountNegativeAfterCharge")
        }))
        return _obj


