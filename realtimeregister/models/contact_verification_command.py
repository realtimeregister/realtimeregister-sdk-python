# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from typing import Any, ClassVar, Dict, List
from typing_extensions import Annotated
from realtimeregister.models.contact_verification_claim import ContactVerificationClaim
from realtimeregister.models.contact_verification_method import ContactVerificationMethod
from realtimeregister.models.contact_verification_proof import ContactVerificationProof
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class ContactVerificationCommand(BaseModel):
    """
    A verification performed for the contact
    """ # noqa: E501
    verification_date: datetime = Field(description="The date the contact has been verified", validation_alias="verificationDate", serialization_alias="verificationDate")
    method: ContactVerificationMethod = Field(description="The verification method")
    proof: ContactVerificationProof = Field(description="The verification proof")
    external_id: Annotated[str, Field(min_length=1, strict=True, max_length=255)] = Field(description="The ID of the verification you have on file", validation_alias="externalId", serialization_alias="externalId")
    claims: List[ContactVerificationClaim] = Field(description="Set of claims that are made with this verification")
    __properties: ClassVar[List[str]] = ["verificationDate", "method", "proof", "externalId", "claims"]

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
        """Create an instance of ContactVerificationCommand from a JSON string"""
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
        """Create an instance of ContactVerificationCommand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # sent, and answered as the command of a process. Read as part of an answer, a field it
        # does not have is skipped as in any answer; built by code, it is refused, and a field
        # is named by its wire or its python name, as in the constructor (tolerance.py)
        if not tolerance.answering():
            obj = tolerance.sent_fields(cls, obj)

        _obj = cls.model_validate({
            "verificationDate": obj.get("verificationDate"),
            "method": obj.get("method"),
            "proof": obj.get("proof"),
            "externalId": obj.get("externalId"),
            "claims": obj.get("claims")
        })
        return _obj


