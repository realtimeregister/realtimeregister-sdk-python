# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.notification import Notification
from realtimeregister.models.notification_payload import NotificationPayload
from realtimeregister.models.ssl_validation_type import SslValidationType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SslCertificateNotification(Notification):
    """
    A notification about an SSL certificate
    """ # noqa: E501
    provider: Optional[StrictStr] = Field(default=None, description="The provider of the certificate")
    validation_type: SslValidationType = Field(description="The validation type of the certificate", validation_alias="validationType", serialization_alias="validationType")
    product: StrictStr = Field(description="The product of the certificate")
    provider_id: StrictStr = Field(description="The ID of the certificate at the provider", validation_alias="providerId", serialization_alias="providerId")
    expiry_date: Optional[datetime] = Field(default=None, description="The end of the validity period of the certificate", validation_alias="expiryDate", serialization_alias="expiryDate")
    certificate_id: Optional[StrictInt] = Field(default=None, description="The ID of the certificate", validation_alias="certificateId", serialization_alias="certificateId")
    __properties: ClassVar[List[str]] = ["id", "fireDate", "readDate", "acknowledgeDate", "deliveryDate", "message", "reason", "customer", "process", "payload", "eventType", "statusDetail", "notificationType", "isAsync", "processIdentifier", "processType", "provider", "validationType", "product", "providerId", "expiryDate", "certificateId"]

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
        """Create an instance of SslCertificateNotification from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of payload
        if self.payload:
            _dict['payload'] = self.payload.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SslCertificateNotification from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "id": obj.get("id"),
            "fireDate": obj.get("fireDate"),
            "readDate": obj.get("readDate"),
            "acknowledgeDate": obj.get("acknowledgeDate"),
            "deliveryDate": obj.get("deliveryDate"),
            "message": obj.get("message"),
            "reason": obj.get("reason"),
            "customer": obj.get("customer"),
            "process": obj.get("process"),
            "payload": NotificationPayload.from_dict(obj["payload"]) if obj.get("payload") is not None else None,
            "eventType": obj.get("eventType"),
            "statusDetail": obj.get("statusDetail"),
            "notificationType": obj.get("notificationType"),
            "isAsync": obj.get("isAsync"),
            "processIdentifier": obj.get("processIdentifier"),
            "processType": obj.get("processType"),
            "provider": obj.get("provider"),
            "validationType": obj.get("validationType"),
            "product": obj.get("product"),
            "providerId": obj.get("providerId"),
            "expiryDate": obj.get("expiryDate"),
            "certificateId": obj.get("certificateId")
        }))
        return _obj


