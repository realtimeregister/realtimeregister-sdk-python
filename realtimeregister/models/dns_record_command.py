# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.dns_record_type import DnsRecordType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class DnsRecordCommand(BaseModel):
    """
    A DNS record
    """ # noqa: E501
    type: DnsRecordType = Field(description="The record type")
    content: StrictStr = Field(description="Type specific content of the record")
    name: StrictStr = Field(description="The record name. ##DOMAIN## will be replaced by the domain name to which this template will be applied")
    ttl: Optional[Annotated[int, Field(le=2419200, strict=True, ge=60)]] = Field(default=None, description="The duration that the record may be cached, in seconds (if not set, the default ttl of the template is used)")
    prio: Optional[Annotated[int, Field(le=65535, strict=True, ge=0)]] = Field(default=None, description="The priority, mandatory if \"type\" is MX or SRV")
    __properties: ClassVar[List[str]] = ["type", "content", "name", "ttl", "prio"]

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
        """Create an instance of DnsRecordCommand from a JSON string"""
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
        """Create an instance of DnsRecordCommand from a dict"""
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
            "type": obj.get("type"),
            "content": obj.get("content"),
            "name": obj.get("name"),
            "ttl": obj.get("ttl"),
            "prio": obj.get("prio")
        })
        return _obj


