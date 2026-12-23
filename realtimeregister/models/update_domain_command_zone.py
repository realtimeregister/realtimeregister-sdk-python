# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.dns_service import DnsService
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class UpdateDomainCommandZone(BaseModel):
    """
    DNS zone configuration supplied with an update-domain command.
    """ # noqa: E501
    service: Optional[DnsService] = Field(default=None, description="DNS service to provision, defaults to BASIC for new zone, otherwise the service of the existing managed zone")
    template: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The template to use, removes any existing records/master")
    link: Optional[StrictBool] = Field(default=None, description="Unless false, the zone is linked to the template")
    master: Optional[StrictStr] = Field(default=None, description="The IP address of the (hidden) master, removes any existing records/template")
    dnssec: Optional[StrictBool] = Field(default=None, description="DNSSEC signing service for zone")
    managed: Optional[StrictBool] = Field(default=None, description="Used to convert a managed zone to unmanaged by specifying as 'false'")
    __properties: ClassVar[List[str]] = ["service", "template", "link", "master", "dnssec", "managed"]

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
        """Create an instance of UpdateDomainCommandZone from a JSON string"""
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
        """Create an instance of UpdateDomainCommandZone from a dict"""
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
            "service": obj.get("service"),
            "template": obj.get("template"),
            "link": obj.get("link"),
            "master": obj.get("master"),
            "dnssec": obj.get("dnssec"),
            "managed": obj.get("managed")
        })
        return _obj


