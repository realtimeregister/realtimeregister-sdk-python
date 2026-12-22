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
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class IcannRdeDepositNotificationPayload(NotificationPayload):
    """
    The payload of an IcannRdeDepositNotification
    """ # noqa: E501
    error: Optional[Dict[str, Any]] = Field(default=None, description="The Java exception the deposit failed with, as serialised, including its stack trace")
    status: Optional[StrictStr] = Field(default=None, description="The status of the deposit")
    iana_id: Optional[StrictInt] = Field(default=None, description="The IANA ID of the registrar", validation_alias="ianaId", serialization_alias="ianaId")
    start_date: Optional[datetime] = Field(default=None, description="The start of the deposit", validation_alias="startDate", serialization_alias="startDate")
    end_date: Optional[datetime] = Field(default=None, description="The end of the deposit", validation_alias="endDate", serialization_alias="endDate")
    domain_count_per_tld: Optional[Dict[str, StrictInt]] = Field(default=None, description="The number of domains in the deposit, by TLD", validation_alias="domainCountPerTld", serialization_alias="domainCountPerTld")
    max_domain_id: Optional[StrictInt] = Field(default=None, description="The highest domain ID in the deposit", validation_alias="maxDomainId", serialization_alias="maxDomainId")
    incremental: Optional[StrictBool] = Field(default=None, description="Whether the deposit is incremental")
    files: Optional[Dict[str, StrictInt]] = Field(default=None, description="The files of the deposit: their size in bytes, by file name")
    domain_count: Optional[StrictInt] = Field(default=None, description="The number of domains in the deposit", validation_alias="domainCount", serialization_alias="domainCount")
    contact_count: Optional[StrictInt] = Field(default=None, description="The number of contacts in the deposit", validation_alias="contactCount", serialization_alias="contactCount")
    __properties: ClassVar[List[str]] = ["data", "error", "status", "ianaId", "startDate", "endDate", "domainCountPerTld", "maxDomainId", "incremental", "files", "domainCount", "contactCount"]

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
        """Create an instance of IcannRdeDepositNotificationPayload from a JSON string"""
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
        """Create an instance of IcannRdeDepositNotificationPayload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "data": obj.get("data"),
            "error": obj.get("error"),
            "status": obj.get("status"),
            "ianaId": obj.get("ianaId"),
            "startDate": obj.get("startDate"),
            "endDate": obj.get("endDate"),
            "domainCountPerTld": obj.get("domainCountPerTld"),
            "maxDomainId": obj.get("maxDomainId"),
            "incremental": obj.get("incremental"),
            "files": obj.get("files"),
            "domainCount": obj.get("domainCount"),
            "contactCount": obj.get("contactCount")
        }))
        return _obj


