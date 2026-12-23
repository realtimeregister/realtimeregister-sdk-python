# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.bulk_push_brand_option import BulkPushBrandOption
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class BulkPushTransferCommand(BaseModel):
    """
    The command of a customer bulkPushTransfer process.
    """ # noqa: E501
    customer: Annotated[str, Field(min_length=3, strict=True, max_length=40)]
    from_customer: Annotated[str, Field(min_length=3, strict=True, max_length=40)] = Field(validation_alias="fromCustomer", serialization_alias="fromCustomer")
    prefix: Optional[StrictStr] = None
    brand_handling: BulkPushBrandOption = Field(validation_alias="brandHandling", serialization_alias="brandHandling")
    brand_to_use: Optional[StrictStr] = Field(default=None, validation_alias="brandToUse", serialization_alias="brandToUse")
    domain_names: Annotated[List[StrictStr], Field(min_length=1)] = Field(validation_alias="domainNames", serialization_alias="domainNames")
    __properties: ClassVar[List[str]] = ["customer", "fromCustomer", "prefix", "brandHandling", "brandToUse", "domainNames"]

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
        """Create an instance of BulkPushTransferCommand from a JSON string"""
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
        """Create an instance of BulkPushTransferCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "customer": obj.get("customer"),
            "fromCustomer": obj.get("fromCustomer"),
            "prefix": obj.get("prefix"),
            "brandHandling": obj.get("brandHandling"),
            "brandToUse": obj.get("brandToUse"),
            "domainNames": obj.get("domainNames")
        }))
        return _obj


