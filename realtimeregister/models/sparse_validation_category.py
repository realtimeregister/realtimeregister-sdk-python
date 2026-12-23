# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.validation_terms import ValidationTerms
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseValidationCategory(BaseModel):
    """
    A contact validation category

    The shape a `fields` selection answers with: ValidationCategory with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full ValidationCategory and its guarantees back.
    """ # noqa: E501
    name: Optional[StrictStr] = Field(default=None, description="The validation category name")
    description: Optional[StrictStr] = Field(default=None, description="The description of the validation category")
    fields: Optional[List[StrictStr]] = Field(default=None, description="The contact fields which have to be validated, left out for a category that only requires accepting its terms")
    terms: Optional[List[ValidationTerms]] = Field(default=None, description="The terms and conditions for the validation category")
    max_age: Optional[StrictInt] = Field(default=None, description="The maximum age of a validation in days, after which the contact has to be validated again", validation_alias="maxAge", serialization_alias="maxAge")
    __properties: ClassVar[List[str]] = ["name", "description", "fields", "terms", "maxAge"]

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
        """Create an instance of SparseValidationCategory from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in terms (list)
        _items = []
        if self.terms:
            for _item_terms in self.terms:
                _items.append(_item_terms.to_dict() if _item_terms is not None else None)
            _dict['terms'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseValidationCategory from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "name": obj.get("name"),
            "description": obj.get("description"),
            "fields": obj.get("fields"),
            "terms": [ValidationTerms.from_dict(_item) for _item in obj["terms"]] if obj.get("terms") is not None else None,
            "maxAge": obj.get("maxAge")
        }))
        return _obj


