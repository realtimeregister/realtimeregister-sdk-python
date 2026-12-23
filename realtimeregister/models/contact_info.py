# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.contact_status import ContactStatus
from realtimeregister.models.postal_info_type import PostalInfoType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class ContactInfo(BaseModel):
    """
    A contact as known at the registry
    """ # noqa: E501
    organization: Optional[StrictStr] = Field(default=None, description="The name of the organization")
    name: Optional[StrictStr] = Field(default=None, description="The name of the person")
    address_line: Optional[List[StrictStr]] = Field(default=None, description="The address lines", validation_alias="addressLine", serialization_alias="addressLine")
    postal_code: Optional[StrictStr] = Field(default=None, description="The postal code", validation_alias="postalCode", serialization_alias="postalCode")
    city: Optional[StrictStr] = Field(default=None, description="The city")
    state: Optional[StrictStr] = Field(default=None, description="The state or province")
    country: Optional[StrictStr] = Field(default=None, description="The ISO 3166-1 alpha-2 country code")
    email: Optional[StrictStr] = Field(default=None, description="The email address")
    voice: Optional[StrictStr] = Field(default=None, description="The telephone number")
    fax: Optional[StrictStr] = Field(default=None, description="The fax number")
    properties: Optional[Dict[str, Dict[str, StrictStr]]] = Field(default=None, description="Registry specific contact properties, keyed by registry name")
    postal_info_type: Optional[PostalInfoType] = Field(default=None, description="The postal info type of this contact", validation_alias="postalInfoType", serialization_alias="postalInfoType")
    internationalized_postal_info: Optional[ContactInfo] = Field(default=None, description="The internationalized postal info, when the contact itself is localized", validation_alias="internationalizedPostalInfo", serialization_alias="internationalizedPostalInfo")
    status: Optional[List[ContactStatus]] = Field(default=None, description="The status of the contact")
    id: StrictStr = Field(description="Registry contact id")
    authcode: Optional[StrictStr] = Field(default=None, description="Registry contact auth code, when the registry has one")
    registrar: Optional[StrictStr] = Field(default=None, description="Registrar of contact")
    __properties: ClassVar[List[str]] = ["organization", "name", "addressLine", "postalCode", "city", "state", "country", "email", "voice", "fax", "properties", "postalInfoType", "internationalizedPostalInfo", "status", "id", "authcode", "registrar"]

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
        """Create an instance of ContactInfo from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of internationalized_postal_info
        if self.internationalized_postal_info:
            _dict['internationalizedPostalInfo'] = self.internationalized_postal_info.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ContactInfo from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "organization": obj.get("organization"),
            "name": obj.get("name"),
            "addressLine": obj.get("addressLine"),
            "postalCode": obj.get("postalCode"),
            "city": obj.get("city"),
            "state": obj.get("state"),
            "country": obj.get("country"),
            "email": obj.get("email"),
            "voice": obj.get("voice"),
            "fax": obj.get("fax"),
            "properties": obj.get("properties"),
            "postalInfoType": obj.get("postalInfoType"),
            "internationalizedPostalInfo": ContactInfo.from_dict(obj["internationalizedPostalInfo"]) if obj.get("internationalizedPostalInfo") is not None else None,
            "status": obj.get("status"),
            "id": obj.get("id"),
            "authcode": obj.get("authcode"),
            "registrar": obj.get("registrar")
        }))
        return _obj

ContactInfo.model_rebuild(raise_errors=False)

