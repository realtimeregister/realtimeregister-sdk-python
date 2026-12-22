# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.notification_payload import NotificationPayload
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class ChangeNotificationPayload(NotificationPayload):
    """
    The payload of a DomainNotification or TransferDomainNotification, and of a generic Notification with eventType UpdateCustomerEvent, UpdateUserEvent, UserPasswordResetEvent or UpdateContactEvent
    """ # noqa: E501
    changed_properties_map: Optional[Dict[str, Annotated[List[Optional[StrictStr]], Field(min_length=2, max_length=2)]]] = Field(default=None, description="The properties that changed, by name: an array of the old and the new value", validation_alias="changedPropertiesMap", serialization_alias="changedPropertiesMap")
    empty: Optional[StrictBool] = Field(default=None, description="Whether no property changed")
    __properties: ClassVar[List[str]] = ["data", "changedPropertiesMap", "empty"]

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
        """Create an instance of ChangeNotificationPayload from a JSON string"""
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
        """Create an instance of ChangeNotificationPayload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "data": obj.get("data"),
            "changedPropertiesMap": obj.get("changedPropertiesMap"),
            "empty": obj.get("empty")
        }))
        return _obj


