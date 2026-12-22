# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from importlib import import_module
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing_extensions import Annotated
from realtimeregister.models.process_billable import ProcessBillable
from realtimeregister.models.process_status import ProcessStatus
from realtimeregister.models.resume_type import ResumeType
from realtimeregister.models.srs_error import SrsError
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from realtimeregister.models.activate_customer_process import ActivateCustomerProcess
    from realtimeregister.models.activate_user_process import ActivateUserProcess
    from realtimeregister.models.add_contact_registry_properties_process import AddContactRegistryPropertiesProcess
    from realtimeregister.models.add_web_authn_process import AddWebAuthnProcess
    from realtimeregister.models.allot_marketing_credit_process import AllotMarketingCreditProcess
    from realtimeregister.models.auto_delete_domain_process import AutoDeleteDomainProcess
    from realtimeregister.models.auto_renew_domain_process import AutoRenewDomainProcess
    from realtimeregister.models.auto_update_domain_process import AutoUpdateDomainProcess
    from realtimeregister.models.bulk_push_transfer_process import BulkPushTransferProcess
    from realtimeregister.models.charge_customer_process import ChargeCustomerProcess
    from realtimeregister.models.create_acme_subscription_process import CreateACMESubscriptionProcess
    from realtimeregister.models.create_api_key_process import CreateApiKeyProcess
    from realtimeregister.models.create_brand_process import CreateBrandProcess
    from realtimeregister.models.create_contact_process import CreateContactProcess
    from realtimeregister.models.create_customer_process import CreateCustomerProcess
    from realtimeregister.models.create_deposit_process import CreateDepositProcess
    from realtimeregister.models.create_domain_process import CreateDomainProcess
    from realtimeregister.models.create_hmac_key_process import CreateHmacKeyProcess
    from realtimeregister.models.create_host_process import CreateHostProcess
    from realtimeregister.models.create_notification_rule_process import CreateNotificationRuleProcess
    from realtimeregister.models.create_notification_schedule_process import CreateNotificationScheduleProcess
    from realtimeregister.models.create_recovery_keys_process import CreateRecoveryKeysProcess
    from realtimeregister.models.create_site_lock_account_process import CreateSiteLockAccountProcess
    from realtimeregister.models.create_site_lock_site_process import CreateSiteLockSiteProcess
    from realtimeregister.models.create_template_process import CreateTemplateProcess
    from realtimeregister.models.create_user_process import CreateUserProcess
    from realtimeregister.models.create_user_role_process import CreateUserRoleProcess
    from realtimeregister.models.create_zone_process import CreateZoneProcess
    from realtimeregister.models.credit_payment_process import CreditPaymentProcess
    from realtimeregister.models.deactivate_customer_process import DeactivateCustomerProcess
    from realtimeregister.models.deactivate_mfa_process import DeactivateMFAProcess
    from realtimeregister.models.deactivate_totp_process import DeactivateTOTPProcess
    from realtimeregister.models.deactivate_user_process import DeactivateUserProcess
    from realtimeregister.models.delete_acme_subscription_process import DeleteACMESubscriptionProcess
    from realtimeregister.models.delete_api_key_process import DeleteApiKeyProcess
    from realtimeregister.models.delete_brand_process import DeleteBrandProcess
    from realtimeregister.models.delete_contact_process import DeleteContactProcess
    from realtimeregister.models.delete_contact_registry_account_process import DeleteContactRegistryAccountProcess
    from realtimeregister.models.delete_domain_process import DeleteDomainProcess
    from realtimeregister.models.delete_host_process import DeleteHostProcess
    from realtimeregister.models.delete_notification_rule_process import DeleteNotificationRuleProcess
    from realtimeregister.models.delete_notification_schedule_process import DeleteNotificationScheduleProcess
    from realtimeregister.models.delete_site_lock_account_process import DeleteSiteLockAccountProcess
    from realtimeregister.models.delete_site_lock_site_process import DeleteSiteLockSiteProcess
    from realtimeregister.models.delete_template_process import DeleteTemplateProcess
    from realtimeregister.models.delete_user_role_process import DeleteUserRoleProcess
    from realtimeregister.models.delete_web_authn_process import DeleteWebAuthnProcess
    from realtimeregister.models.delete_zone_process import DeleteZoneProcess
    from realtimeregister.models.import_certificate_process import ImportCertificateProcess
    from realtimeregister.models.incoming_transfer_domain_process import IncomingTransferDomainProcess
    from realtimeregister.models.internal_outgoing_transfer_domain_process import InternalOutgoingTransferDomainProcess
    from realtimeregister.models.internal_transfer_domain_process import InternalTransferDomainProcess
    from realtimeregister.models.key_rollover_zone_process import KeyRolloverZoneProcess
    from realtimeregister.models.negative_balance_reached_process import NegativeBalanceReachedProcess
    from realtimeregister.models.outgoing_transfer_domain_process import OutgoingTransferDomainProcess
    from realtimeregister.models.push_transfer_domain_process import PushTransferDomainProcess
    from realtimeregister.models.reissue_certificate_process import ReissueCertificateProcess
    from realtimeregister.models.renew_acme_subscription_process import RenewACMESubscriptionProcess
    from realtimeregister.models.renew_certificate_process import RenewCertificateProcess
    from realtimeregister.models.renew_domain_process import RenewDomainProcess
    from realtimeregister.models.renew_site_lock_site_process import RenewSiteLockSiteProcess
    from realtimeregister.models.request_certificate_process import RequestCertificateProcess
    from realtimeregister.models.reset_site_lock_account_password_process import ResetSiteLockAccountPasswordProcess
    from realtimeregister.models.reset_user_password_process import ResetUserPasswordProcess
    from realtimeregister.models.restore_domain_process import RestoreDomainProcess
    from realtimeregister.models.revoke_certificate_process import RevokeCertificateProcess
    from realtimeregister.models.revoke_customer_process import RevokeCustomerProcess
    from realtimeregister.models.set_customer_minimum_deposit_amount_process import SetCustomerMinimumDepositAmountProcess
    from realtimeregister.models.set_customer_watermarks_process import SetCustomerWatermarksProcess
    from realtimeregister.models.set_negative_balance_process import SetNegativeBalanceProcess
    from realtimeregister.models.setup_totp_process import SetupTOTPProcess
    from realtimeregister.models.sign_customer_contract_process import SignCustomerContractProcess
    from realtimeregister.models.split_contact_process import SplitContactProcess
    from realtimeregister.models.sync_contact_process import SyncContactProcess
    from realtimeregister.models.sync_domain_process import SyncDomainProcess
    from realtimeregister.models.sync_host_process import SyncHostProcess
    from realtimeregister.models.update_acme_subscription_process import UpdateACMESubscriptionProcess
    from realtimeregister.models.update_brand_process import UpdateBrandProcess
    from realtimeregister.models.update_brand_template_process import UpdateBrandTemplateProcess
    from realtimeregister.models.update_contact_process import UpdateContactProcess
    from realtimeregister.models.update_contact_registry_properties_process import UpdateContactRegistryPropertiesProcess
    from realtimeregister.models.update_customer_process import UpdateCustomerProcess
    from realtimeregister.models.update_domain_process import UpdateDomainProcess
    from realtimeregister.models.update_host_process import UpdateHostProcess
    from realtimeregister.models.update_notification_rule_process import UpdateNotificationRuleProcess
    from realtimeregister.models.update_notification_schedule_process import UpdateNotificationScheduleProcess
    from realtimeregister.models.update_privacy_contact_process import UpdatePrivacyContactProcess
    from realtimeregister.models.update_site_lock_site_process import UpdateSiteLockSiteProcess
    from realtimeregister.models.update_template_process import UpdateTemplateProcess
    from realtimeregister.models.update_user_process import UpdateUserProcess
    from realtimeregister.models.update_user_role_process import UpdateUserRoleProcess
    from realtimeregister.models.update_zone_process import UpdateZoneProcess
    from realtimeregister.models.validate_acme_subscription_process import ValidateACMESubscriptionProcess
    from realtimeregister.models.validate_contact_process import ValidateContactProcess

class Process(BaseModel):
    """
    A process
    """ # noqa: E501
    reservation: Optional[Dict[str, StrictInt]] = Field(default=None, description="Account reservation made for this process, map of currency and amount in cents")
    transaction: Optional[Dict[str, StrictInt]] = Field(default=None, description="Account transaction made for this process, map of currency and amount in cents")
    refund: Optional[Dict[str, StrictInt]] = Field(default=None, description="Account refund made for this process, map of currency and amount in cents")
    command: Any = Field(description="The content of the command used to start the process, its shape depends on the commandType")
    id: StrictInt = Field(description="The process ID")
    user: StrictStr = Field(description="The user that initiated the process, formatted as `{customerHandle}/{loginName}`")
    customer: Annotated[str, Field(min_length=3, strict=True, max_length=40)] = Field(description="The customer the process belongs to")
    status: ProcessStatus = Field(description="Status of the process")
    created_date: datetime = Field(description="The date the process was created", validation_alias="createdDate", serialization_alias="createdDate")
    updated_date: Optional[datetime] = Field(default=None, description="The date the process was last updated", validation_alias="updatedDate", serialization_alias="updatedDate")
    started_date: Optional[datetime] = Field(default=None, description="The date the process was started", validation_alias="startedDate", serialization_alias="startedDate")
    type: StrictStr = Field(description="The type of entity this process relates to, one of: `acme`, `billing`, `brand`, `brandTemplate`, `certificate`, `contact`, `contract`, `customer`, `dnstemplate`, `domain`, `host`, `notificationRule`, `notificationSchedule`, `process`, `registry-contact`, `role`, `sitelockAccount`, `sitelockSite`, `user`, `userrole`, `zone`")
    identifier: Optional[StrictStr] = Field(default=None, description="The identifier of entity this process relates to (e.g. the domain name or contact handle)")
    action: StrictStr = Field(description="The action performed on the entity this process relates to, one of: `activate`, `addwebauthn`, `autoDelete`, `autoRenew`, `autoUpdate`, `bulkPushTransfer`, `charge`, `create`, `createapikey`, `createhmackey`, `createrecoverykeys`, `credit`, `deactivate`, `deactivatemfa`, `deactivatetotp`, `delete`, `deleteapikey`, `deletewebauthn`, `deposit`, `import`, `incomingInternalTransfer`, `incomingTransfer`, `keyRollover`, `minimumDepositAmount`, `negativeBalance`, `negativeBalanceReached`, `outgoingInternalTransfer`, `outgoingTransfer`, `pushTransfer`, `refund`, `reissue`, `renew`, `request`, `resetPassword`, `restore`, `revoke`, `setuptotp`, `sign`, `split`, `sync`, `update`, `validate`, `watermarks`")
    resume_types: Optional[List[ResumeType]] = Field(default=None, description="The possible resume types for the process", validation_alias="resumeTypes", serialization_alias="resumeTypes")
    billables: Optional[List[ProcessBillable]] = Field(default=None, description="The products billed in this process")
    error: Optional[SrsError] = Field(default=None, description="The content of the error returned by the process")
    status_detail: Optional[StrictStr] = Field(default=None, description="Status detail of the process, a more detailed explanation why a process is in current status", validation_alias="statusDetail", serialization_alias="statusDetail")
    command_type: StrictStr = Field(description="The type of the command used to start the process, which determines the shape of the command", validation_alias="commandType", serialization_alias="commandType")
    __properties: ClassVar[List[str]] = ["reservation", "transaction", "refund", "command", "id", "user", "customer", "status", "createdDate", "updatedDate", "startedDate", "type", "identifier", "action", "resumeTypes", "billables", "error", "statusDetail", "commandType"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


    # JSON field name that stores the object type
    __discriminator_property_name: ClassVar[str] = 'commandType'

    # discriminator mappings
    __discriminator_value_class_map: ClassVar[Dict[str, str]] = {
        'ActivateCustomerCommand': 'ActivateCustomerProcess','ActivateUserCommand': 'ActivateUserProcess','AddContactRegistryPropertiesCommand': 'AddContactRegistryPropertiesProcess','AddWebAuthnCommand': 'AddWebAuthnProcess','AllotMarketingCreditCommand': 'AllotMarketingCreditProcess','AutoDeleteDomainCommand': 'AutoDeleteDomainProcess','AutoRenewDomainCommand': 'AutoRenewDomainProcess','AutoUpdateDomainCommand': 'AutoUpdateDomainProcess','BulkPushTransferCommand': 'BulkPushTransferProcess','ChargeCustomerCommand': 'ChargeCustomerProcess','CreateACMESubscriptionCommand': 'CreateACMESubscriptionProcess','CreateApiKeyCommand': 'CreateApiKeyProcess','CreateBrandCommand': 'CreateBrandProcess','CreateContactCommand': 'CreateContactProcess','CreateCustomerCommand': 'CreateCustomerProcess','CreateDepositCommand': 'CreateDepositProcess','CreateDomainCommand': 'CreateDomainProcess','CreateHmacKeyCommand': 'CreateHmacKeyProcess','CreateHostCommand': 'CreateHostProcess','CreateNotificationRuleCommand': 'CreateNotificationRuleProcess','CreateNotificationScheduleCommand': 'CreateNotificationScheduleProcess','CreateRecoveryKeysCommand': 'CreateRecoveryKeysProcess','CreateSiteLockAccountCommand': 'CreateSiteLockAccountProcess','CreateSiteLockSiteCommand': 'CreateSiteLockSiteProcess','CreateTemplateCommand': 'CreateTemplateProcess','CreateUserCommand': 'CreateUserProcess','CreateUserRoleCommand': 'CreateUserRoleProcess','CreateZoneCommand': 'CreateZoneProcess','CreditPaymentCommand': 'CreditPaymentProcess','DeactivateCustomerCommand': 'DeactivateCustomerProcess','DeactivateMFACommand': 'DeactivateMFAProcess','DeactivateTOTPCommand': 'DeactivateTOTPProcess','DeactivateUserCommand': 'DeactivateUserProcess','DeleteACMESubscriptionCommand': 'DeleteACMESubscriptionProcess','DeleteApiKeyCommand': 'DeleteApiKeyProcess','DeleteBrandCommand': 'DeleteBrandProcess','DeleteContactCommand': 'DeleteContactProcess','DeleteContactRegistryAccountCommand': 'DeleteContactRegistryAccountProcess','DeleteDomainCommand': 'DeleteDomainProcess','DeleteHostCommand': 'DeleteHostProcess','DeleteNotificationRuleCommand': 'DeleteNotificationRuleProcess','DeleteNotificationScheduleCommand': 'DeleteNotificationScheduleProcess','DeleteSiteLockAccountCommand': 'DeleteSiteLockAccountProcess','DeleteSiteLockSiteCommand': 'DeleteSiteLockSiteProcess','DeleteTemplateCommand': 'DeleteTemplateProcess','DeleteUserRoleCommand': 'DeleteUserRoleProcess','DeleteWebAuthnCommand': 'DeleteWebAuthnProcess','DeleteZoneCommand': 'DeleteZoneProcess','ImportCertificateCommand': 'ImportCertificateProcess','IncomingTransferDomainCommand': 'IncomingTransferDomainProcess','InternalOutgoingTransferDomainCommand': 'InternalOutgoingTransferDomainProcess','InternalTransferDomainCommand': 'InternalTransferDomainProcess','KeyRolloverZoneCommand': 'KeyRolloverZoneProcess','NegativeBalanceReachedCommand': 'NegativeBalanceReachedProcess','OutgoingTransferDomainCommand': 'OutgoingTransferDomainProcess','PushTransferDomainCommand': 'PushTransferDomainProcess','ReissueCertificateCommand': 'ReissueCertificateProcess','RenewACMESubscriptionCommand': 'RenewACMESubscriptionProcess','RenewCertificateCommand': 'RenewCertificateProcess','RenewDomainCommand': 'RenewDomainProcess','RenewSiteLockSiteCommand': 'RenewSiteLockSiteProcess','RequestCertificateCommand': 'RequestCertificateProcess','ResetSiteLockAccountPasswordCommand': 'ResetSiteLockAccountPasswordProcess','ResetUserPasswordCommand': 'ResetUserPasswordProcess','RestoreDomainCommand': 'RestoreDomainProcess','RevokeCertificateCommand': 'RevokeCertificateProcess','RevokeCustomerCommand': 'RevokeCustomerProcess','SetCustomerMinimumDepositAmountCommand': 'SetCustomerMinimumDepositAmountProcess','SetCustomerWatermarksCommand': 'SetCustomerWatermarksProcess','SetNegativeBalanceCommand': 'SetNegativeBalanceProcess','SetupTOTPCommand': 'SetupTOTPProcess','SignCustomerContractCommand': 'SignCustomerContractProcess','SplitContactCommand': 'SplitContactProcess','SyncContactCommand': 'SyncContactProcess','SyncDomainCommand': 'SyncDomainProcess','SyncHostCommand': 'SyncHostProcess','UpdateACMESubscriptionCommand': 'UpdateACMESubscriptionProcess','UpdateBrandCommand': 'UpdateBrandProcess','UpdateBrandTemplateCommand': 'UpdateBrandTemplateProcess','UpdateContactCommand': 'UpdateContactProcess','UpdateContactRegistryPropertiesCommand': 'UpdateContactRegistryPropertiesProcess','UpdateCustomerCommand': 'UpdateCustomerProcess','UpdateDomainCommand': 'UpdateDomainProcess','UpdateHostCommand': 'UpdateHostProcess','UpdateNotificationRuleCommand': 'UpdateNotificationRuleProcess','UpdateNotificationScheduleCommand': 'UpdateNotificationScheduleProcess','UpdatePrivacyContactCommand': 'UpdatePrivacyContactProcess','UpdateSiteLockSiteCommand': 'UpdateSiteLockSiteProcess','UpdateTemplateCommand': 'UpdateTemplateProcess','UpdateUserCommand': 'UpdateUserProcess','UpdateUserRoleCommand': 'UpdateUserRoleProcess','UpdateZoneCommand': 'UpdateZoneProcess','ValidateACMESubscriptionCommand': 'ValidateACMESubscriptionProcess','ValidateContactCommand': 'ValidateContactProcess'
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
    def from_json(cls, json_str: str) -> Optional[Union[ActivateCustomerProcess, ActivateUserProcess, AddContactRegistryPropertiesProcess, AddWebAuthnProcess, AllotMarketingCreditProcess, AutoDeleteDomainProcess, AutoRenewDomainProcess, AutoUpdateDomainProcess, BulkPushTransferProcess, ChargeCustomerProcess, CreateACMESubscriptionProcess, CreateApiKeyProcess, CreateBrandProcess, CreateContactProcess, CreateCustomerProcess, CreateDepositProcess, CreateDomainProcess, CreateHmacKeyProcess, CreateHostProcess, CreateNotificationRuleProcess, CreateNotificationScheduleProcess, CreateRecoveryKeysProcess, CreateSiteLockAccountProcess, CreateSiteLockSiteProcess, CreateTemplateProcess, CreateUserProcess, CreateUserRoleProcess, CreateZoneProcess, CreditPaymentProcess, DeactivateCustomerProcess, DeactivateMFAProcess, DeactivateTOTPProcess, DeactivateUserProcess, DeleteACMESubscriptionProcess, DeleteApiKeyProcess, DeleteBrandProcess, DeleteContactProcess, DeleteContactRegistryAccountProcess, DeleteDomainProcess, DeleteHostProcess, DeleteNotificationRuleProcess, DeleteNotificationScheduleProcess, DeleteSiteLockAccountProcess, DeleteSiteLockSiteProcess, DeleteTemplateProcess, DeleteUserRoleProcess, DeleteWebAuthnProcess, DeleteZoneProcess, ImportCertificateProcess, IncomingTransferDomainProcess, InternalOutgoingTransferDomainProcess, InternalTransferDomainProcess, KeyRolloverZoneProcess, NegativeBalanceReachedProcess, OutgoingTransferDomainProcess, PushTransferDomainProcess, ReissueCertificateProcess, RenewACMESubscriptionProcess, RenewCertificateProcess, RenewDomainProcess, RenewSiteLockSiteProcess, RequestCertificateProcess, ResetSiteLockAccountPasswordProcess, ResetUserPasswordProcess, RestoreDomainProcess, RevokeCertificateProcess, RevokeCustomerProcess, SetCustomerMinimumDepositAmountProcess, SetCustomerWatermarksProcess, SetNegativeBalanceProcess, SetupTOTPProcess, SignCustomerContractProcess, SplitContactProcess, SyncContactProcess, SyncDomainProcess, SyncHostProcess, UpdateACMESubscriptionProcess, UpdateBrandProcess, UpdateBrandTemplateProcess, UpdateContactProcess, UpdateContactRegistryPropertiesProcess, UpdateCustomerProcess, UpdateDomainProcess, UpdateHostProcess, UpdateNotificationRuleProcess, UpdateNotificationScheduleProcess, UpdatePrivacyContactProcess, UpdateSiteLockSiteProcess, UpdateTemplateProcess, UpdateUserProcess, UpdateUserRoleProcess, UpdateZoneProcess, ValidateACMESubscriptionProcess, ValidateContactProcess]]:
        """Create an instance of Process from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in billables (list)
        _items = []
        if self.billables:
            for _item_billables in self.billables:
                _items.append(_item_billables.to_dict() if _item_billables is not None else None)
            _dict['billables'] = _items
        # override the default output from pydantic by calling `to_dict()` of error
        if self.error:
            _dict['error'] = self.error.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Union[ActivateCustomerProcess, ActivateUserProcess, AddContactRegistryPropertiesProcess, AddWebAuthnProcess, AllotMarketingCreditProcess, AutoDeleteDomainProcess, AutoRenewDomainProcess, AutoUpdateDomainProcess, BulkPushTransferProcess, ChargeCustomerProcess, CreateACMESubscriptionProcess, CreateApiKeyProcess, CreateBrandProcess, CreateContactProcess, CreateCustomerProcess, CreateDepositProcess, CreateDomainProcess, CreateHmacKeyProcess, CreateHostProcess, CreateNotificationRuleProcess, CreateNotificationScheduleProcess, CreateRecoveryKeysProcess, CreateSiteLockAccountProcess, CreateSiteLockSiteProcess, CreateTemplateProcess, CreateUserProcess, CreateUserRoleProcess, CreateZoneProcess, CreditPaymentProcess, DeactivateCustomerProcess, DeactivateMFAProcess, DeactivateTOTPProcess, DeactivateUserProcess, DeleteACMESubscriptionProcess, DeleteApiKeyProcess, DeleteBrandProcess, DeleteContactProcess, DeleteContactRegistryAccountProcess, DeleteDomainProcess, DeleteHostProcess, DeleteNotificationRuleProcess, DeleteNotificationScheduleProcess, DeleteSiteLockAccountProcess, DeleteSiteLockSiteProcess, DeleteTemplateProcess, DeleteUserRoleProcess, DeleteWebAuthnProcess, DeleteZoneProcess, ImportCertificateProcess, IncomingTransferDomainProcess, InternalOutgoingTransferDomainProcess, InternalTransferDomainProcess, KeyRolloverZoneProcess, NegativeBalanceReachedProcess, OutgoingTransferDomainProcess, PushTransferDomainProcess, ReissueCertificateProcess, RenewACMESubscriptionProcess, RenewCertificateProcess, RenewDomainProcess, RenewSiteLockSiteProcess, RequestCertificateProcess, ResetSiteLockAccountPasswordProcess, ResetUserPasswordProcess, RestoreDomainProcess, RevokeCertificateProcess, RevokeCustomerProcess, SetCustomerMinimumDepositAmountProcess, SetCustomerWatermarksProcess, SetNegativeBalanceProcess, SetupTOTPProcess, SignCustomerContractProcess, SplitContactProcess, SyncContactProcess, SyncDomainProcess, SyncHostProcess, UpdateACMESubscriptionProcess, UpdateBrandProcess, UpdateBrandTemplateProcess, UpdateContactProcess, UpdateContactRegistryPropertiesProcess, UpdateCustomerProcess, UpdateDomainProcess, UpdateHostProcess, UpdateNotificationRuleProcess, UpdateNotificationScheduleProcess, UpdatePrivacyContactProcess, UpdateSiteLockSiteProcess, UpdateTemplateProcess, UpdateUserProcess, UpdateUserRoleProcess, UpdateZoneProcess, ValidateACMESubscriptionProcess, ValidateContactProcess]]:
        """Create an instance of Process from a dict"""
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
        if object_type is not None and object_type != 'Process':
            if object_type == 'ActivateCustomerProcess':
                return import_module("realtimeregister.models.activate_customer_process").ActivateCustomerProcess.from_dict(obj)
            if object_type == 'ActivateUserProcess':
                return import_module("realtimeregister.models.activate_user_process").ActivateUserProcess.from_dict(obj)
            if object_type == 'AddContactRegistryPropertiesProcess':
                return import_module("realtimeregister.models.add_contact_registry_properties_process").AddContactRegistryPropertiesProcess.from_dict(obj)
            if object_type == 'AddWebAuthnProcess':
                return import_module("realtimeregister.models.add_web_authn_process").AddWebAuthnProcess.from_dict(obj)
            if object_type == 'AllotMarketingCreditProcess':
                return import_module("realtimeregister.models.allot_marketing_credit_process").AllotMarketingCreditProcess.from_dict(obj)
            if object_type == 'AutoDeleteDomainProcess':
                return import_module("realtimeregister.models.auto_delete_domain_process").AutoDeleteDomainProcess.from_dict(obj)
            if object_type == 'AutoRenewDomainProcess':
                return import_module("realtimeregister.models.auto_renew_domain_process").AutoRenewDomainProcess.from_dict(obj)
            if object_type == 'AutoUpdateDomainProcess':
                return import_module("realtimeregister.models.auto_update_domain_process").AutoUpdateDomainProcess.from_dict(obj)
            if object_type == 'BulkPushTransferProcess':
                return import_module("realtimeregister.models.bulk_push_transfer_process").BulkPushTransferProcess.from_dict(obj)
            if object_type == 'ChargeCustomerProcess':
                return import_module("realtimeregister.models.charge_customer_process").ChargeCustomerProcess.from_dict(obj)
            if object_type == 'CreateACMESubscriptionProcess':
                return import_module("realtimeregister.models.create_acme_subscription_process").CreateACMESubscriptionProcess.from_dict(obj)
            if object_type == 'CreateApiKeyProcess':
                return import_module("realtimeregister.models.create_api_key_process").CreateApiKeyProcess.from_dict(obj)
            if object_type == 'CreateBrandProcess':
                return import_module("realtimeregister.models.create_brand_process").CreateBrandProcess.from_dict(obj)
            if object_type == 'CreateContactProcess':
                return import_module("realtimeregister.models.create_contact_process").CreateContactProcess.from_dict(obj)
            if object_type == 'CreateCustomerProcess':
                return import_module("realtimeregister.models.create_customer_process").CreateCustomerProcess.from_dict(obj)
            if object_type == 'CreateDepositProcess':
                return import_module("realtimeregister.models.create_deposit_process").CreateDepositProcess.from_dict(obj)
            if object_type == 'CreateDomainProcess':
                return import_module("realtimeregister.models.create_domain_process").CreateDomainProcess.from_dict(obj)
            if object_type == 'CreateHmacKeyProcess':
                return import_module("realtimeregister.models.create_hmac_key_process").CreateHmacKeyProcess.from_dict(obj)
            if object_type == 'CreateHostProcess':
                return import_module("realtimeregister.models.create_host_process").CreateHostProcess.from_dict(obj)
            if object_type == 'CreateNotificationRuleProcess':
                return import_module("realtimeregister.models.create_notification_rule_process").CreateNotificationRuleProcess.from_dict(obj)
            if object_type == 'CreateNotificationScheduleProcess':
                return import_module("realtimeregister.models.create_notification_schedule_process").CreateNotificationScheduleProcess.from_dict(obj)
            if object_type == 'CreateRecoveryKeysProcess':
                return import_module("realtimeregister.models.create_recovery_keys_process").CreateRecoveryKeysProcess.from_dict(obj)
            if object_type == 'CreateSiteLockAccountProcess':
                return import_module("realtimeregister.models.create_site_lock_account_process").CreateSiteLockAccountProcess.from_dict(obj)
            if object_type == 'CreateSiteLockSiteProcess':
                return import_module("realtimeregister.models.create_site_lock_site_process").CreateSiteLockSiteProcess.from_dict(obj)
            if object_type == 'CreateTemplateProcess':
                return import_module("realtimeregister.models.create_template_process").CreateTemplateProcess.from_dict(obj)
            if object_type == 'CreateUserProcess':
                return import_module("realtimeregister.models.create_user_process").CreateUserProcess.from_dict(obj)
            if object_type == 'CreateUserRoleProcess':
                return import_module("realtimeregister.models.create_user_role_process").CreateUserRoleProcess.from_dict(obj)
            if object_type == 'CreateZoneProcess':
                return import_module("realtimeregister.models.create_zone_process").CreateZoneProcess.from_dict(obj)
            if object_type == 'CreditPaymentProcess':
                return import_module("realtimeregister.models.credit_payment_process").CreditPaymentProcess.from_dict(obj)
            if object_type == 'DeactivateCustomerProcess':
                return import_module("realtimeregister.models.deactivate_customer_process").DeactivateCustomerProcess.from_dict(obj)
            if object_type == 'DeactivateMFAProcess':
                return import_module("realtimeregister.models.deactivate_mfa_process").DeactivateMFAProcess.from_dict(obj)
            if object_type == 'DeactivateTOTPProcess':
                return import_module("realtimeregister.models.deactivate_totp_process").DeactivateTOTPProcess.from_dict(obj)
            if object_type == 'DeactivateUserProcess':
                return import_module("realtimeregister.models.deactivate_user_process").DeactivateUserProcess.from_dict(obj)
            if object_type == 'DeleteACMESubscriptionProcess':
                return import_module("realtimeregister.models.delete_acme_subscription_process").DeleteACMESubscriptionProcess.from_dict(obj)
            if object_type == 'DeleteApiKeyProcess':
                return import_module("realtimeregister.models.delete_api_key_process").DeleteApiKeyProcess.from_dict(obj)
            if object_type == 'DeleteBrandProcess':
                return import_module("realtimeregister.models.delete_brand_process").DeleteBrandProcess.from_dict(obj)
            if object_type == 'DeleteContactProcess':
                return import_module("realtimeregister.models.delete_contact_process").DeleteContactProcess.from_dict(obj)
            if object_type == 'DeleteContactRegistryAccountProcess':
                return import_module("realtimeregister.models.delete_contact_registry_account_process").DeleteContactRegistryAccountProcess.from_dict(obj)
            if object_type == 'DeleteDomainProcess':
                return import_module("realtimeregister.models.delete_domain_process").DeleteDomainProcess.from_dict(obj)
            if object_type == 'DeleteHostProcess':
                return import_module("realtimeregister.models.delete_host_process").DeleteHostProcess.from_dict(obj)
            if object_type == 'DeleteNotificationRuleProcess':
                return import_module("realtimeregister.models.delete_notification_rule_process").DeleteNotificationRuleProcess.from_dict(obj)
            if object_type == 'DeleteNotificationScheduleProcess':
                return import_module("realtimeregister.models.delete_notification_schedule_process").DeleteNotificationScheduleProcess.from_dict(obj)
            if object_type == 'DeleteSiteLockAccountProcess':
                return import_module("realtimeregister.models.delete_site_lock_account_process").DeleteSiteLockAccountProcess.from_dict(obj)
            if object_type == 'DeleteSiteLockSiteProcess':
                return import_module("realtimeregister.models.delete_site_lock_site_process").DeleteSiteLockSiteProcess.from_dict(obj)
            if object_type == 'DeleteTemplateProcess':
                return import_module("realtimeregister.models.delete_template_process").DeleteTemplateProcess.from_dict(obj)
            if object_type == 'DeleteUserRoleProcess':
                return import_module("realtimeregister.models.delete_user_role_process").DeleteUserRoleProcess.from_dict(obj)
            if object_type == 'DeleteWebAuthnProcess':
                return import_module("realtimeregister.models.delete_web_authn_process").DeleteWebAuthnProcess.from_dict(obj)
            if object_type == 'DeleteZoneProcess':
                return import_module("realtimeregister.models.delete_zone_process").DeleteZoneProcess.from_dict(obj)
            if object_type == 'ImportCertificateProcess':
                return import_module("realtimeregister.models.import_certificate_process").ImportCertificateProcess.from_dict(obj)
            if object_type == 'IncomingTransferDomainProcess':
                return import_module("realtimeregister.models.incoming_transfer_domain_process").IncomingTransferDomainProcess.from_dict(obj)
            if object_type == 'InternalOutgoingTransferDomainProcess':
                return import_module("realtimeregister.models.internal_outgoing_transfer_domain_process").InternalOutgoingTransferDomainProcess.from_dict(obj)
            if object_type == 'InternalTransferDomainProcess':
                return import_module("realtimeregister.models.internal_transfer_domain_process").InternalTransferDomainProcess.from_dict(obj)
            if object_type == 'KeyRolloverZoneProcess':
                return import_module("realtimeregister.models.key_rollover_zone_process").KeyRolloverZoneProcess.from_dict(obj)
            if object_type == 'NegativeBalanceReachedProcess':
                return import_module("realtimeregister.models.negative_balance_reached_process").NegativeBalanceReachedProcess.from_dict(obj)
            if object_type == 'OutgoingTransferDomainProcess':
                return import_module("realtimeregister.models.outgoing_transfer_domain_process").OutgoingTransferDomainProcess.from_dict(obj)
            if object_type == 'PushTransferDomainProcess':
                return import_module("realtimeregister.models.push_transfer_domain_process").PushTransferDomainProcess.from_dict(obj)
            if object_type == 'ReissueCertificateProcess':
                return import_module("realtimeregister.models.reissue_certificate_process").ReissueCertificateProcess.from_dict(obj)
            if object_type == 'RenewACMESubscriptionProcess':
                return import_module("realtimeregister.models.renew_acme_subscription_process").RenewACMESubscriptionProcess.from_dict(obj)
            if object_type == 'RenewCertificateProcess':
                return import_module("realtimeregister.models.renew_certificate_process").RenewCertificateProcess.from_dict(obj)
            if object_type == 'RenewDomainProcess':
                return import_module("realtimeregister.models.renew_domain_process").RenewDomainProcess.from_dict(obj)
            if object_type == 'RenewSiteLockSiteProcess':
                return import_module("realtimeregister.models.renew_site_lock_site_process").RenewSiteLockSiteProcess.from_dict(obj)
            if object_type == 'RequestCertificateProcess':
                return import_module("realtimeregister.models.request_certificate_process").RequestCertificateProcess.from_dict(obj)
            if object_type == 'ResetSiteLockAccountPasswordProcess':
                return import_module("realtimeregister.models.reset_site_lock_account_password_process").ResetSiteLockAccountPasswordProcess.from_dict(obj)
            if object_type == 'ResetUserPasswordProcess':
                return import_module("realtimeregister.models.reset_user_password_process").ResetUserPasswordProcess.from_dict(obj)
            if object_type == 'RestoreDomainProcess':
                return import_module("realtimeregister.models.restore_domain_process").RestoreDomainProcess.from_dict(obj)
            if object_type == 'RevokeCertificateProcess':
                return import_module("realtimeregister.models.revoke_certificate_process").RevokeCertificateProcess.from_dict(obj)
            if object_type == 'RevokeCustomerProcess':
                return import_module("realtimeregister.models.revoke_customer_process").RevokeCustomerProcess.from_dict(obj)
            if object_type == 'SetCustomerMinimumDepositAmountProcess':
                return import_module("realtimeregister.models.set_customer_minimum_deposit_amount_process").SetCustomerMinimumDepositAmountProcess.from_dict(obj)
            if object_type == 'SetCustomerWatermarksProcess':
                return import_module("realtimeregister.models.set_customer_watermarks_process").SetCustomerWatermarksProcess.from_dict(obj)
            if object_type == 'SetNegativeBalanceProcess':
                return import_module("realtimeregister.models.set_negative_balance_process").SetNegativeBalanceProcess.from_dict(obj)
            if object_type == 'SetupTOTPProcess':
                return import_module("realtimeregister.models.setup_totp_process").SetupTOTPProcess.from_dict(obj)
            if object_type == 'SignCustomerContractProcess':
                return import_module("realtimeregister.models.sign_customer_contract_process").SignCustomerContractProcess.from_dict(obj)
            if object_type == 'SplitContactProcess':
                return import_module("realtimeregister.models.split_contact_process").SplitContactProcess.from_dict(obj)
            if object_type == 'SyncContactProcess':
                return import_module("realtimeregister.models.sync_contact_process").SyncContactProcess.from_dict(obj)
            if object_type == 'SyncDomainProcess':
                return import_module("realtimeregister.models.sync_domain_process").SyncDomainProcess.from_dict(obj)
            if object_type == 'SyncHostProcess':
                return import_module("realtimeregister.models.sync_host_process").SyncHostProcess.from_dict(obj)
            if object_type == 'UpdateACMESubscriptionProcess':
                return import_module("realtimeregister.models.update_acme_subscription_process").UpdateACMESubscriptionProcess.from_dict(obj)
            if object_type == 'UpdateBrandProcess':
                return import_module("realtimeregister.models.update_brand_process").UpdateBrandProcess.from_dict(obj)
            if object_type == 'UpdateBrandTemplateProcess':
                return import_module("realtimeregister.models.update_brand_template_process").UpdateBrandTemplateProcess.from_dict(obj)
            if object_type == 'UpdateContactProcess':
                return import_module("realtimeregister.models.update_contact_process").UpdateContactProcess.from_dict(obj)
            if object_type == 'UpdateContactRegistryPropertiesProcess':
                return import_module("realtimeregister.models.update_contact_registry_properties_process").UpdateContactRegistryPropertiesProcess.from_dict(obj)
            if object_type == 'UpdateCustomerProcess':
                return import_module("realtimeregister.models.update_customer_process").UpdateCustomerProcess.from_dict(obj)
            if object_type == 'UpdateDomainProcess':
                return import_module("realtimeregister.models.update_domain_process").UpdateDomainProcess.from_dict(obj)
            if object_type == 'UpdateHostProcess':
                return import_module("realtimeregister.models.update_host_process").UpdateHostProcess.from_dict(obj)
            if object_type == 'UpdateNotificationRuleProcess':
                return import_module("realtimeregister.models.update_notification_rule_process").UpdateNotificationRuleProcess.from_dict(obj)
            if object_type == 'UpdateNotificationScheduleProcess':
                return import_module("realtimeregister.models.update_notification_schedule_process").UpdateNotificationScheduleProcess.from_dict(obj)
            if object_type == 'UpdatePrivacyContactProcess':
                return import_module("realtimeregister.models.update_privacy_contact_process").UpdatePrivacyContactProcess.from_dict(obj)
            if object_type == 'UpdateSiteLockSiteProcess':
                return import_module("realtimeregister.models.update_site_lock_site_process").UpdateSiteLockSiteProcess.from_dict(obj)
            if object_type == 'UpdateTemplateProcess':
                return import_module("realtimeregister.models.update_template_process").UpdateTemplateProcess.from_dict(obj)
            if object_type == 'UpdateUserProcess':
                return import_module("realtimeregister.models.update_user_process").UpdateUserProcess.from_dict(obj)
            if object_type == 'UpdateUserRoleProcess':
                return import_module("realtimeregister.models.update_user_role_process").UpdateUserRoleProcess.from_dict(obj)
            if object_type == 'UpdateZoneProcess':
                return import_module("realtimeregister.models.update_zone_process").UpdateZoneProcess.from_dict(obj)
            if object_type == 'ValidateACMESubscriptionProcess':
                return import_module("realtimeregister.models.validate_acme_subscription_process").ValidateACMESubscriptionProcess.from_dict(obj)
            if object_type == 'ValidateContactProcess':
                return import_module("realtimeregister.models.validate_contact_process").ValidateContactProcess.from_dict(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "reservation": obj.get("reservation"),
            "transaction": obj.get("transaction"),
            "refund": obj.get("refund"),
            "command": obj.get("command"),
            "id": obj.get("id"),
            "user": obj.get("user"),
            "customer": obj.get("customer"),
            "status": obj.get("status"),
            "createdDate": obj.get("createdDate"),
            "updatedDate": obj.get("updatedDate"),
            "startedDate": obj.get("startedDate"),
            "type": obj.get("type"),
            "identifier": obj.get("identifier"),
            "action": obj.get("action"),
            "resumeTypes": obj.get("resumeTypes"),
            "billables": [ProcessBillable.from_dict(_item) for _item in obj["billables"]] if obj.get("billables") is not None else None,
            "error": SrsError.from_dict(obj["error"]) if obj.get("error") is not None else None,
            "statusDetail": obj.get("statusDetail"),
            "commandType": obj.get("commandType")
        }))
        return _obj


