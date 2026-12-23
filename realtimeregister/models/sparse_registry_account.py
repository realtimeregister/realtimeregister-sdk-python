# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.approval_type import ApprovalType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseRegistryAccount(BaseModel):
    """
    A registry account

    The shape a `fields` selection answers with: RegistryAccount with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full RegistryAccount and its guarantees back.
    """ # noqa: E501
    name: Optional[StrictStr] = Field(default=None, description="The company name on the accreditation")
    login_name: Optional[StrictStr] = Field(default=None, description="The login name to the registry", validation_alias="loginName", serialization_alias="loginName")
    send_wdrp_notifications: Optional[StrictBool] = Field(default=None, description="Whether or not WDRP or equivalent notifications are enabled", validation_alias="sendWdrpNotifications", serialization_alias="sendWdrpNotifications")
    send_errp_notifications: Optional[StrictBool] = Field(default=None, description="Whether or not ERRP or equivalent notifications are enabled", validation_alias="sendErrpNotifications", serialization_alias="sendErrpNotifications")
    show_rdap_reseller: Optional[StrictBool] = Field(default=None, description="Whether or not the reseller is shown in RDAP responses", validation_alias="showRdapReseller", serialization_alias="showRdapReseller")
    tlds: Optional[List[StrictStr]] = Field(default=None, description="The TLDs activated on this account")
    iana_id: Optional[StrictInt] = Field(default=None, description="IANA ID of the registrar, only for gTLD registries", validation_alias="ianaId", serialization_alias="ianaId")
    registrar_identifier: Optional[StrictStr] = Field(default=None, description="Identifier of the registrar at the registry, when different from the loginName", validation_alias="registrarIdentifier", serialization_alias="registrarIdentifier")
    registrar_signature: Optional[StrictStr] = Field(default=None, description="Signatory of the registrar on restore reports", validation_alias="registrarSignature", serialization_alias="registrarSignature")
    renamed_host_domain: Optional[StrictStr] = Field(default=None, description="Domain to be used for host renaming during auto delete", validation_alias="renamedHostDomain", serialization_alias="renamedHostDomain")
    validation_category: Optional[StrictStr] = Field(default=None, description="The required validation category", validation_alias="validationCategory", serialization_alias="validationCategory")
    registrant_change_approval_required: Optional[StrictBool] = Field(default=None, description="Whether or not the IRTP-C change of registrant process is active", validation_alias="registrantChangeApprovalRequired", serialization_alias="registrantChangeApprovalRequired")
    registrant_change_transfer_lock: Optional[StrictBool] = Field(default=None, description="Whether or not the IRTP-C 60 day transfer lock after change of registrant is applied", validation_alias="registrantChangeTransferLock", serialization_alias="registrantChangeTransferLock")
    allow_designated_agent: Optional[ApprovalType] = Field(default=None, description="The allowed usage of designated agent", validation_alias="allowDesignatedAgent", serialization_alias="allowDesignatedAgent")
    owner: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer handle")
    registry: Optional[StrictStr] = Field(default=None, description="The registry")
    __properties: ClassVar[List[str]] = ["name", "loginName", "sendWdrpNotifications", "sendErrpNotifications", "showRdapReseller", "tlds", "ianaId", "registrarIdentifier", "registrarSignature", "renamedHostDomain", "validationCategory", "registrantChangeApprovalRequired", "registrantChangeTransferLock", "allowDesignatedAgent", "owner", "registry"]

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
        """Create an instance of SparseRegistryAccount from a JSON string"""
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
        """Create an instance of SparseRegistryAccount from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "name": obj.get("name"),
            "loginName": obj.get("loginName"),
            "sendWdrpNotifications": obj.get("sendWdrpNotifications"),
            "sendErrpNotifications": obj.get("sendErrpNotifications"),
            "showRdapReseller": obj.get("showRdapReseller"),
            "tlds": obj.get("tlds"),
            "ianaId": obj.get("ianaId"),
            "registrarIdentifier": obj.get("registrarIdentifier"),
            "registrarSignature": obj.get("registrarSignature"),
            "renamedHostDomain": obj.get("renamedHostDomain"),
            "validationCategory": obj.get("validationCategory"),
            "registrantChangeApprovalRequired": obj.get("registrantChangeApprovalRequired"),
            "registrantChangeTransferLock": obj.get("registrantChangeTransferLock"),
            "allowDesignatedAgent": obj.get("allowDesignatedAgent"),
            "owner": obj.get("owner"),
            "registry": obj.get("registry")
        }))
        return _obj


