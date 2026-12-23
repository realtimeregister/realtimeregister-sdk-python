# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class Promo(BaseModel):
    """
    A price promotion
    """ # noqa: E501
    product: StrictStr = Field(description="The product")
    action: StrictStr = Field(description="The action")
    currency: StrictStr = Field(description="The currency for the product")
    price: StrictInt = Field(description="The price for the action for the product, in cents")
    from_date: datetime = Field(description="The effective date of the price change", validation_alias="fromDate", serialization_alias="fromDate")
    end_date: datetime = Field(description="The end date of the promo", validation_alias="endDate", serialization_alias="endDate")
    active: StrictBool = Field(description="Whether or not the promo is active for your account. If not, see the portal for requirements to participate in the promo.")
    __properties: ClassVar[List[str]] = ["product", "action", "currency", "price", "fromDate", "endDate", "active"]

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
        """Create an instance of Promo from a JSON string"""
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
        """Create an instance of Promo from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "product": obj.get("product"),
            "action": obj.get("action"),
            "currency": obj.get("currency"),
            "price": obj.get("price"),
            "fromDate": obj.get("fromDate"),
            "endDate": obj.get("endDate"),
            "active": obj.get("active")
        }))
        return _obj


