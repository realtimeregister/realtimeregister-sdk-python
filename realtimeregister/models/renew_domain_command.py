# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.command_billable import CommandBillable
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class RenewDomainCommand(BaseModel):
    """
    Command to renew a domain.
    """ # noqa: E501
    billables: Optional[List[CommandBillable]] = Field(default=None, description="Acknowledgment of billables for this request")
    period: Optional[Annotated[int, Field(strict=True, ge=1)]] = Field(default=None, description="The period the domain has to be renewed for in months, if not specified the minimum renew length for the TLD will be used")
    expiry_date: Optional[datetime] = Field(default=None, description="The expiry date of the domain before the processing of the renew command. This optional field serves to prevent duplicate renews when reattempting a renew.", validation_alias="expiryDate", serialization_alias="expiryDate")
    __properties: ClassVar[List[str]] = ["billables", "period", "expiryDate"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        # only ever sent: a field it does not have is a mistake, not a newer api
        extra="forbid",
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
        """Create an instance of RenewDomainCommand from a JSON string"""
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
        """Create an instance of RenewDomainCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # sent, and answered as the command of a process. Read as part of an answer, a field it
        # does not have is skipped as in any answer; built by code, it is refused, and a field
        # is named by its wire or its python name, as in the constructor (tolerance.py)
        if not tolerance.answering():
            obj = tolerance.sent_fields(cls, obj)

        _obj = cls.model_validate({
            "billables": [CommandBillable.from_dict(_item) for _item in obj["billables"]] if obj.get("billables") is not None else None,
            "period": obj.get("period"),
            "expiryDate": obj.get("expiryDate")
        })
        return _obj


