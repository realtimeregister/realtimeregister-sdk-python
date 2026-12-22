# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.process_log import ProcessLog
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class TransferDomainResponse(BaseModel):
    """
    Response returned when transferring a domain.
    """ # noqa: E501
    domain_name: StrictStr = Field(description="The domain name", validation_alias="domainName", serialization_alias="domainName")
    expiry_date: Optional[datetime] = Field(default=None, description="The expiry date of the domain name", validation_alias="expiryDate", serialization_alias="expiryDate")
    requested_date: datetime = Field(description="The date the transfer was initiated", validation_alias="requestedDate", serialization_alias="requestedDate")
    action_date: Optional[datetime] = Field(default=None, description="The date the current status will expire", validation_alias="actionDate", serialization_alias="actionDate")
    registrar: Optional[StrictStr] = Field(default=None, description="The name of the new registrar, only available if this is an outgoing transfer")
    type: StrictStr = Field(description="The type of transfer: * `IN` - Transfer to your account * `OUT` - Transfer away from your account ")
    log: Optional[List[ProcessLog]] = Field(default=None, description="The log messages recorded during the transfer")
    process_id: StrictInt = Field(description="The process ID of the transfer", validation_alias="processId", serialization_alias="processId")
    status: StrictStr = Field(description="The status of the transfer: * `pendingfoa` - Transfer is pending approval from authorized contact * `pendingvalidation` - Transfer is pending registrant validation * `pending` - Transfer is pending at the registry * `approved` - Transfer has been approved by authorized contact * `cancelled` - Transfer has been cancelled by customer * `rejected` - Transfer has been rejected by registry or registrant * `failed` - Transfer has failed * `completed` - Transfer is completed ")
    __properties: ClassVar[List[str]] = ["domainName", "expiryDate", "requestedDate", "actionDate", "registrar", "type", "log", "processId", "status"]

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
        """Create an instance of TransferDomainResponse from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in log (list)
        _items = []
        if self.log:
            for _item_log in self.log:
                _items.append(_item_log.to_dict() if _item_log is not None else None)
            _dict['log'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of TransferDomainResponse from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "domainName": obj.get("domainName"),
            "expiryDate": obj.get("expiryDate"),
            "requestedDate": obj.get("requestedDate"),
            "actionDate": obj.get("actionDate"),
            "registrar": obj.get("registrar"),
            "type": obj.get("type"),
            "log": [ProcessLog.from_dict(_item) for _item in obj["log"]] if obj.get("log") is not None else None,
            "processId": obj.get("processId"),
            "status": obj.get("status")
        }))
        return _obj


