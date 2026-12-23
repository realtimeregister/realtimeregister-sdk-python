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

class CheckDomainResponse(BaseModel):
    """
    Response of a domain availability check.
    """ # noqa: E501
    available: StrictBool = Field(description="Indicates whether the domain name is available")
    reason: Optional[StrictStr] = Field(default=None, description="If not available, the reason why the domain name is not available")
    premium: Optional[StrictBool] = Field(default=None, description="Indicates whether the domain name is premium")
    price: Optional[StrictInt] = Field(default=None, description="The price for the action (if available create otherwise transfer) for the premium domain, in cents")
    renew_price: Optional[StrictInt] = Field(default=None, description="The price for the action renew for the premium domain, in cents", validation_alias="renewPrice", serialization_alias="renewPrice")
    currency: Optional[StrictStr] = Field(default=None, description="The currency for the action for the premium domain")
    __properties: ClassVar[List[str]] = ["available", "reason", "premium", "price", "renewPrice", "currency"]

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
        """Create an instance of CheckDomainResponse from a JSON string"""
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
        """Create an instance of CheckDomainResponse from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "available": obj.get("available"),
            "reason": obj.get("reason"),
            "premium": obj.get("premium"),
            "price": obj.get("price"),
            "renewPrice": obj.get("renewPrice"),
            "currency": obj.get("currency")
        }))
        return _obj


