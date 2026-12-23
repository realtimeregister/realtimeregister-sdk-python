# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

RegistryAccountOrder = Union[Literal["registry", "-registry", "name", "-name", "login_name", "-login_name", "send_wdrp_notifications", "-send_wdrp_notifications", "send_errp_notifications", "-send_errp_notifications", "show_rdap_reseller", "-show_rdap_reseller", "iana_id", "-iana_id", "registrar_identifier", "-registrar_identifier", "registrar_signature", "-registrar_signature", "renamed_host_domain", "-renamed_host_domain", "validation_category", "-validation_category", "registrant_change_approval_required", "-registrant_change_approval_required", "registrant_change_transfer_lock", "-registrant_change_transfer_lock", "allow_designated_agent", "-allow_designated_agent", "owner", "-owner"], OrderText]
"""How `list_registry_accounts` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "registry": "registry",
    "-registry": "-registry",
    "name": "name",
    "-name": "-name",
    "login_name": "loginName",
    "-login_name": "-loginName",
    "send_wdrp_notifications": "sendWdrpNotifications",
    "-send_wdrp_notifications": "-sendWdrpNotifications",
    "send_errp_notifications": "sendErrpNotifications",
    "-send_errp_notifications": "-sendErrpNotifications",
    "show_rdap_reseller": "showRdapReseller",
    "-show_rdap_reseller": "-showRdapReseller",
    "iana_id": "ianaId",
    "-iana_id": "-ianaId",
    "registrar_identifier": "registrarIdentifier",
    "-registrar_identifier": "-registrarIdentifier",
    "registrar_signature": "registrarSignature",
    "-registrar_signature": "-registrarSignature",
    "renamed_host_domain": "renamedHostDomain",
    "-renamed_host_domain": "-renamedHostDomain",
    "validation_category": "validationCategory",
    "-validation_category": "-validationCategory",
    "registrant_change_approval_required": "registrantChangeApprovalRequired",
    "-registrant_change_approval_required": "-registrantChangeApprovalRequired",
    "registrant_change_transfer_lock": "registrantChangeTransferLock",
    "-registrant_change_transfer_lock": "-registrantChangeTransferLock",
    "allow_designated_agent": "allowDesignatedAgent",
    "-allow_designated_agent": "-allowDesignatedAgent",
    "owner": "owner",
    "-owner": "-owner",
}
