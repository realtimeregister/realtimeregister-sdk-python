# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.approval_type import ApprovalType
from realtimeregister.models.contact_restrictions import ContactRestrictions
from realtimeregister.models.domain_status import DomainStatus
from realtimeregister.models.domain_syntax import DomainSyntax
from realtimeregister.models.gdpr_category import GdprCategory
from realtimeregister.models.host_restrictions_response import HostRestrictionsResponse
from realtimeregister.models.launch_phase import LaunchPhase
from realtimeregister.models.metadata_property import MetadataProperty
from realtimeregister.models.nameserver_restrictions import NameserverRestrictions
from realtimeregister.models.premium_support import PremiumSupport
from realtimeregister.models.registrant_restrictions import RegistrantRestrictions
from realtimeregister.models.renewal_on_transfer import RenewalOnTransfer
from realtimeregister.models.tld_feature import TldFeature
from realtimeregister.models.verification_requirement import VerificationRequirement
from realtimeregister.models.whois_exposure import WhoisExposure
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class TldMetadata(BaseModel):
    """
    The metadata for the TLD
    """ # noqa: E501
    add_grace_period: Optional[StrictInt] = Field(default=None, description="The period in days in which a domain may be deleted and a conditional refund can be claimed", validation_alias="addGracePeriod", serialization_alias="addGracePeriod")
    adjustable_auth_code: StrictBool = Field(description="Whether or not the auth code can be auto regenerated", validation_alias="adjustableAuthCode", serialization_alias="adjustableAuthCode")
    admin_contacts: Optional[ContactRestrictions] = Field(default=None, description="Restrictions on the admin contact", validation_alias="adminContacts", serialization_alias="adminContacts")
    allowed_dnssec_algorithms: Optional[List[StrictInt]] = Field(default=None, description="The supported DNSSEC algorithms", validation_alias="allowedDnssecAlgorithms", serialization_alias="allowedDnssecAlgorithms")
    allowed_dnssec_records: Optional[StrictInt] = Field(default=None, description="Maximum number of allowed DNSSEC record types", validation_alias="allowedDnssecRecords", serialization_alias="allowedDnssecRecords")
    auto_renew_domain_periods: List[StrictInt] = Field(description="List of supported periods for automatic domain renewal, in months", validation_alias="autoRenewDomainPeriods", serialization_alias="autoRenewDomainPeriods")
    auto_renew_grace_period: Optional[StrictInt] = Field(default=None, description="The period in days in which an auto renewed domain may be deleted and a conditional refund can be claimed", validation_alias="autoRenewGracePeriod", serialization_alias="autoRenewGracePeriod")
    billing_contacts: Optional[ContactRestrictions] = Field(default=None, description="Restrictions on the billing contact", validation_alias="billingContacts", serialization_alias="billingContacts")
    contact_properties: Optional[List[MetadataProperty]] = Field(default=None, description="Registry specific contact properties", validation_alias="contactProperties", serialization_alias="contactProperties")
    create_domain_periods: List[StrictInt] = Field(description="List of supported periods with domain creation, in months", validation_alias="createDomainPeriods", serialization_alias="createDomainPeriods")
    creation_requires_pre_validation: StrictBool = Field(description="Whether or not the domain creation is dependent on the registrant being validated", validation_alias="creationRequiresPreValidation", serialization_alias="creationRequiresPreValidation")
    verification_requirements: Optional[List[VerificationRequirement]] = Field(default=None, description="The verification requirements for the registrant", validation_alias="verificationRequirements", serialization_alias="verificationRequirements")
    custom_authcode_support: StrictBool = Field(description="Whether or not the auth code can be customized", validation_alias="customAuthcodeSupport", serialization_alias="customAuthcodeSupport")
    domain_syntax: Optional[DomainSyntax] = Field(default=None, description="Syntax restrictions on the domain name", validation_alias="domainSyntax", serialization_alias="domainSyntax")
    expiry_date_offset: Optional[StrictInt] = Field(default=None, description="The offset for the expiry date when the automatic domain renewal is started, in seconds", validation_alias="expiryDateOffset", serialization_alias="expiryDateOffset")
    nameservers: Optional[NameserverRestrictions] = Field(default=None, description="Restrictions on the name servers of the domain")
    hosts: Optional[HostRestrictionsResponse] = Field(default=None, description="Restrictions on the addresses of a host")
    pending_delete_period: Optional[StrictInt] = Field(default=None, description="Domain deletion confirmation awaited by the registry, in days", validation_alias="pendingDeletePeriod", serialization_alias="pendingDeletePeriod")
    possible_client_domain_statuses: Optional[List[DomainStatus]] = Field(default=None, description="Supported client domain statuses", validation_alias="possibleClientDomainStatuses", serialization_alias="possibleClientDomainStatuses")
    redemption_period: Optional[StrictInt] = Field(default=None, description="The period in days in which a deleted domain can be restored", validation_alias="redemptionPeriod", serialization_alias="redemptionPeriod")
    registrant: Optional[RegistrantRestrictions] = Field(default=None, description="Restrictions on the registrant contact")
    renew_domain_periods: List[StrictInt] = Field(description="List of supported periods with domain renewal, in months", validation_alias="renewDomainPeriods", serialization_alias="renewDomainPeriods")
    renew_grace_period: Optional[StrictInt] = Field(default=None, description="The period in days in which a renewed domain may be deleted and a conditional refund can be claimed", validation_alias="renewGracePeriod", serialization_alias="renewGracePeriod")
    tech_contacts: Optional[ContactRestrictions] = Field(default=None, description="Restrictions on the tech contact", validation_alias="techContacts", serialization_alias="techContacts")
    transfer_domain_periods: Optional[List[StrictInt]] = Field(default=None, description="List of supported periods with domain transfer, in months", validation_alias="transferDomainPeriods", serialization_alias="transferDomainPeriods")
    transfer_foa: StrictBool = Field(description="Whether or not the transfer process requires accepting of FOA", validation_alias="transferFOA", serialization_alias="transferFOA")
    transfer_grace_period: Optional[StrictInt] = Field(default=None, description="The period in days in which a transferred domain may be deleted and a conditional refund can be claimed", validation_alias="transferGracePeriod", serialization_alias="transferGracePeriod")
    transfer_requires_authcode: StrictBool = Field(description="Whether or not the transfer process requires an auth code", validation_alias="transferRequiresAuthcode", serialization_alias="transferRequiresAuthcode")
    transfer_supports_authcode: StrictBool = Field(description="Whether or not the transfer process supports an auth code", validation_alias="transferSupportsAuthcode", serialization_alias="transferSupportsAuthcode")
    validation_category: Optional[StrictStr] = Field(default=None, description="If validation is required, the name of the required validation category", validation_alias="validationCategory", serialization_alias="validationCategory")
    zone_check: Optional[StrictStr] = Field(default=None, description="Set if a zone check is performed by the registry, contains the url to the check form at the registry", validation_alias="zoneCheck", serialization_alias="zoneCheck")
    features_available: List[TldFeature] = Field(description="The features available for the TLD", validation_alias="featuresAvailable", serialization_alias="featuresAvailable")
    launch_phases: Optional[List[LaunchPhase]] = Field(default=None, description="The launch phases available for the TLD", validation_alias="launchPhases", serialization_alias="launchPhases")
    registrant_change_approval_required: StrictBool = Field(description="Material changes to registrant data require IRTP-C approval", validation_alias="registrantChangeApprovalRequired", serialization_alias="registrantChangeApprovalRequired")
    registrant_change_transfer_lock: StrictBool = Field(description="The domain will be locked for transfer after registrant change", validation_alias="registrantChangeTransferLock", serialization_alias="registrantChangeTransferLock")
    jurisdiction: Optional[StrictStr] = Field(default=None, description="Applicable jurisdiction for registrations")
    terms_of_service: Optional[StrictStr] = Field(default=None, description="Link to registry terms of service applicable to registrations", validation_alias="termsOfService", serialization_alias="termsOfService")
    privacy_policy: Optional[StrictStr] = Field(default=None, description="Link to registry privacy policy applicable to registrations", validation_alias="privacyPolicy", serialization_alias="privacyPolicy")
    whois_exposure: WhoisExposure = Field(description="Indication of the data publicly exposed over whois, port 43 and web", validation_alias="whoisExposure", serialization_alias="whoisExposure")
    gdpr_category: GdprCategory = Field(description="Categorization specific to GDPR compliance", validation_alias="gdprCategory", serialization_alias="gdprCategory")
    registration_notice: Optional[StrictStr] = Field(default=None, description="Notice that must be shown to the registrant during registration", validation_alias="registrationNotice", serialization_alias="registrationNotice")
    premium_support: PremiumSupport = Field(description="Type of premium support the TLD offers", validation_alias="premiumSupport", serialization_alias="premiumSupport")
    restore_includes_renew: StrictBool = Field(description="Indicates if the restore fee of a domain includes the renewal fee, or this is charged separately when necessary", validation_alias="restoreIncludesRenew", serialization_alias="restoreIncludesRenew")
    renewal_on_transfer: RenewalOnTransfer = Field(description="Indicates if a renewal is charged when a transfer is initiated", validation_alias="renewalOnTransfer", serialization_alias="renewalOnTransfer")
    allow_designated_agent: Optional[ApprovalType] = Field(default=None, description="When registrant change requires approval, indicates the allowed designated agent type. When the type is \"BOTH\", you can also use only \"OLD\" or \"NEW\"", validation_alias="allowDesignatedAgent", serialization_alias="allowDesignatedAgent")
    send_wdrp_notifications: Optional[StrictBool] = Field(default=None, description="Indicates whether RTR sends WDRP notification emails for this TLD", validation_alias="sendWdrpNotifications", serialization_alias="sendWdrpNotifications")
    send_errp_notifications: Optional[StrictBool] = Field(default=None, description="Indicates whether RTR sends ERRP notification emails for this TLD", validation_alias="sendErrpNotifications", serialization_alias="sendErrpNotifications")
    transfer_lock_days: Optional[StrictInt] = Field(default=None, description="How long a domain is locked after a transfer, in days", validation_alias="transferLockDays", serialization_alias="transferLockDays")
    __properties: ClassVar[List[str]] = ["addGracePeriod", "adjustableAuthCode", "adminContacts", "allowedDnssecAlgorithms", "allowedDnssecRecords", "autoRenewDomainPeriods", "autoRenewGracePeriod", "billingContacts", "contactProperties", "createDomainPeriods", "creationRequiresPreValidation", "verificationRequirements", "customAuthcodeSupport", "domainSyntax", "expiryDateOffset", "nameservers", "hosts", "pendingDeletePeriod", "possibleClientDomainStatuses", "redemptionPeriod", "registrant", "renewDomainPeriods", "renewGracePeriod", "techContacts", "transferDomainPeriods", "transferFOA", "transferGracePeriod", "transferRequiresAuthcode", "transferSupportsAuthcode", "validationCategory", "zoneCheck", "featuresAvailable", "launchPhases", "registrantChangeApprovalRequired", "registrantChangeTransferLock", "jurisdiction", "termsOfService", "privacyPolicy", "whoisExposure", "gdprCategory", "registrationNotice", "premiumSupport", "restoreIncludesRenew", "renewalOnTransfer", "allowDesignatedAgent", "sendWdrpNotifications", "sendErrpNotifications", "transferLockDays"]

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
        """Create an instance of TldMetadata from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of admin_contacts
        if self.admin_contacts:
            _dict['adminContacts'] = self.admin_contacts.to_dict()
        # override the default output from pydantic by calling `to_dict()` of billing_contacts
        if self.billing_contacts:
            _dict['billingContacts'] = self.billing_contacts.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in contact_properties (list)
        _items = []
        if self.contact_properties:
            for _item_contact_properties in self.contact_properties:
                _items.append(_item_contact_properties.to_dict() if _item_contact_properties is not None else None)
            _dict['contactProperties'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in verification_requirements (list)
        _items = []
        if self.verification_requirements:
            for _item_verification_requirements in self.verification_requirements:
                _items.append(_item_verification_requirements.to_dict() if _item_verification_requirements is not None else None)
            _dict['verificationRequirements'] = _items
        # override the default output from pydantic by calling `to_dict()` of domain_syntax
        if self.domain_syntax:
            _dict['domainSyntax'] = self.domain_syntax.to_dict()
        # override the default output from pydantic by calling `to_dict()` of nameservers
        if self.nameservers:
            _dict['nameservers'] = self.nameservers.to_dict()
        # override the default output from pydantic by calling `to_dict()` of hosts
        if self.hosts:
            _dict['hosts'] = self.hosts.to_dict()
        # override the default output from pydantic by calling `to_dict()` of registrant
        if self.registrant:
            _dict['registrant'] = self.registrant.to_dict()
        # override the default output from pydantic by calling `to_dict()` of tech_contacts
        if self.tech_contacts:
            _dict['techContacts'] = self.tech_contacts.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in launch_phases (list)
        _items = []
        if self.launch_phases:
            for _item_launch_phases in self.launch_phases:
                _items.append(_item_launch_phases.to_dict() if _item_launch_phases is not None else None)
            _dict['launchPhases'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of TldMetadata from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "addGracePeriod": obj.get("addGracePeriod"),
            "adjustableAuthCode": obj.get("adjustableAuthCode"),
            "adminContacts": ContactRestrictions.from_dict(obj["adminContacts"]) if obj.get("adminContacts") is not None else None,
            "allowedDnssecAlgorithms": obj.get("allowedDnssecAlgorithms"),
            "allowedDnssecRecords": obj.get("allowedDnssecRecords"),
            "autoRenewDomainPeriods": obj.get("autoRenewDomainPeriods"),
            "autoRenewGracePeriod": obj.get("autoRenewGracePeriod"),
            "billingContacts": ContactRestrictions.from_dict(obj["billingContacts"]) if obj.get("billingContacts") is not None else None,
            "contactProperties": [MetadataProperty.from_dict(_item) for _item in obj["contactProperties"]] if obj.get("contactProperties") is not None else None,
            "createDomainPeriods": obj.get("createDomainPeriods"),
            "creationRequiresPreValidation": obj.get("creationRequiresPreValidation"),
            "verificationRequirements": [VerificationRequirement.from_dict(_item) for _item in obj["verificationRequirements"]] if obj.get("verificationRequirements") is not None else None,
            "customAuthcodeSupport": obj.get("customAuthcodeSupport"),
            "domainSyntax": DomainSyntax.from_dict(obj["domainSyntax"]) if obj.get("domainSyntax") is not None else None,
            "expiryDateOffset": obj.get("expiryDateOffset"),
            "nameservers": NameserverRestrictions.from_dict(obj["nameservers"]) if obj.get("nameservers") is not None else None,
            "hosts": HostRestrictionsResponse.from_dict(obj["hosts"]) if obj.get("hosts") is not None else None,
            "pendingDeletePeriod": obj.get("pendingDeletePeriod"),
            "possibleClientDomainStatuses": obj.get("possibleClientDomainStatuses"),
            "redemptionPeriod": obj.get("redemptionPeriod"),
            "registrant": RegistrantRestrictions.from_dict(obj["registrant"]) if obj.get("registrant") is not None else None,
            "renewDomainPeriods": obj.get("renewDomainPeriods"),
            "renewGracePeriod": obj.get("renewGracePeriod"),
            "techContacts": ContactRestrictions.from_dict(obj["techContacts"]) if obj.get("techContacts") is not None else None,
            "transferDomainPeriods": obj.get("transferDomainPeriods"),
            "transferFOA": obj.get("transferFOA"),
            "transferGracePeriod": obj.get("transferGracePeriod"),
            "transferRequiresAuthcode": obj.get("transferRequiresAuthcode"),
            "transferSupportsAuthcode": obj.get("transferSupportsAuthcode"),
            "validationCategory": obj.get("validationCategory"),
            "zoneCheck": obj.get("zoneCheck"),
            "featuresAvailable": obj.get("featuresAvailable"),
            "launchPhases": [LaunchPhase.from_dict(_item) for _item in obj["launchPhases"]] if obj.get("launchPhases") is not None else None,
            "registrantChangeApprovalRequired": obj.get("registrantChangeApprovalRequired"),
            "registrantChangeTransferLock": obj.get("registrantChangeTransferLock"),
            "jurisdiction": obj.get("jurisdiction"),
            "termsOfService": obj.get("termsOfService"),
            "privacyPolicy": obj.get("privacyPolicy"),
            "whoisExposure": obj.get("whoisExposure"),
            "gdprCategory": obj.get("gdprCategory"),
            "registrationNotice": obj.get("registrationNotice"),
            "premiumSupport": obj.get("premiumSupport"),
            "restoreIncludesRenew": obj.get("restoreIncludesRenew"),
            "renewalOnTransfer": obj.get("renewalOnTransfer"),
            "allowDesignatedAgent": obj.get("allowDesignatedAgent"),
            "sendWdrpNotifications": obj.get("sendWdrpNotifications"),
            "sendErrpNotifications": obj.get("sendErrpNotifications"),
            "transferLockDays": obj.get("transferLockDays")
        }))
        return _obj


