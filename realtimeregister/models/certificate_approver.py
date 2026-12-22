# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class CertificateApprover(BaseModel):
    """
    The approver
    """ # noqa: E501
    first_name: StrictStr = Field(description="First name of the approver", validation_alias="firstName", serialization_alias="firstName")
    last_name: StrictStr = Field(description="Last name of the approver", validation_alias="lastName", serialization_alias="lastName")
    job_title: Optional[StrictStr] = Field(default=None, description="Job title of the approver", validation_alias="jobTitle", serialization_alias="jobTitle")
    email: Annotated[str, Field(min_length=6, strict=True, max_length=255)] = Field(description="Email address of the approver")
    voice: Annotated[str, Field(min_length=4, strict=True, max_length=17)] = Field(description="The voice telephone number of the approver")
    __properties: ClassVar[List[str]] = ["firstName", "lastName", "jobTitle", "email", "voice"]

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
        """Create an instance of CertificateApprover from a JSON string"""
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
        """Create an instance of CertificateApprover from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "firstName": obj.get("firstName"),
            "lastName": obj.get("lastName"),
            "jobTitle": obj.get("jobTitle"),
            "email": obj.get("email"),
            "voice": obj.get("voice")
        }))
        return _obj


