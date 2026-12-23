# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field
from typing import Any, ClassVar, Dict, List
from realtimeregister.models.certificate_dcv import CertificateDcv
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class ResendCertificateRequestCommand(BaseModel):
    """
    Command to resend the domain control validation of a certificate request process.
    """ # noqa: E501
    dcv: List[CertificateDcv] = Field(description="The domain control validation to use, one entry per common name to resend the validation for")
    __properties: ClassVar[List[str]] = ["dcv"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        # only ever sent: a field it does not have is a mistake, not a newer api
        extra="forbid",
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
        """Create an instance of ResendCertificateRequestCommand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in dcv (list)
        _items = []
        if self.dcv:
            for _item_dcv in self.dcv:
                _items.append(_item_dcv.to_dict() if _item_dcv is not None else None)
            _dict['dcv'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ResendCertificateRequestCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # a command is only ever sent: a field it does not have is refused, not dropped, and
        # a field is named by its wire or its python name, as in the constructor
        obj = tolerance.sent_fields(cls, obj)

        _obj = cls.model_validate({
            "dcv": [CertificateDcv.from_dict(_item) for _item in obj["dcv"]] if obj.get("dcv") is not None else None
        })
        return _obj


