# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Union
from typing_extensions import Annotated
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SetNegativeBalanceCommand(BaseModel):
    """
    The command of a billing negativeBalance process.
    """ # noqa: E501
    minimum_markup: Annotated[int, Field(strict=True, ge=0)] = Field(description="The minimum markup on a negative balance, in cents", validation_alias="minimumMarkup", serialization_alias="minimumMarkup")
    limit: Annotated[int, Field(strict=True, ge=0)] = Field(description="The negative balance limit, in cents")
    soft_limit: Annotated[int, Field(strict=True, ge=0)] = Field(description="The soft negative balance limit, in cents", validation_alias="softLimit", serialization_alias="softLimit")
    account_lock: Annotated[int, Field(strict=True, ge=1)] = Field(validation_alias="accountLock", serialization_alias="accountLock")
    currency: StrictStr
    markup: Dict[str, Union[StrictFloat, StrictInt]]
    __properties: ClassVar[List[str]] = ["minimumMarkup", "limit", "softLimit", "accountLock", "currency", "markup"]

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
        """Create an instance of SetNegativeBalanceCommand from a JSON string"""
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
        """Create an instance of SetNegativeBalanceCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "minimumMarkup": obj.get("minimumMarkup"),
            "limit": obj.get("limit"),
            "softLimit": obj.get("softLimit"),
            "accountLock": obj.get("accountLock"),
            "currency": obj.get("currency"),
            "markup": obj.get("markup")
        }))
        return _obj


