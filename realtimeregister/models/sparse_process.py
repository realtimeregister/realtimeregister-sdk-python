# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.process_billable import ProcessBillable
from realtimeregister.models.process_status import ProcessStatus
from realtimeregister.models.resume_type import ResumeType
from realtimeregister.models.srs_error import SrsError
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseProcess(BaseModel):
    """
    A process

    The shape a `fields` selection answers with: Process with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full Process and its guarantees back.
    """ # noqa: E501
    reservation: Optional[Dict[str, StrictInt]] = Field(default=None, description="Account reservation made for this process, map of currency and amount in cents")
    transaction: Optional[Dict[str, StrictInt]] = Field(default=None, description="Account transaction made for this process, map of currency and amount in cents")
    refund: Optional[Dict[str, StrictInt]] = Field(default=None, description="Account refund made for this process, map of currency and amount in cents")
    command: Any = Field(default=None, description="The content of the command used to start the process, its shape depends on the commandType")
    id: Optional[StrictInt] = Field(default=None, description="The process ID")
    user: Optional[StrictStr] = Field(default=None, description="The user that initiated the process, formatted as `{customerHandle}/{loginName}`")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer the process belongs to")
    status: Optional[ProcessStatus] = Field(default=None, description="Status of the process")
    created_date: Optional[datetime] = Field(default=None, description="The date the process was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the process was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    started_date: Optional[datetime] = Field(default=None, description="The date the process was started", validation_alias="startedDate", serialization_alias="startedDate")
    type: Optional[StrictStr] = Field(default=None, description="The type of entity this process relates to, one of: `acme`, `billing`, `brand`, `brandTemplate`, `certificate`, `contact`, `contract`, `customer`, `dnstemplate`, `domain`, `host`, `notificationRule`, `notificationSchedule`, `process`, `registry-contact`, `role`, `sitelockAccount`, `sitelockSite`, `user`, `userrole`, `zone`")
    identifier: Optional[StrictStr] = Field(default=None, description="The identifier of entity this process relates to (e.g. the domain name or contact handle)")
    action: Optional[StrictStr] = Field(default=None, description="The action performed on the entity this process relates to, one of: `activate`, `addwebauthn`, `autoDelete`, `autoRenew`, `autoUpdate`, `bulkPushTransfer`, `charge`, `create`, `createapikey`, `createhmackey`, `createrecoverykeys`, `credit`, `deactivate`, `deactivatemfa`, `deactivatetotp`, `delete`, `deleteapikey`, `deletewebauthn`, `deposit`, `import`, `incomingInternalTransfer`, `incomingTransfer`, `keyRollover`, `minimumDepositAmount`, `negativeBalance`, `negativeBalanceReached`, `outgoingInternalTransfer`, `outgoingTransfer`, `pushTransfer`, `refund`, `reissue`, `renew`, `request`, `resetPassword`, `restore`, `revoke`, `setuptotp`, `sign`, `split`, `sync`, `update`, `validate`, `watermarks`")
    resume_types: Optional[List[ResumeType]] = Field(default=None, description="The possible resume types for the process", validation_alias="resumeTypes", serialization_alias="resumeTypes")
    billables: Optional[List[ProcessBillable]] = Field(default=None, description="The products billed in this process")
    error: Optional[SrsError] = Field(default=None, description="The content of the error returned by the process")
    status_detail: Optional[StrictStr] = Field(default=None, description="Status detail of the process, a more detailed explanation why a process is in current status", validation_alias="statusDetail", serialization_alias="statusDetail")
    command_type: Optional[StrictStr] = Field(default=None, description="The type of the command used to start the process, which determines the shape of the command", validation_alias="commandType", serialization_alias="commandType")
    __properties: ClassVar[List[str]] = ["reservation", "transaction", "refund", "command", "id", "user", "customer", "status", "createdDate", "updatedDate", "startedDate", "type", "identifier", "action", "resumeTypes", "billables", "error", "statusDetail", "commandType"]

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
        """Create an instance of SparseProcess from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of error
        if self.error:
            _dict['error'] = self.error.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseProcess from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "reservation": obj.get("reservation"),
            "transaction": obj.get("transaction"),
            "refund": obj.get("refund"),
            "command": obj.get("command"),
            "id": obj.get("id"),
            "user": obj.get("user"),
            "customer": obj.get("customer"),
            "status": obj.get("status"),
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "startedDate": obj.get("startedDate"),
            "type": obj.get("type"),
            "identifier": obj.get("identifier"),
            "action": obj.get("action"),
            "resumeTypes": obj.get("resumeTypes"),
            "billables": [ProcessBillable.from_dict(_item) for _item in obj["billables"]] if obj.get("billables") is not None else None,
            "error": SrsError.from_dict(obj["error"]) if obj.get("error") is not None else None,
            "statusDetail": obj.get("statusDetail"),
            "commandType": obj.get("commandType")
        }))
        return _obj


