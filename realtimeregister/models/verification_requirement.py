# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.contact_verification_claim import ContactVerificationClaim
from realtimeregister.models.contact_verification_method import ContactVerificationMethod
from realtimeregister.models.contact_verification_proof import ContactVerificationProof
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class VerificationRequirement(BaseModel):
    """
    A requirement the verification of the registrant has to meet
    """ # noqa: E501
    claims: Optional[List[ContactVerificationClaim]] = Field(default=None, description="The claims of which any must be present in the verification")
    methods: Optional[List[ContactVerificationMethod]] = Field(default=None, description="The allowed verification methods, any method is allowed if absent")
    proofs: Optional[List[ContactVerificationProof]] = Field(default=None, description="The allowed proofs, any proof is allowed if absent")
    max_age: Optional[StrictStr] = Field(default=None, description="The maximum age of the verification, as an ISO-8601 period", validation_alias="maxAge", serialization_alias="maxAge")
    __properties: ClassVar[List[str]] = ["claims", "methods", "proofs", "maxAge"]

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
        """Create an instance of VerificationRequirement from a JSON string"""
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
        """Create an instance of VerificationRequirement from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "claims": obj.get("claims"),
            "methods": obj.get("methods"),
            "proofs": obj.get("proofs"),
            "maxAge": obj.get("maxAge")
        }))
        return _obj


