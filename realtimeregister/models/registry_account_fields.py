# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

RegistryAccountFields = Union[Literal["name", "login_name", "send_wdrp_notifications", "send_errp_notifications", "show_rdap_reseller", "tlds", "iana_id", "registrar_identifier", "registrar_signature", "renamed_host_domain", "validation_category", "registrant_change_approval_required", "registrant_change_transfer_lock", "allow_designated_agent", "owner", "registry"], FieldText]
"""What a `fields` selection of `RegistryAccount` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "name": "name",
    "login_name": "loginName",
    "send_wdrp_notifications": "sendWdrpNotifications",
    "send_errp_notifications": "sendErrpNotifications",
    "show_rdap_reseller": "showRdapReseller",
    "tlds": "tlds",
    "iana_id": "ianaId",
    "registrar_identifier": "registrarIdentifier",
    "registrar_signature": "registrarSignature",
    "renamed_host_domain": "renamedHostDomain",
    "validation_category": "validationCategory",
    "registrant_change_approval_required": "registrantChangeApprovalRequired",
    "registrant_change_transfer_lock": "registrantChangeTransferLock",
    "allow_designated_agent": "allowDesignatedAgent",
    "owner": "owner",
    "registry": "registry",
}
