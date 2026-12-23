# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseBrand(BaseModel):
    """
    A brand

    The shape a `fields` selection answers with: Brand with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full Brand and its guarantees back.
    """ # noqa: E501
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer handle")
    handle: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The brand handle")
    organization: Optional[StrictStr] = Field(default=None, description="The name of the organization")
    address_line: Optional[Annotated[List[StrictStr], Field(min_length=1, max_length=3)]] = Field(default=None, description="The address lines", validation_alias="addressLine", serialization_alias="addressLine")
    postal_code: Optional[StrictStr] = Field(default=None, description="The postal code", validation_alias="postalCode", serialization_alias="postalCode")
    city: Optional[StrictStr] = Field(default=None, description="The city")
    state: Optional[StrictStr] = Field(default=None, description="The state or province")
    country: Optional[StrictStr] = Field(default=None, description="The ISO 3166-1 alpha-2 country code")
    email: Optional[Annotated[str, Field(min_length=6, strict=True, max_length=255)]] = Field(default=None, description="The email address of the brand")
    contact_email: Optional[Annotated[str, Field(min_length=6, strict=True, max_length=255)]] = Field(default=None, description="The contact email address shown to end users", validation_alias="contactEmail", serialization_alias="contactEmail")
    reply_to_email: Optional[Annotated[str, Field(min_length=6, strict=True, max_length=255)]] = Field(default=None, description="The reply-to email address used in brand emails", validation_alias="replyToEmail", serialization_alias="replyToEmail")
    contact_url: Optional[StrictStr] = Field(default=None, description="The contact url shown to end users", validation_alias="contactUrl", serialization_alias="contactUrl")
    url: Optional[StrictStr] = Field(default=None, description="The website url of the brand")
    voice: Optional[StrictStr] = Field(default=None, description="The telephone number")
    fax: Optional[StrictStr] = Field(default=None, description="The fax number")
    privacy_contact: Optional[StrictStr] = Field(default=None, description="The handle of the contact used for privacy protection", validation_alias="privacyContact", serialization_alias="privacyContact")
    created_date: Optional[datetime] = Field(default=None, description="The date the brand was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the brand was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    locale: Optional[StrictStr] = Field(default=None, description="The locale used for the brand templates")
    abuse_contact: Optional[StrictStr] = Field(default=None, description="The handle of the contact used for abuse reports", validation_alias="abuseContact", serialization_alias="abuseContact")
    hide_optional_terms: Optional[StrictBool] = Field(default=None, description="Whether or not optional terms are hidden in the brand templates", validation_alias="hideOptionalTerms", serialization_alias="hideOptionalTerms")
    spf_invalid_since: Optional[datetime] = Field(default=None, description="The date the SPF record of the brand email domain became invalid", validation_alias="spfInvalidSince", serialization_alias="spfInvalidSince")
    dkim_invalid_since: Optional[datetime] = Field(default=None, description="The date the DKIM record of the brand email domain became invalid", validation_alias="dkimInvalidSince", serialization_alias="dkimInvalidSince")
    missing_mail_record_since: Optional[datetime] = Field(default=None, description="The date the brand email domain was first seen without an MX, A or AAAA record", validation_alias="missingMailRecordSince", serialization_alias="missingMailRecordSince")
    dkim_selector: Optional[StrictStr] = Field(default=None, description="The DKIM selector of the brand email domain", validation_alias="dkimSelector", serialization_alias="dkimSelector")
    __properties: ClassVar[List[str]] = ["customer", "handle", "organization", "addressLine", "postalCode", "city", "state", "country", "email", "contactEmail", "replyToEmail", "contactUrl", "url", "voice", "fax", "privacyContact", "createdDate", "updatedDate", "locale", "abuseContact", "hideOptionalTerms", "spfInvalidSince", "dkimInvalidSince", "missingMailRecordSince", "dkimSelector"]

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
        """Create an instance of SparseBrand from a JSON string"""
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
        """Create an instance of SparseBrand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "customer": obj.get("customer"),
            "handle": obj.get("handle"),
            "organization": obj.get("organization"),
            "addressLine": obj.get("addressLine"),
            "postalCode": obj.get("postalCode"),
            "city": obj.get("city"),
            "state": obj.get("state"),
            "country": obj.get("country"),
            "email": obj.get("email"),
            "contactEmail": obj.get("contactEmail"),
            "replyToEmail": obj.get("replyToEmail"),
            "contactUrl": obj.get("contactUrl"),
            "url": obj.get("url"),
            "voice": obj.get("voice"),
            "fax": obj.get("fax"),
            "privacyContact": obj.get("privacyContact"),
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "locale": obj.get("locale"),
            "abuseContact": obj.get("abuseContact"),
            "hideOptionalTerms": obj.get("hideOptionalTerms"),
            "spfInvalidSince": obj.get("spfInvalidSince"),
            "dkimInvalidSince": obj.get("dkimInvalidSince"),
            "missingMailRecordSince": obj.get("missingMailRecordSince"),
            "dkimSelector": obj.get("dkimSelector")
        }))
        return _obj


