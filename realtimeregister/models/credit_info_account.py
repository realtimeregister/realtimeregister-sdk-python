# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class CreditInfoAccount(BaseModel):
    """
    The credit for one currency account
    """ # noqa: E501
    currency: StrictStr = Field(description="The currency")
    balance: StrictInt = Field(description="The balance in the specified currency account, in cents")
    reservation: StrictInt = Field(description="The reservation in the specified currency account, in cents. This corresponds to funds reserved for in-process transactions")
    locked: StrictInt = Field(description="The locked funds in the specified currency, in cents. This will get credited to the customers account when it gets approved by the authorised person")
    primary: Optional[StrictBool] = Field(default=None, description="Whether this is the primary currency account")
    __properties: ClassVar[List[str]] = ["currency", "balance", "reservation", "locked", "primary"]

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
        """Create an instance of CreditInfoAccount from a JSON string"""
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
        """Create an instance of CreditInfoAccount from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "currency": obj.get("currency"),
            "balance": obj.get("balance"),
            "reservation": obj.get("reservation"),
            "locked": obj.get("locked"),
            "primary": obj.get("primary")
        }))
        return _obj


