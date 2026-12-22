# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from importlib import import_module
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing_extensions import Annotated
from realtimeregister.models.notification_payload import NotificationPayload
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from realtimeregister.models.acme_subscription_expiry_report_notification import AcmeSubscriptionExpiryReportNotification
    from realtimeregister.models.abuse_domain_notification import AbuseDomainNotification
    from realtimeregister.models.domain_notification import DomainNotification
    from realtimeregister.models.auto_update_domain_notification import AutoUpdateDomainNotification
    from realtimeregister.models.charge_customer_notification import ChargeCustomerNotification
    from realtimeregister.models.acme_subscription_notification import AcmeSubscriptionNotification
    from realtimeregister.models.create_domain_notification import CreateDomainNotification
    from realtimeregister.models.host_notification import HostNotification
    from realtimeregister.models.site_lock_notification import SiteLockNotification
    from realtimeregister.models.dns_zone_notification import DnsZoneNotification
    from realtimeregister.models.billing_notification import BillingNotification
    from realtimeregister.models.domain_expiry_report_notification import DomainExpiryReportNotification
    from realtimeregister.models.invalid_brand_notification import InvalidBrandNotification
    from realtimeregister.models.premium_domain_change_price_notification import PremiumDomainChangePriceNotification
    from realtimeregister.models.provider_balance_notification import ProviderBalanceNotification
    from realtimeregister.models.refund_billable_notification import RefundBillableNotification
    from realtimeregister.models.provider_notification import ProviderNotification
    from realtimeregister.models.renew_domain_notification import RenewDomainNotification
    from realtimeregister.models.ssl_certificate_notification import SslCertificateNotification
    from realtimeregister.models.ssl_certificate_expiry_report_notification import SslCertificateExpiryReportNotification
    from realtimeregister.models.site_lock_site_renewal_report_notification import SiteLockSiteRenewalReportNotification
    from realtimeregister.models.sync_domain_notification import SyncDomainNotification
    from realtimeregister.models.sync_host_notification import SyncHostNotification
    from realtimeregister.models.transfer_domain_notification import TransferDomainNotification
    from realtimeregister.models.update_contact_notification import UpdateContactNotification
    from realtimeregister.models.update_customer_notification import UpdateCustomerNotification
    from realtimeregister.models.update_user_notification import UpdateUserNotification
    from realtimeregister.models.user_password_reset_notification import UserPasswordResetNotification
    from realtimeregister.models.validate_contact_notification import ValidateContactNotification
    from realtimeregister.models.icann_rde_deposit_notification import IcannRdeDepositNotification
    from realtimeregister.models.notification_report import NotificationReport
    from realtimeregister.models.update_price_group_notification import UpdatePriceGroupNotification

class Notification(BaseModel):
    """
    A notification.

    Listed below are the generic notification fields. The eventType tells which type of notification it is, and so which fields it adds and which payload it carries.
    """ # noqa: E501
    id: StrictInt = Field(description="The ID of the notification")
    fire_date: datetime = Field(description="The date the notification was fired", validation_alias="fireDate", serialization_alias="fireDate")
    read_date: Optional[datetime] = Field(default=None, description="The date the notification was read", validation_alias="readDate", serialization_alias="readDate")
    acknowledge_date: Optional[datetime] = Field(default=None, description="The date the notification was acknowledged", validation_alias="acknowledgeDate", serialization_alias="acknowledgeDate")
    delivery_date: Optional[datetime] = Field(default=None, description="The date the notification was delivered (via webhook)", validation_alias="deliveryDate", serialization_alias="deliveryDate")
    message: StrictStr = Field(description="The message of the notification")
    reason: Optional[StrictStr] = Field(default=None, description="The reason of the notification")
    customer: Optional[Annotated[str, Field(min_length=3, strict=True, max_length=40)]] = Field(default=None, description="The customer the notification belongs to")
    process: Optional[StrictInt] = Field(default=None, description="The ID of the process the notification was triggered from")
    payload: Optional[NotificationPayload] = Field(default=None, description="The payload of the notification. Its type depends on the eventType; the schema of an event type narrows it down to that type.")
    event_type: StrictStr = Field(description="The event type of the notification, which determines its notification type and payload", validation_alias="eventType", serialization_alias="eventType")
    status_detail: Optional[StrictStr] = Field(default=None, description="Status detail of the subject at the time of the event", validation_alias="statusDetail", serialization_alias="statusDetail")
    notification_type: StrictStr = Field(description="The notification type", validation_alias="notificationType", serialization_alias="notificationType")
    is_async: StrictBool = Field(description="Flag indicating if the notification relates to an asynchronous event. An asynchronous event is any event which was not immediately completed or an event triggered by the system.", validation_alias="isAsync", serialization_alias="isAsync")
    process_identifier: Optional[StrictStr] = Field(default=None, description="The process identifier (i.e. domain name, host name, contact handle)", validation_alias="processIdentifier", serialization_alias="processIdentifier")
    process_type: Optional[StrictStr] = Field(default=None, description="The process type (i.e. domain, host, contact)", validation_alias="processType", serialization_alias="processType")
    __properties: ClassVar[List[str]] = ["id", "fireDate", "readDate", "acknowledgeDate", "deliveryDate", "message", "reason", "customer", "process", "payload", "eventType", "statusDetail", "notificationType", "isAsync", "processIdentifier", "processType"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


    # JSON field name that stores the object type
    __discriminator_property_name: ClassVar[str] = 'eventType'

    # discriminator mappings
    __discriminator_value_class_map: ClassVar[Dict[str, str]] = {
        'ACMESubscriptionExpiryReportEvent': 'AcmeSubscriptionExpiryReportNotification','AbuseDomainEvent': 'AbuseDomainNotification','AutoDeleteDomainEvent': 'DomainNotification','AutoDeleteDomainFailedEvent': 'DomainNotification','AutoRenewDomainFailedEvent': 'DomainNotification','AutoUpdateDomainEvent': 'AutoUpdateDomainNotification','ChargeCustomerEvent': 'ChargeCustomerNotification','CreateACMESubscriptionEvent': 'AcmeSubscriptionNotification','CreateDomainEvent': 'CreateDomainNotification','CreateHostEvent': 'HostNotification','CreateSiteLockSiteEvent': 'SiteLockNotification','CreateZoneEvent': 'DnsZoneNotification','DTSDomainStatusChangedEvent': 'DomainNotification','DeleteACMESubscriptionEvent': 'AcmeSubscriptionNotification','DeleteDomainEvent': 'DomainNotification','DeleteHostEvent': 'HostNotification','DeleteSiteLockSiteEvent': 'SiteLockNotification','DepositEvent': 'BillingNotification','DnsZoneKeyRolloverEvent': 'DnsZoneNotification','DomainExpiryReportEvent': 'DomainExpiryReportNotification','InvalidBrandEvent': 'InvalidBrandNotification','NegativeBalanceEvent': 'BillingNotification','NegativeBalanceGrantedEvent': 'BillingNotification','PremiumDomainChangePriceEvent': 'PremiumDomainChangePriceNotification','ProviderBalanceEvent': 'ProviderBalanceNotification','RefundBillableEvent': 'RefundBillableNotification','RegistryNotifyEvent': 'ProviderNotification','RenewACMESubscriptionEvent': 'AcmeSubscriptionNotification','RenewDomainEvent': 'RenewDomainNotification','RenewSiteLockSiteEvent': 'SiteLockNotification','RenewSiteLockSiteFailedEvent': 'SiteLockNotification','RequestCertificateEvent': 'SslCertificateNotification','RestoreDomainEvent': 'DomainNotification','RevokeCertificateEvent': 'SslCertificateNotification','SSLCertificateExpiryReportEvent': 'SslCertificateExpiryReportNotification','SiteLockSiteRenewalReportEvent': 'SiteLockSiteRenewalReportNotification','SyncDomainEvent': 'SyncDomainNotification','SyncHostEvent': 'SyncHostNotification','TransferDomainEvent': 'TransferDomainNotification','UpdateACMESubscriptionEvent': 'AcmeSubscriptionNotification','UpdateContactEvent': 'UpdateContactNotification','UpdateCustomerEvent': 'UpdateCustomerNotification','UpdateDomainEvent': 'DomainNotification','UpdateHostEvent': 'HostNotification','UpdateSiteLockSiteEvent': 'SiteLockNotification','UpdateUserEvent': 'UpdateUserNotification','UpdateZoneEvent': 'DnsZoneNotification','UserPasswordResetEvent': 'UserPasswordResetNotification','ValidateACMESubscriptionEvent': 'AcmeSubscriptionNotification','ValidateContactEvent': 'ValidateContactNotification','WatermarkReachedEvent': 'BillingNotification','IcannRdeDepositNotification': 'IcannRdeDepositNotification','NotificationReport': 'NotificationReport','UpdatePriceGroupNotification': 'UpdatePriceGroupNotification'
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
    def from_json(cls, json_str: str) -> Optional[Union[AcmeSubscriptionExpiryReportNotification, AbuseDomainNotification, DomainNotification, DomainNotification, DomainNotification, AutoUpdateDomainNotification, ChargeCustomerNotification, AcmeSubscriptionNotification, CreateDomainNotification, HostNotification, SiteLockNotification, DnsZoneNotification, DomainNotification, AcmeSubscriptionNotification, DomainNotification, HostNotification, SiteLockNotification, BillingNotification, DnsZoneNotification, DomainExpiryReportNotification, InvalidBrandNotification, BillingNotification, BillingNotification, PremiumDomainChangePriceNotification, ProviderBalanceNotification, RefundBillableNotification, ProviderNotification, AcmeSubscriptionNotification, RenewDomainNotification, SiteLockNotification, SiteLockNotification, SslCertificateNotification, DomainNotification, SslCertificateNotification, SslCertificateExpiryReportNotification, SiteLockSiteRenewalReportNotification, SyncDomainNotification, SyncHostNotification, TransferDomainNotification, AcmeSubscriptionNotification, UpdateContactNotification, UpdateCustomerNotification, DomainNotification, HostNotification, SiteLockNotification, UpdateUserNotification, DnsZoneNotification, UserPasswordResetNotification, AcmeSubscriptionNotification, ValidateContactNotification, BillingNotification, IcannRdeDepositNotification, NotificationReport, UpdatePriceGroupNotification]]:
        """Create an instance of Notification from a JSON string"""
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
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Union[AcmeSubscriptionExpiryReportNotification, AbuseDomainNotification, DomainNotification, DomainNotification, DomainNotification, AutoUpdateDomainNotification, ChargeCustomerNotification, AcmeSubscriptionNotification, CreateDomainNotification, HostNotification, SiteLockNotification, DnsZoneNotification, DomainNotification, AcmeSubscriptionNotification, DomainNotification, HostNotification, SiteLockNotification, BillingNotification, DnsZoneNotification, DomainExpiryReportNotification, InvalidBrandNotification, BillingNotification, BillingNotification, PremiumDomainChangePriceNotification, ProviderBalanceNotification, RefundBillableNotification, ProviderNotification, AcmeSubscriptionNotification, RenewDomainNotification, SiteLockNotification, SiteLockNotification, SslCertificateNotification, DomainNotification, SslCertificateNotification, SslCertificateExpiryReportNotification, SiteLockSiteRenewalReportNotification, SyncDomainNotification, SyncHostNotification, TransferDomainNotification, AcmeSubscriptionNotification, UpdateContactNotification, UpdateCustomerNotification, DomainNotification, HostNotification, SiteLockNotification, UpdateUserNotification, DnsZoneNotification, UserPasswordResetNotification, AcmeSubscriptionNotification, ValidateContactNotification, BillingNotification, IcannRdeDepositNotification, NotificationReport, UpdatePriceGroupNotification]]:
        """Create an instance of Notification from a dict"""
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
        if object_type is not None and object_type != 'Notification':
            if object_type == 'AcmeSubscriptionExpiryReportNotification':
                return import_module("realtimeregister.models.acme_subscription_expiry_report_notification").AcmeSubscriptionExpiryReportNotification.from_dict(obj)
            if object_type == 'AbuseDomainNotification':
                return import_module("realtimeregister.models.abuse_domain_notification").AbuseDomainNotification.from_dict(obj)
            if object_type == 'DomainNotification':
                return import_module("realtimeregister.models.domain_notification").DomainNotification.from_dict(obj)
            if object_type == 'DomainNotification':
                return import_module("realtimeregister.models.domain_notification").DomainNotification.from_dict(obj)
            if object_type == 'DomainNotification':
                return import_module("realtimeregister.models.domain_notification").DomainNotification.from_dict(obj)
            if object_type == 'AutoUpdateDomainNotification':
                return import_module("realtimeregister.models.auto_update_domain_notification").AutoUpdateDomainNotification.from_dict(obj)
            if object_type == 'ChargeCustomerNotification':
                return import_module("realtimeregister.models.charge_customer_notification").ChargeCustomerNotification.from_dict(obj)
            if object_type == 'AcmeSubscriptionNotification':
                return import_module("realtimeregister.models.acme_subscription_notification").AcmeSubscriptionNotification.from_dict(obj)
            if object_type == 'CreateDomainNotification':
                return import_module("realtimeregister.models.create_domain_notification").CreateDomainNotification.from_dict(obj)
            if object_type == 'HostNotification':
                return import_module("realtimeregister.models.host_notification").HostNotification.from_dict(obj)
            if object_type == 'SiteLockNotification':
                return import_module("realtimeregister.models.site_lock_notification").SiteLockNotification.from_dict(obj)
            if object_type == 'DnsZoneNotification':
                return import_module("realtimeregister.models.dns_zone_notification").DnsZoneNotification.from_dict(obj)
            if object_type == 'DomainNotification':
                return import_module("realtimeregister.models.domain_notification").DomainNotification.from_dict(obj)
            if object_type == 'AcmeSubscriptionNotification':
                return import_module("realtimeregister.models.acme_subscription_notification").AcmeSubscriptionNotification.from_dict(obj)
            if object_type == 'DomainNotification':
                return import_module("realtimeregister.models.domain_notification").DomainNotification.from_dict(obj)
            if object_type == 'HostNotification':
                return import_module("realtimeregister.models.host_notification").HostNotification.from_dict(obj)
            if object_type == 'SiteLockNotification':
                return import_module("realtimeregister.models.site_lock_notification").SiteLockNotification.from_dict(obj)
            if object_type == 'BillingNotification':
                return import_module("realtimeregister.models.billing_notification").BillingNotification.from_dict(obj)
            if object_type == 'DnsZoneNotification':
                return import_module("realtimeregister.models.dns_zone_notification").DnsZoneNotification.from_dict(obj)
            if object_type == 'DomainExpiryReportNotification':
                return import_module("realtimeregister.models.domain_expiry_report_notification").DomainExpiryReportNotification.from_dict(obj)
            if object_type == 'InvalidBrandNotification':
                return import_module("realtimeregister.models.invalid_brand_notification").InvalidBrandNotification.from_dict(obj)
            if object_type == 'BillingNotification':
                return import_module("realtimeregister.models.billing_notification").BillingNotification.from_dict(obj)
            if object_type == 'BillingNotification':
                return import_module("realtimeregister.models.billing_notification").BillingNotification.from_dict(obj)
            if object_type == 'PremiumDomainChangePriceNotification':
                return import_module("realtimeregister.models.premium_domain_change_price_notification").PremiumDomainChangePriceNotification.from_dict(obj)
            if object_type == 'ProviderBalanceNotification':
                return import_module("realtimeregister.models.provider_balance_notification").ProviderBalanceNotification.from_dict(obj)
            if object_type == 'RefundBillableNotification':
                return import_module("realtimeregister.models.refund_billable_notification").RefundBillableNotification.from_dict(obj)
            if object_type == 'ProviderNotification':
                return import_module("realtimeregister.models.provider_notification").ProviderNotification.from_dict(obj)
            if object_type == 'AcmeSubscriptionNotification':
                return import_module("realtimeregister.models.acme_subscription_notification").AcmeSubscriptionNotification.from_dict(obj)
            if object_type == 'RenewDomainNotification':
                return import_module("realtimeregister.models.renew_domain_notification").RenewDomainNotification.from_dict(obj)
            if object_type == 'SiteLockNotification':
                return import_module("realtimeregister.models.site_lock_notification").SiteLockNotification.from_dict(obj)
            if object_type == 'SiteLockNotification':
                return import_module("realtimeregister.models.site_lock_notification").SiteLockNotification.from_dict(obj)
            if object_type == 'SslCertificateNotification':
                return import_module("realtimeregister.models.ssl_certificate_notification").SslCertificateNotification.from_dict(obj)
            if object_type == 'DomainNotification':
                return import_module("realtimeregister.models.domain_notification").DomainNotification.from_dict(obj)
            if object_type == 'SslCertificateNotification':
                return import_module("realtimeregister.models.ssl_certificate_notification").SslCertificateNotification.from_dict(obj)
            if object_type == 'SslCertificateExpiryReportNotification':
                return import_module("realtimeregister.models.ssl_certificate_expiry_report_notification").SslCertificateExpiryReportNotification.from_dict(obj)
            if object_type == 'SiteLockSiteRenewalReportNotification':
                return import_module("realtimeregister.models.site_lock_site_renewal_report_notification").SiteLockSiteRenewalReportNotification.from_dict(obj)
            if object_type == 'SyncDomainNotification':
                return import_module("realtimeregister.models.sync_domain_notification").SyncDomainNotification.from_dict(obj)
            if object_type == 'SyncHostNotification':
                return import_module("realtimeregister.models.sync_host_notification").SyncHostNotification.from_dict(obj)
            if object_type == 'TransferDomainNotification':
                return import_module("realtimeregister.models.transfer_domain_notification").TransferDomainNotification.from_dict(obj)
            if object_type == 'AcmeSubscriptionNotification':
                return import_module("realtimeregister.models.acme_subscription_notification").AcmeSubscriptionNotification.from_dict(obj)
            if object_type == 'UpdateContactNotification':
                return import_module("realtimeregister.models.update_contact_notification").UpdateContactNotification.from_dict(obj)
            if object_type == 'UpdateCustomerNotification':
                return import_module("realtimeregister.models.update_customer_notification").UpdateCustomerNotification.from_dict(obj)
            if object_type == 'DomainNotification':
                return import_module("realtimeregister.models.domain_notification").DomainNotification.from_dict(obj)
            if object_type == 'HostNotification':
                return import_module("realtimeregister.models.host_notification").HostNotification.from_dict(obj)
            if object_type == 'SiteLockNotification':
                return import_module("realtimeregister.models.site_lock_notification").SiteLockNotification.from_dict(obj)
            if object_type == 'UpdateUserNotification':
                return import_module("realtimeregister.models.update_user_notification").UpdateUserNotification.from_dict(obj)
            if object_type == 'DnsZoneNotification':
                return import_module("realtimeregister.models.dns_zone_notification").DnsZoneNotification.from_dict(obj)
            if object_type == 'UserPasswordResetNotification':
                return import_module("realtimeregister.models.user_password_reset_notification").UserPasswordResetNotification.from_dict(obj)
            if object_type == 'AcmeSubscriptionNotification':
                return import_module("realtimeregister.models.acme_subscription_notification").AcmeSubscriptionNotification.from_dict(obj)
            if object_type == 'ValidateContactNotification':
                return import_module("realtimeregister.models.validate_contact_notification").ValidateContactNotification.from_dict(obj)
            if object_type == 'BillingNotification':
                return import_module("realtimeregister.models.billing_notification").BillingNotification.from_dict(obj)
            if object_type == 'IcannRdeDepositNotification':
                return import_module("realtimeregister.models.icann_rde_deposit_notification").IcannRdeDepositNotification.from_dict(obj)
            if object_type == 'NotificationReport':
                return import_module("realtimeregister.models.notification_report").NotificationReport.from_dict(obj)
            if object_type == 'UpdatePriceGroupNotification':
                return import_module("realtimeregister.models.update_price_group_notification").UpdatePriceGroupNotification.from_dict(obj)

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
            "processType": obj.get("processType")
        }))
        return _obj


