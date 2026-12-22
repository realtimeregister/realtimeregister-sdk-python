# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import ConfigDict, Field
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.site_lock_notification import SiteLockNotification
from realtimeregister.models.site_lock_site_renewal_notification_payload import SiteLockSiteRenewalNotificationPayload
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SiteLockSiteRenewalReportNotification(SiteLockNotification):
    """
    The periodic report of the SiteLock sites renewing in the reporting period
    """ # noqa: E501
    payload: Optional[SiteLockSiteRenewalNotificationPayload] = Field(default=None, description="The sites in the report. Absent when the report exceeds the maximum number of entries.")
    start_date: datetime = Field(description="The start of the reporting period", validation_alias="startDate", serialization_alias="startDate")
    end_date: datetime = Field(description="The end of the reporting period", validation_alias="endDate", serialization_alias="endDate")
    __properties: ClassVar[List[str]] = ["id", "fireDate", "readDate", "acknowledgeDate", "deliveryDate", "message", "reason", "customer", "process", "payload", "eventType", "statusDetail", "notificationType", "isAsync", "processIdentifier", "processType", "site", "subjectStatus", "renewalDate", "startDate", "endDate"]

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
        """Create an instance of SiteLockSiteRenewalReportNotification from a JSON string"""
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
        """Create an instance of SiteLockSiteRenewalReportNotification from a dict"""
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
            "payload": SiteLockSiteRenewalNotificationPayload.from_dict(obj["payload"]) if obj.get("payload") is not None else None,
            "eventType": obj.get("eventType"),
            "statusDetail": obj.get("statusDetail"),
            "notificationType": obj.get("notificationType"),
            "isAsync": obj.get("isAsync"),
            "processIdentifier": obj.get("processIdentifier"),
            "processType": obj.get("processType"),
            "site": obj.get("site"),
            "subjectStatus": obj.get("subjectStatus"),
            "renewalDate": obj.get("renewalDate"),
            "startDate": obj.get("startDate"),
            "endDate": obj.get("endDate")
        }))
        return _obj


