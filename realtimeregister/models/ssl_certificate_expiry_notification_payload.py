# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import ConfigDict, Field, StrictInt
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.notification_payload import NotificationPayload
from realtimeregister.models.ssl_certificate_payload import SslCertificatePayload
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SslCertificateExpiryNotificationPayload(NotificationPayload):
    """
    The payload of an SslCertificateExpiryReportNotification
    """ # noqa: E501
    expire_certificates: Optional[List[SslCertificatePayload]] = Field(default=None, description="The certificates that will expire", validation_alias="expireCertificates", serialization_alias="expireCertificates")
    remaining_days: Optional[StrictInt] = Field(default=None, description="The maximum validity period of a certificate issued today, in days", validation_alias="remainingDays", serialization_alias="remainingDays")
    __properties: ClassVar[List[str]] = ["data", "expireCertificates", "remainingDays"]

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
        """Create an instance of SslCertificateExpiryNotificationPayload from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in expire_certificates (list)
        _items = []
        if self.expire_certificates:
            for _item_expire_certificates in self.expire_certificates:
                _items.append(_item_expire_certificates.to_dict() if _item_expire_certificates is not None else None)
            _dict['expireCertificates'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SslCertificateExpiryNotificationPayload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "data": obj.get("data"),
            "expireCertificates": [SslCertificatePayload.from_dict(_item) for _item in obj["expireCertificates"]] if obj.get("expireCertificates") is not None else None,
            "remainingDays": obj.get("remainingDays")
        }))
        return _obj


