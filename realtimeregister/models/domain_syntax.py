# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.idn_type import IdnType
from realtimeregister.models.language_code import LanguageCode
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class DomainSyntax(BaseModel):
    """
    Syntax restrictions on the domain name
    """ # noqa: E501
    min_length: StrictInt = Field(description="The minimum length of the domain name", validation_alias="minLength", serialization_alias="minLength")
    max_length: StrictInt = Field(description="The maximum length of the domain name", validation_alias="maxLength", serialization_alias="maxLength")
    idn_type: Optional[IdnType] = Field(default=None, description="The IDN standard the TLD applies", validation_alias="idnType", serialization_alias="idnType")
    allowed_characters: Optional[StrictStr] = Field(default=None, description="The characters allowed in the domain name", validation_alias="allowedCharacters", serialization_alias="allowedCharacters")
    language_codes: Optional[Dict[str, LanguageCode]] = Field(default=None, description="The language codes supported by the TLD, keyed by language code", validation_alias="languageCodes", serialization_alias="languageCodes")
    idn_support: StrictBool = Field(description="Whether the TLD supports internationalized domain names", validation_alias="idnSupport", serialization_alias="idnSupport")
    __properties: ClassVar[List[str]] = ["minLength", "maxLength", "idnType", "allowedCharacters", "languageCodes", "idnSupport"]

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
        """Create an instance of DomainSyntax from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each value in language_codes (dict)
        _field_dict = {}
        if self.language_codes:
            for _key_language_codes in self.language_codes:
                _field_dict[_key_language_codes] = self.language_codes[_key_language_codes].to_dict() if self.language_codes[_key_language_codes] is not None else None
            _dict['languageCodes'] = _field_dict
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of DomainSyntax from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "minLength": obj.get("minLength"),
            "maxLength": obj.get("maxLength"),
            "idnType": obj.get("idnType"),
            "allowedCharacters": obj.get("allowedCharacters"),
            "languageCodes": dict(
                (_k, LanguageCode.from_dict(_v))
                for _k, _v in obj["languageCodes"].items()
            )
            if obj.get("languageCodes") is not None
            else None,
            "idnSupport": obj.get("idnSupport")
        }))
        return _obj


