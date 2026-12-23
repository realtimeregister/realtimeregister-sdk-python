# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.brand_template_media import BrandTemplateMedia
from realtimeregister.models.brand_template_name import BrandTemplateName
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseBrandTemplate(BaseModel):
    """
    A brand template

    The shape a `fields` selection answers with: BrandTemplate with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full BrandTemplate and its guarantees back.
    """ # noqa: E501
    contexts: Optional[List[StrictStr]] = Field(default=None, description="List of contexts in which this template can be used, \"base\" is the default, other contexts specify specific registries with a different base template")
    brand: Optional[StrictStr] = Field(default=None, description="The handle of the brand the template belongs to")
    name: Optional[BrandTemplateName] = Field(default=None, description="The name of the template")
    subject: Optional[Annotated[str, Field(min_length=1, strict=True, max_length=255)]] = Field(default=None, description="The subject, in case of a mail template")
    text: Optional[StrictStr] = Field(default=None, description="The plain text template, in case of a mail template")
    html: Optional[StrictStr] = Field(default=None, description="The HTML template")
    media: Optional[Dict[str, BrandTemplateMedia]] = Field(default=None, description="Media embedded in the template, keyed by name")
    __properties: ClassVar[List[str]] = ["contexts", "brand", "name", "subject", "text", "html", "media"]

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
        """Create an instance of SparseBrandTemplate from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each value in media (dict)
        _field_dict = {}
        if self.media:
            for _key_media in self.media:
                _field_dict[_key_media] = self.media[_key_media].to_dict() if self.media[_key_media] is not None else None
            _dict['media'] = _field_dict
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseBrandTemplate from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "contexts": obj.get("contexts"),
            "brand": obj.get("brand"),
            "name": obj.get("name"),
            "subject": obj.get("subject"),
            "text": obj.get("text"),
            "html": obj.get("html"),
            "media": dict(
                (_k, BrandTemplateMedia.from_dict(_v))
                for _k, _v in obj["media"].items()
            )
            if obj.get("media") is not None
            else None
        }))
        return _obj


