# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.approval_type import ApprovalType
from realtimeregister.models.contact_validation_command import ContactValidationCommand
from realtimeregister.models.contact_verification_command import ContactVerificationCommand
from realtimeregister.models.disclosed_field import DisclosedField
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class UpdateContactCommand(BaseModel):
    """
    Command to update a contact.
    """ # noqa: E501
    brand: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The brand to link the contact to")
    city: Optional[StrictStr] = Field(default=None, description="The city")
    country: Optional[StrictStr] = Field(default=None, description="The ISO 3166-1 alpha-2 country code")
    email: Optional[Annotated[str, Field(min_length=6, strict=True, max_length=255)]] = Field(default=None, description="The email address")
    fax: Optional[Annotated[str, Field(strict=True, max_length=17)]] = Field(default=None, description="The fax telephone number, E164a format, eg: +31.384530759")
    name: Optional[StrictStr] = Field(default=None, description="The name of the person")
    organization: Optional[StrictStr] = Field(default=None, description="The name of the organization")
    address_line: Optional[Annotated[List[StrictStr], Field(min_length=1, max_length=3)]] = Field(default=None, description="The address lines", validation_alias="addressLine", serialization_alias="addressLine")
    postal_code: Optional[StrictStr] = Field(default=None, description="Postal code", validation_alias="postalCode", serialization_alias="postalCode")
    state: Optional[StrictStr] = Field(default=None, description="The state")
    voice: Optional[Annotated[str, Field(min_length=4, strict=True, max_length=17)]] = Field(default=None, description="The voice telephone number, E164a format, eg: +31.384530759")
    validations: Optional[List[ContactValidationCommand]] = Field(default=None, description="List of categories that have been validated. Only available on accounts with the applicable agreement, and requires the CONTACT_VALIDATION permission.")
    designated_agent: Optional[ApprovalType] = Field(default=None, description="Indicates for whom you are acting as a designated agent", validation_alias="designatedAgent", serialization_alias="designatedAgent")
    disclosed_fields: Optional[List[DisclosedField]] = Field(default=None, description="List of fields you wish to disclose (in RDAP) where this contact is used. Country and state are always publicly available.", validation_alias="disclosedFields", serialization_alias="disclosedFields")
    verifications: Optional[List[ContactVerificationCommand]] = Field(default=None, description="Verifications performed for this contact. Requires the CONTACT_VERIFICATION permission.")
    __properties: ClassVar[List[str]] = ["brand", "city", "country", "email", "fax", "name", "organization", "addressLine", "postalCode", "state", "voice", "validations", "designatedAgent", "disclosedFields", "verifications"]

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
        """Create an instance of UpdateContactCommand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in validations (list)
        _items = []
        if self.validations:
            for _item_validations in self.validations:
                _items.append(_item_validations.to_dict() if _item_validations is not None else None)
            _dict['validations'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in verifications (list)
        _items = []
        if self.verifications:
            for _item_verifications in self.verifications:
                _items.append(_item_verifications.to_dict() if _item_verifications is not None else None)
            _dict['verifications'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of UpdateContactCommand from a dict"""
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
            "brand": obj.get("brand"),
            "city": obj.get("city"),
            "country": obj.get("country"),
            "email": obj.get("email"),
            "fax": obj.get("fax"),
            "name": obj.get("name"),
            "organization": obj.get("organization"),
            "addressLine": obj.get("addressLine"),
            "postalCode": obj.get("postalCode"),
            "state": obj.get("state"),
            "voice": obj.get("voice"),
            "validations": [ContactValidationCommand.from_dict(_item) for _item in obj["validations"]] if obj.get("validations") is not None else None,
            "designatedAgent": obj.get("designatedAgent"),
            "disclosedFields": obj.get("disclosedFields"),
            "verifications": [ContactVerificationCommand.from_dict(_item) for _item in obj["verifications"]] if obj.get("verifications") is not None else None
        })
        return _obj


