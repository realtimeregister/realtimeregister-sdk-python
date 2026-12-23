# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.contact_registry_account import ContactRegistryAccount
from realtimeregister.models.contact_validation import ContactValidation
from realtimeregister.models.contact_verification import ContactVerification
from realtimeregister.models.disclosed_field import DisclosedField
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseContact(BaseModel):
    """
    A contact

    The shape a `fields` selection answers with: Contact with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full Contact and its guarantees back.
    """ # noqa: E501
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer handle")
    brand: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The brand the contact belongs to")
    handle: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The contact handle")
    organization: Optional[StrictStr] = Field(default=None, description="The name of the organization")
    name: Optional[StrictStr] = Field(default=None, description="The name of the person")
    address_line: Optional[Annotated[List[StrictStr], Field(min_length=1, max_length=3)]] = Field(default=None, description="The address lines", validation_alias="addressLine", serialization_alias="addressLine")
    postal_code: Optional[StrictStr] = Field(default=None, description="The postal code", validation_alias="postalCode", serialization_alias="postalCode")
    city: Optional[StrictStr] = Field(default=None, description="The city")
    state: Optional[StrictStr] = Field(default=None, description="The state or province")
    country: Optional[StrictStr] = Field(default=None, description="The ISO 3166-1 alpha-2 country code")
    email: Optional[Annotated[str, Field(min_length=6, strict=True, max_length=255)]] = Field(default=None, description="The email address")
    voice: Optional[Annotated[str, Field(min_length=4, strict=True, max_length=17)]] = Field(default=None, description="The telephone number")
    fax: Optional[Annotated[str, Field(min_length=4, strict=True, max_length=17)]] = Field(default=None, description="The fax number")
    created_date: Optional[datetime] = Field(default=None, description="The date the contact was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the contact was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    validations: Optional[List[ContactValidation]] = Field(default=None, description="Categories the contact has validated")
    verifications: Optional[List[ContactVerification]] = Field(default=None, description="Verifications performed for this contact")
    disclosed_fields: Optional[List[DisclosedField]] = Field(default=None, description="The fields disclosed in public registry directories, left out when none are", validation_alias="disclosedFields", serialization_alias="disclosedFields")
    registries: Optional[List[StrictStr]] = Field(default=None, description="The names of the registries this contact is linked to")
    registry_accounts: Optional[List[ContactRegistryAccount]] = Field(default=None, description="_Gateway_: The associated contact objects at registries", validation_alias="registryAccounts", serialization_alias="registryAccounts")
    properties: Optional[Dict[str, Dict[str, StrictStr]]] = Field(default=None, description="Contact registry properties, nested map of registry and the contact properties for that registry, left out when there are none")
    __properties: ClassVar[List[str]] = ["customer", "brand", "handle", "organization", "name", "addressLine", "postalCode", "city", "state", "country", "email", "voice", "fax", "createdDate", "updatedDate", "validations", "verifications", "disclosedFields", "registries", "registryAccounts", "properties"]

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
        """Create an instance of SparseContact from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in registry_accounts (list)
        _items = []
        if self.registry_accounts:
            for _item_registry_accounts in self.registry_accounts:
                _items.append(_item_registry_accounts.to_dict() if _item_registry_accounts is not None else None)
            _dict['registryAccounts'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseContact from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "customer": obj.get("customer"),
            "brand": obj.get("brand"),
            "handle": obj.get("handle"),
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
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "validations": [ContactValidation.from_dict(_item) for _item in obj["validations"]] if obj.get("validations") is not None else None,
            "verifications": [ContactVerification.from_dict(_item) for _item in obj["verifications"]] if obj.get("verifications") is not None else None,
            "disclosedFields": obj.get("disclosedFields"),
            "registries": obj.get("registries"),
            "registryAccounts": [ContactRegistryAccount.from_dict(_item) for _item in obj["registryAccounts"]] if obj.get("registryAccounts") is not None else None,
            "properties": obj.get("properties")
        }))
        return _obj


