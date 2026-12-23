# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import ConfigDict
from typing import Any, ClassVar, Dict, List
from realtimeregister.models.process import Process
from realtimeregister.models.process_billable import ProcessBillable
from realtimeregister.models.process_status import ProcessStatus
from realtimeregister.models.resume_type import ResumeType
from realtimeregister.models.set_customer_minimum_deposit_amount_command import SetCustomerMinimumDepositAmountCommand
from realtimeregister.models.srs_error import SrsError
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SetCustomerMinimumDepositAmountProcess(Process):
    """
    A process started with a SetCustomerMinimumDepositAmountCommand
    """ # noqa: E501
    command: SetCustomerMinimumDepositAmountCommand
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
        """Create an instance of SetCustomerMinimumDepositAmountProcess from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of command
        if self.command:
            _dict['command'] = self.command.to_dict()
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
        """Create an instance of SetCustomerMinimumDepositAmountProcess from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "reservation": obj.get("reservation"),
            "transaction": obj.get("transaction"),
            "refund": obj.get("refund"),
            "command": SetCustomerMinimumDepositAmountCommand.from_dict(obj["command"]) if obj.get("command") is not None else None,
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


