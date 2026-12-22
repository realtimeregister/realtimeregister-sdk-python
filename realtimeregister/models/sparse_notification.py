# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.notification_payload import NotificationPayload
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseNotification(BaseModel):
    """
    A notification.

    Listed below are the generic notification fields. The eventType tells which type of notification it is, and so which fields it adds and which payload it carries.

    The shape a `fields` selection answers with: Notification with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full Notification and its guarantees back.
    """ # noqa: E501
    id: Optional[StrictInt] = Field(default=None, description="The ID of the notification")
    fire_date: Optional[datetime] = Field(default=None, description="The date the notification was fired", validation_alias="fireDate", serialization_alias="fireDate")
    read_date: Optional[datetime] = Field(default=None, description="The date the notification was read", validation_alias="readDate", serialization_alias="readDate")
    acknowledge_date: Optional[datetime] = Field(default=None, description="The date the notification was acknowledged", validation_alias="acknowledgeDate", serialization_alias="acknowledgeDate")
    delivery_date: Optional[datetime] = Field(default=None, description="The date the notification was delivered (via webhook)", validation_alias="deliveryDate", serialization_alias="deliveryDate")
    message: Optional[StrictStr] = Field(default=None, description="The message of the notification")
    reason: Optional[StrictStr] = Field(default=None, description="The reason of the notification")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer the notification belongs to")
    process: Optional[StrictInt] = Field(default=None, description="The ID of the process the notification was triggered from")
    payload: Optional[NotificationPayload] = Field(default=None, description="The payload of the notification. Its type depends on the eventType; the schema of an event type narrows it down to that type.")
    event_type: Optional[StrictStr] = Field(default=None, description="The event type of the notification, which determines its notification type and payload", validation_alias="eventType", serialization_alias="eventType")
    status_detail: Optional[StrictStr] = Field(default=None, description="Status detail of the subject at the time of the event", validation_alias="statusDetail", serialization_alias="statusDetail")
    notification_type: Optional[StrictStr] = Field(default=None, description="The notification type", validation_alias="notificationType", serialization_alias="notificationType")
    is_async: Optional[StrictBool] = Field(default=None, description="Flag indicating if the notification relates to an asynchronous event. An asynchronous event is any event which was not immediately completed or an event triggered by the system.", validation_alias="isAsync", serialization_alias="isAsync")
    process_identifier: Optional[StrictStr] = Field(default=None, description="The process identifier (i.e. domain name, host name, contact handle)", validation_alias="processIdentifier", serialization_alias="processIdentifier")
    process_type: Optional[StrictStr] = Field(default=None, description="The process type (i.e. domain, host, contact)", validation_alias="processType", serialization_alias="processType")
    __properties: ClassVar[List[str]] = ["id", "fireDate", "readDate", "acknowledgeDate", "deliveryDate", "message", "reason", "customer", "process", "payload", "eventType", "statusDetail", "notificationType", "isAsync", "processIdentifier", "processType"]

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
        """Create an instance of SparseNotification from a JSON string"""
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
        """Create an instance of SparseNotification from a dict"""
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
            "payload": NotificationPayload.from_dict(obj["payload"]) if obj.get("payload") is not None else None,
            "eventType": obj.get("eventType"),
            "statusDetail": obj.get("statusDetail"),
            "notificationType": obj.get("notificationType"),
            "isAsync": obj.get("isAsync"),
            "processIdentifier": obj.get("processIdentifier"),
            "processType": obj.get("processType")
        }))
        return _obj


