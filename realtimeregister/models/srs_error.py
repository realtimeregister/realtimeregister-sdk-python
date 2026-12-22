# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from importlib import import_module
from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Union
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from realtimeregister.models.authcode_invalid_details import AuthcodeInvalidDetails
    from realtimeregister.models.billable_acknowledgment_needed_details import BillableAcknowledgmentNeededDetails
    from realtimeregister.models.constraint_violation_details import ConstraintViolationDetails
    from realtimeregister.models.contact_update_validation_details import ContactUpdateValidationDetails
    from realtimeregister.models.deposit_too_small_details import DepositTooSmallDetails
    from realtimeregister.models.dns_configuration_details import DnsConfigurationDetails
    from realtimeregister.models.insufficient_credit_details import InsufficientCreditDetails
    from realtimeregister.models.internal_srs_details import InternalSRSDetails
    from realtimeregister.models.invalid_csr_details import InvalidCSRDetails
    from realtimeregister.models.invalid_message import InvalidMessage
    from realtimeregister.models.no_contract_details import NoContractDetails
    from realtimeregister.models.object_does_not_exist import ObjectDoesNotExist
    from realtimeregister.models.object_exists import ObjectExists
    from realtimeregister.models.object_status_prohibits_operation import ObjectStatusProhibitsOperation
    from realtimeregister.models.process_details import ProcessDetails
    from realtimeregister.models.process_status_prohibits_resume import ProcessStatusProhibitsResume
    from realtimeregister.models.provider_connection_details import ProviderConnectionDetails
    from realtimeregister.models.provider_unavailable import ProviderUnavailable
    from realtimeregister.models.unrecognized_property_details import UnrecognizedPropertyDetails
    from realtimeregister.models.unsupported_tld import UnsupportedTld
    from realtimeregister.models.validation_details import ValidationDetails

class SrsError(BaseModel):
    """
    Base type for all API error responses, discriminated by the 'type' field
    """ # noqa: E501
    type: StrictStr = Field(description="The type of error")
    message: StrictStr = Field(description="The textual error message")
    __properties: ClassVar[List[str]] = ["type", "message"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


    # JSON field name that stores the object type
    __discriminator_property_name: ClassVar[str] = 'type'

    # discriminator mappings
    __discriminator_value_class_map: ClassVar[Dict[str, str]] = {
        'AuthcodeInvalidError': 'AuthcodeInvalidDetails','BillableAcknowledgmentNeededException': 'BillableAcknowledgmentNeededDetails','ConstraintViolationException': 'ConstraintViolationDetails','ContactUpdateValidationError': 'ContactUpdateValidationDetails','DepositTooSmallException': 'DepositTooSmallDetails','DnsConfigurationException': 'DnsConfigurationDetails','InsufficientCreditException': 'InsufficientCreditDetails','InternalSRSError': 'InternalSRSDetails','InvalidCSRException': 'InvalidCSRDetails','InvalidMessage': 'InvalidMessage','NoContractException': 'NoContractDetails','ObjectDoesNotExist': 'ObjectDoesNotExist','ObjectExists': 'ObjectExists','ObjectStatusProhibitsOperation': 'ObjectStatusProhibitsOperation','ProcessError': 'ProcessDetails','ProcessStatusProhibitsResume': 'ProcessStatusProhibitsResume','ProviderConnectionError': 'ProviderConnectionDetails','ProviderUnavailable': 'ProviderUnavailable','UnrecognizedPropertyException': 'UnrecognizedPropertyDetails','UnsupportedTld': 'UnsupportedTld','ValidationError': 'ValidationDetails'
    }

    @classmethod
    def get_discriminator_value(cls, obj: Dict[str, Any]) -> Optional[str]:
        """Returns the discriminator value (object type) of the data"""
        discriminator_value = obj.get(cls.__discriminator_property_name)
        if discriminator_value:
            return cls.__discriminator_value_class_map.get(discriminator_value)
        else:
            return None

    def to_str(self) -> str:
        """Returns the string representation of the model using alias"""
        return pprint.pformat(self.model_dump(by_alias=True))

    def to_json(self) -> str:
        """Returns the JSON representation of the model using alias"""
        return json.dumps(to_jsonable_python(self.to_dict()))

    @classmethod
    def from_json(cls, json_str: str) -> Optional[Union[AuthcodeInvalidDetails, BillableAcknowledgmentNeededDetails, ConstraintViolationDetails, ContactUpdateValidationDetails, DepositTooSmallDetails, DnsConfigurationDetails, InsufficientCreditDetails, InternalSRSDetails, InvalidCSRDetails, InvalidMessage, NoContractDetails, ObjectDoesNotExist, ObjectExists, ObjectStatusProhibitsOperation, ProcessDetails, ProcessStatusProhibitsResume, ProviderConnectionDetails, ProviderUnavailable, UnrecognizedPropertyDetails, UnsupportedTld, ValidationDetails]]:
        """Create an instance of SrsError from a JSON string"""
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
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Union[AuthcodeInvalidDetails, BillableAcknowledgmentNeededDetails, ConstraintViolationDetails, ContactUpdateValidationDetails, DepositTooSmallDetails, DnsConfigurationDetails, InsufficientCreditDetails, InternalSRSDetails, InvalidCSRDetails, InvalidMessage, NoContractDetails, ObjectDoesNotExist, ObjectExists, ObjectStatusProhibitsOperation, ProcessDetails, ProcessStatusProhibitsResume, ProviderConnectionDetails, ProviderUnavailable, UnrecognizedPropertyDetails, UnsupportedTld, ValidationDetails]]:
        """Create an instance of SrsError from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)
        # look up the object type based on discriminator mapping. The value that maps to
        # this type itself (a base that is also sent as is) and a value this client does not
        # know (a type added to the api later) are both read as this type below: dispatching
        # the first one would call this method again forever, and refusing the second one
        # would make a newer api unreadable
        object_type = cls.get_discriminator_value(obj)
        if object_type is not None and object_type != 'SrsError':
            if object_type == 'AuthcodeInvalidDetails':
                return import_module("realtimeregister.models.authcode_invalid_details").AuthcodeInvalidDetails.from_dict(obj)
            if object_type == 'BillableAcknowledgmentNeededDetails':
                return import_module("realtimeregister.models.billable_acknowledgment_needed_details").BillableAcknowledgmentNeededDetails.from_dict(obj)
            if object_type == 'ConstraintViolationDetails':
                return import_module("realtimeregister.models.constraint_violation_details").ConstraintViolationDetails.from_dict(obj)
            if object_type == 'ContactUpdateValidationDetails':
                return import_module("realtimeregister.models.contact_update_validation_details").ContactUpdateValidationDetails.from_dict(obj)
            if object_type == 'DepositTooSmallDetails':
                return import_module("realtimeregister.models.deposit_too_small_details").DepositTooSmallDetails.from_dict(obj)
            if object_type == 'DnsConfigurationDetails':
                return import_module("realtimeregister.models.dns_configuration_details").DnsConfigurationDetails.from_dict(obj)
            if object_type == 'InsufficientCreditDetails':
                return import_module("realtimeregister.models.insufficient_credit_details").InsufficientCreditDetails.from_dict(obj)
            if object_type == 'InternalSRSDetails':
                return import_module("realtimeregister.models.internal_srs_details").InternalSRSDetails.from_dict(obj)
            if object_type == 'InvalidCSRDetails':
                return import_module("realtimeregister.models.invalid_csr_details").InvalidCSRDetails.from_dict(obj)
            if object_type == 'InvalidMessage':
                return import_module("realtimeregister.models.invalid_message").InvalidMessage.from_dict(obj)
            if object_type == 'NoContractDetails':
                return import_module("realtimeregister.models.no_contract_details").NoContractDetails.from_dict(obj)
            if object_type == 'ObjectDoesNotExist':
                return import_module("realtimeregister.models.object_does_not_exist").ObjectDoesNotExist.from_dict(obj)
            if object_type == 'ObjectExists':
                return import_module("realtimeregister.models.object_exists").ObjectExists.from_dict(obj)
            if object_type == 'ObjectStatusProhibitsOperation':
                return import_module("realtimeregister.models.object_status_prohibits_operation").ObjectStatusProhibitsOperation.from_dict(obj)
            if object_type == 'ProcessDetails':
                return import_module("realtimeregister.models.process_details").ProcessDetails.from_dict(obj)
            if object_type == 'ProcessStatusProhibitsResume':
                return import_module("realtimeregister.models.process_status_prohibits_resume").ProcessStatusProhibitsResume.from_dict(obj)
            if object_type == 'ProviderConnectionDetails':
                return import_module("realtimeregister.models.provider_connection_details").ProviderConnectionDetails.from_dict(obj)
            if object_type == 'ProviderUnavailable':
                return import_module("realtimeregister.models.provider_unavailable").ProviderUnavailable.from_dict(obj)
            if object_type == 'UnrecognizedPropertyDetails':
                return import_module("realtimeregister.models.unrecognized_property_details").UnrecognizedPropertyDetails.from_dict(obj)
            if object_type == 'UnsupportedTld':
                return import_module("realtimeregister.models.unsupported_tld").UnsupportedTld.from_dict(obj)
            if object_type == 'ValidationDetails':
                return import_module("realtimeregister.models.validation_details").ValidationDetails.from_dict(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "type": obj.get("type"),
            "message": obj.get("message")
        }))
        return _obj


