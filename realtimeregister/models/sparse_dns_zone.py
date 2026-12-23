# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.dns_record import DnsRecord
from realtimeregister.models.dns_service import DnsService
from realtimeregister.models.key_data import KeyData
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseDnsZone(BaseModel):
    """
    A DNS zone

    The shape a `fields` selection answers with: DnsZone with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full DnsZone and its guarantees back.
    """ # noqa: E501
    id: Optional[StrictInt] = Field(default=None, description="The DNS zone ID")
    created_date: Optional[datetime] = Field(default=None, description="The date the zone was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the zone was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    deletion_date: Optional[datetime] = Field(default=None, description="The date the (previously managed) zone will be removed", validation_alias="deletionDate", serialization_alias="deletionDate")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer handle")
    name: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=255)]] = Field(default=None, description="Name of the DNS zone")
    service: Optional[DnsService] = Field(default=None, description="The DNS service of the zone")
    template: Optional[StrictStr] = Field(default=None, description="Name of the template the zone is linked to")
    master: Optional[StrictStr] = Field(default=None, description="IP address of the (hidden) master")
    ns: Optional[List[StrictStr]] = Field(default=None, description="List of name servers for the DNS zone")
    key_data: Optional[List[KeyData]] = Field(default=None, description="DNSSEC key data for the zone", validation_alias="keyData", serialization_alias="keyData")
    dnssec: Optional[StrictBool] = Field(default=None, description="Whether or not the zone is signed with DNSSEC")
    managed: Optional[StrictBool] = Field(default=None, description="Whether or not the zone is managed through the domain")
    host_master: Optional[StrictStr] = Field(default=None, description="The email address of the hostmaster, absent on a zone with a master when records have not yet been synced", validation_alias="hostMaster", serialization_alias="hostMaster")
    refresh: Optional[StrictInt] = Field(default=None, description="The time when the slave will try to refresh the zone from the master, in seconds, absent on a zone with a master when records have not yet been synced")
    retry: Optional[StrictInt] = Field(default=None, description="The time between retries if the slave (secondary) fails to contact the master when refresh has expired, in seconds, absent on a zone with a master when records have not yet been synced")
    expire: Optional[StrictInt] = Field(default=None, description="Indicates when the zone data is no longer authoritative, in seconds, absent on a zone with a master when records have not yet been synced")
    ttl: Optional[StrictInt] = Field(default=None, description="The duration that the record may be cached, in seconds, absent on a zone with a master when records have not yet been synced")
    default_records: Optional[List[DnsRecord]] = Field(default=None, description="The default DNS records of the zone, absent on a zone with a master when records have not yet been synced", validation_alias="defaultRecords", serialization_alias="defaultRecords")
    records: Optional[List[DnsRecord]] = Field(default=None, description="The DNS records of the zone")
    __properties: ClassVar[List[str]] = ["id", "createdDate", "updatedDate", "deletionDate", "customer", "name", "service", "template", "master", "ns", "keyData", "dnssec", "managed", "hostMaster", "refresh", "retry", "expire", "ttl", "defaultRecords", "records"]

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
        """Create an instance of SparseDnsZone from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in key_data (list)
        _items = []
        if self.key_data:
            for _item_key_data in self.key_data:
                _items.append(_item_key_data.to_dict() if _item_key_data is not None else None)
            _dict['keyData'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in default_records (list)
        _items = []
        if self.default_records:
            for _item_default_records in self.default_records:
                _items.append(_item_default_records.to_dict() if _item_default_records is not None else None)
            _dict['defaultRecords'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in records (list)
        _items = []
        if self.records:
            for _item_records in self.records:
                _items.append(_item_records.to_dict() if _item_records is not None else None)
            _dict['records'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseDnsZone from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "id": obj.get("id"),
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "deletionDate": obj.get("deletionDate"),
            "customer": obj.get("customer"),
            "name": obj.get("name"),
            "service": obj.get("service"),
            "template": obj.get("template"),
            "master": obj.get("master"),
            "ns": obj.get("ns"),
            "keyData": [KeyData.from_dict(_item) for _item in obj["keyData"]] if obj.get("keyData") is not None else None,
            "dnssec": obj.get("dnssec"),
            "managed": obj.get("managed"),
            "hostMaster": obj.get("hostMaster"),
            "refresh": obj.get("refresh"),
            "retry": obj.get("retry"),
            "expire": obj.get("expire"),
            "ttl": obj.get("ttl"),
            "defaultRecords": [DnsRecord.from_dict(_item) for _item in obj["defaultRecords"]] if obj.get("defaultRecords") is not None else None,
            "records": [DnsRecord.from_dict(_item) for _item in obj["records"]] if obj.get("records") is not None else None
        }))
        return _obj


