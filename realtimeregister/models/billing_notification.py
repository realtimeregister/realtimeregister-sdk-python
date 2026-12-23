# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.notification import Notification
from realtimeregister.models.string_based_notification_payload import StringBasedNotificationPayload
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class BillingNotification(Notification):
    """
    A notification about the balance of the account of the customer
    """ # noqa: E501
    payload: Optional[StringBasedNotificationPayload] = Field(default=None, description="Only on the notifications for the sales department; carries no fields of its own.")
    watermark: Optional[StrictInt] = Field(default=None, description="The balance watermark that was reached, in cents (WatermarkReachedEvent)")
    currency: Optional[StrictStr] = Field(default=None, description="The currency of the account")
    balance: Optional[StrictInt] = Field(default=None, description="The balance of the account, in cents (NegativeBalanceEvent)")
    negative_since_date: Optional[datetime] = Field(default=None, description="The date the balance of the account became negative (NegativeBalanceEvent)", validation_alias="negativeSinceDate", serialization_alias="negativeSinceDate")
    negative_currency: Optional[StrictStr] = Field(default=None, description="The currency of the negative balance settings", validation_alias="negativeCurrency", serialization_alias="negativeCurrency")
    negative_limit: Optional[StrictInt] = Field(default=None, description="The negative balance limit of the account, in cents", validation_alias="negativeLimit", serialization_alias="negativeLimit")
    negative_soft_limit: Optional[StrictInt] = Field(default=None, description="The soft negative balance limit of the account, in cents", validation_alias="negativeSoftLimit", serialization_alias="negativeSoftLimit")
    days_until_locked: Optional[StrictInt] = Field(default=None, description="The number of days until the account is locked", validation_alias="daysUntilLocked", serialization_alias="daysUntilLocked")
    __properties: ClassVar[List[str]] = ["id", "fireDate", "readDate", "acknowledgeDate", "deliveryDate", "message", "reason", "customer", "process", "payload", "eventType", "statusDetail", "notificationType", "isAsync", "processIdentifier", "processType", "watermark", "currency", "balance", "negativeSinceDate", "negativeCurrency", "negativeLimit", "negativeSoftLimit", "daysUntilLocked"]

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
        """Create an instance of BillingNotification from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of payload
        if self.payload:
            _dict['payload'] = self.payload.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of BillingNotification from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "id": obj.get("id"),
            "fireDate": obj.get("fireDate"),
            "readDate": obj.get("readDate"),
            "acknowledgeDate": obj.get("acknowledgeDate"),
            "deliveryDate": obj.get("deliveryDate"),
            "message": obj.get("message"),
            "reason": obj.get("reason"),
            "customer": obj.get("customer"),
            "process": obj.get("process"),
            "payload": StringBasedNotificationPayload.from_dict(obj["payload"]) if obj.get("payload") is not None else None,
            "eventType": obj.get("eventType"),
            "statusDetail": obj.get("statusDetail"),
            "notificationType": obj.get("notificationType"),
            "isAsync": obj.get("isAsync"),
            "processIdentifier": obj.get("processIdentifier"),
            "processType": obj.get("processType"),
            "watermark": obj.get("watermark"),
            "currency": obj.get("currency"),
            "balance": obj.get("balance"),
            "negativeSinceDate": obj.get("negativeSinceDate"),
            "negativeCurrency": obj.get("negativeCurrency"),
            "negativeLimit": obj.get("negativeLimit"),
            "negativeSoftLimit": obj.get("negativeSoftLimit"),
            "daysUntilLocked": obj.get("daysUntilLocked")
        }))
        return _obj


