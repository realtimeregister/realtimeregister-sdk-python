# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.contact_scope import ContactScope
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class ContactRestrictions(BaseModel):
    """
    Restrictions on a domain contact
    """ # noqa: E501
    min: StrictInt = Field(description="Minimum amount of contacts to be supplied")
    max: StrictInt = Field(description="Maximum amount of contacts to be supplied")
    required: StrictBool = Field(description="Whether the contact is required")
    organization_required: StrictBool = Field(description="Is the contact required to be an organization", validation_alias="organizationRequired", serialization_alias="organizationRequired")
    organization_allowed: StrictBool = Field(description="Is the contact allowed to be an organization", validation_alias="organizationAllowed", serialization_alias="organizationAllowed")
    allowed_countries: Optional[List[StrictStr]] = Field(default=None, description="The countries allowed for the contact", validation_alias="allowedCountries", serialization_alias="allowedCountries")
    scope: ContactScope = Field(description="The scope for the usage of this contact")
    __properties: ClassVar[List[str]] = ["min", "max", "required", "organizationRequired", "organizationAllowed", "allowedCountries", "scope"]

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
        """Create an instance of ContactRestrictions from a JSON string"""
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
        """Create an instance of ContactRestrictions from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "min": obj.get("min"),
            "max": obj.get("max"),
            "required": obj.get("required"),
            "organizationRequired": obj.get("organizationRequired"),
            "organizationAllowed": obj.get("organizationAllowed"),
            "allowedCountries": obj.get("allowedCountries"),
            "scope": obj.get("scope")
        }))
        return _obj


