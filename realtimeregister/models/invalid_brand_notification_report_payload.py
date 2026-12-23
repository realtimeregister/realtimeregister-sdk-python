# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.notification_payload import NotificationPayload
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class InvalidBrandNotificationReportPayload(NotificationPayload):
    """
    The payload of a generic Notification with eventType InvalidBrandEvent
    """ # noqa: E501
    invalid_spf: Optional[Dict[str, datetime]] = Field(default=None, description="The brands with an invalid SPF record: the date the problem was first seen, by brand", validation_alias="invalidSpf", serialization_alias="invalidSpf")
    invalid_dkim: Optional[Dict[str, datetime]] = Field(default=None, description="The brands with an invalid DKIM record: the date the problem was first seen, by brand", validation_alias="invalidDkim", serialization_alias="invalidDkim")
    missing_mail_record: Optional[Dict[str, datetime]] = Field(default=None, description="The brands whose email domain has no MX, A or AAAA record: the date the problem was first seen, by brand", validation_alias="missingMailRecord", serialization_alias="missingMailRecord")
    reset_email: Optional[List[StrictStr]] = Field(default=None, description="The brands whose email settings were reset", validation_alias="resetEmail", serialization_alias="resetEmail")
    empty: Optional[StrictBool] = Field(default=None, description="Whether the report has no entries")
    __properties: ClassVar[List[str]] = ["data", "invalidSpf", "invalidDkim", "missingMailRecord", "resetEmail", "empty"]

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
        """Create an instance of InvalidBrandNotificationReportPayload from a JSON string"""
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
        """Create an instance of InvalidBrandNotificationReportPayload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "data": obj.get("data"),
            "invalidSpf": obj.get("invalidSpf"),
            "invalidDkim": obj.get("invalidDkim"),
            "missingMailRecord": obj.get("missingMailRecord"),
            "resetEmail": obj.get("resetEmail"),
            "empty": obj.get("empty")
        }))
        return _obj


