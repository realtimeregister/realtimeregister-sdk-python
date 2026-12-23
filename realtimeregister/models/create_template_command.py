# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.dns_record_command import DnsRecordCommand
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class CreateTemplateCommand(BaseModel):
    """
    Command to create a DNS template.
    """ # noqa: E501
    host_master: Optional[StrictStr] = Field(default='hostmaster@##DOMAIN##', description="The email address of the hostmaster", validation_alias="hostMaster", serialization_alias="hostMaster")
    refresh: Optional[StrictInt] = Field(default=3600, description="The time when the slave will try to refresh the zone from the master, in seconds")
    retry: Optional[Annotated[int, Field(strict=True, ge=1)]] = Field(default=3600, description="The time between retries if the slave (secondary) fails to contact the master when refresh has expired, in seconds")
    expire: Optional[Annotated[int, Field(le=4838400, strict=True, ge=86400)]] = Field(default=1209600, description="Indicates when the zone data is no longer authoritative, in seconds")
    ttl: Optional[Annotated[int, Field(le=2419200, strict=True, ge=60)]] = Field(default=3600, description="The duration that the record may be cached, in seconds")
    records: Optional[List[DnsRecordCommand]] = Field(default=None, description="DNS records")
    __properties: ClassVar[List[str]] = ["hostMaster", "refresh", "retry", "expire", "ttl", "records"]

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
        """Create an instance of CreateTemplateCommand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in records (list)
        _items = []
        if self.records:
            for _item_records in self.records:
                _items.append(_item_records.to_dict() if _item_records is not None else None)
            _dict['records'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of CreateTemplateCommand from a dict"""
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
            "hostMaster": obj.get("hostMaster") if obj.get("hostMaster") is not None else 'hostmaster@##DOMAIN##',
            "refresh": obj.get("refresh") if obj.get("refresh") is not None else 3600,
            "retry": obj.get("retry") if obj.get("retry") is not None else 3600,
            "expire": obj.get("expire") if obj.get("expire") is not None else 1209600,
            "ttl": obj.get("ttl") if obj.get("ttl") is not None else 3600,
            "records": [DnsRecordCommand.from_dict(_item) for _item in obj["records"]] if obj.get("records") is not None else None
        })
        return _obj


