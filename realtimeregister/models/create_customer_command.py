# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.customer_feature import CustomerFeature
from realtimeregister.models.gender import Gender
from realtimeregister.models.language import Language
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class CreateCustomerCommand(BaseModel):
    """
    The command of a customer create process.
    """ # noqa: E501
    organization: StrictStr
    organization_latin: Optional[StrictStr] = Field(default=None, validation_alias="organizationLatin", serialization_alias="organizationLatin")
    name: StrictStr
    gender: Optional[Gender] = None
    address_line: Annotated[List[StrictStr], Field(min_length=1, max_length=3)] = Field(validation_alias="addressLine", serialization_alias="addressLine")
    postal_code: StrictStr = Field(validation_alias="postalCode", serialization_alias="postalCode")
    city: StrictStr
    state: Optional[StrictStr] = None
    country: StrictStr
    email: Annotated[str, Field(min_length=6, strict=True, max_length=255)]
    voice: Annotated[str, Field(min_length=4, strict=True, max_length=17)]
    fax: Optional[Annotated[str, Field(min_length=4, strict=True, max_length=17)]] = None
    vat_number: Optional[StrictStr] = Field(default=None, validation_alias="vatNumber", serialization_alias="vatNumber")
    coc: Optional[StrictStr] = None
    language: Language
    features: Optional[List[CustomerFeature]] = None
    role: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = None
    __properties: ClassVar[List[str]] = ["organization", "organizationLatin", "name", "gender", "addressLine", "postalCode", "city", "state", "country", "email", "voice", "fax", "vatNumber", "coc", "language", "features", "role"]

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
        """Create an instance of CreateCustomerCommand from a JSON string"""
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
        """Create an instance of CreateCustomerCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "organization": obj.get("organization"),
            "organizationLatin": obj.get("organizationLatin"),
            "name": obj.get("name"),
            "gender": obj.get("gender"),
            "addressLine": obj.get("addressLine"),
            "postalCode": obj.get("postalCode"),
            "city": obj.get("city"),
            "state": obj.get("state"),
            "country": obj.get("country"),
            "email": obj.get("email"),
            "voice": obj.get("voice"),
            "fax": obj.get("fax"),
            "vatNumber": obj.get("vatNumber"),
            "coc": obj.get("coc"),
            "language": obj.get("language"),
            "features": obj.get("features"),
            "role": obj.get("role")
        }))
        return _obj


