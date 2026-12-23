# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.approval_type import ApprovalType


class RegistryAccountCondition(Filter):
    """A condition of `list_registry_accounts`'s `filter`, made by a handle of RegistryAccountFilter."""

    __slots__ = ()


class RegistryAccountFilter:
    """The fields `list_registry_accounts` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `RegistryAccountFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("RegistryAccountFilter holds field handles; it is not instantiated")

    registry: ClassVar[TextField[RegistryAccountCondition]] = TextField("registry", RegistryAccountCondition)
    """`registry`, a string. The listing can also order by it."""
    name: ClassVar[TextField[RegistryAccountCondition]] = TextField("name", RegistryAccountCondition)
    """`name`, a string. The listing can also order by it."""
    login_name: ClassVar[TextField[RegistryAccountCondition]] = TextField("loginName", RegistryAccountCondition)
    """`loginName`, a string. The listing can also order by it."""
    send_wdrp_notifications: ClassVar[BooleanField[RegistryAccountCondition]] = BooleanField("sendWdrpNotifications", RegistryAccountCondition)
    """`sendWdrpNotifications`, a boolean. The listing can also order by it."""
    send_errp_notifications: ClassVar[BooleanField[RegistryAccountCondition]] = BooleanField("sendErrpNotifications", RegistryAccountCondition)
    """`sendErrpNotifications`, a boolean. The listing can also order by it."""
    show_rdap_reseller: ClassVar[BooleanField[RegistryAccountCondition]] = BooleanField("showRdapReseller", RegistryAccountCondition)
    """`showRdapReseller`, a boolean. The listing can also order by it."""
    iana_id: ClassVar[NumberField[int, RegistryAccountCondition]] = NumberField("ianaId", RegistryAccountCondition)
    """`ianaId`, an integer. The listing can also order by it."""
    registrar_identifier: ClassVar[TextField[RegistryAccountCondition]] = TextField("registrarIdentifier", RegistryAccountCondition)
    """`registrarIdentifier`, a string. The listing can also order by it."""
    registrar_signature: ClassVar[TextField[RegistryAccountCondition]] = TextField("registrarSignature", RegistryAccountCondition)
    """`registrarSignature`, a string. The listing can also order by it."""
    renamed_host_domain: ClassVar[TextField[RegistryAccountCondition]] = TextField("renamedHostDomain", RegistryAccountCondition)
    """`renamedHostDomain`, a string. The listing can also order by it."""
    validation_category: ClassVar[TextField[RegistryAccountCondition]] = TextField("validationCategory", RegistryAccountCondition)
    """`validationCategory`, a string. The listing can also order by it."""
    registrant_change_approval_required: ClassVar[BooleanField[RegistryAccountCondition]] = BooleanField("registrantChangeApprovalRequired", RegistryAccountCondition)
    """`registrantChangeApprovalRequired`, a boolean. The listing can also order by it."""
    registrant_change_transfer_lock: ClassVar[BooleanField[RegistryAccountCondition]] = BooleanField("registrantChangeTransferLock", RegistryAccountCondition)
    """`registrantChangeTransferLock`, a boolean. The listing can also order by it."""
    allow_designated_agent: ClassVar[EnumField[ApprovalType, RegistryAccountCondition]] = EnumField("allowDesignatedAgent", RegistryAccountCondition)
    """`allowDesignatedAgent`, an enum value. The listing can also order by it."""
    owner: ClassVar[TextField[RegistryAccountCondition]] = TextField("owner", RegistryAccountCondition)
    """`owner`, a string. The listing can also order by it."""
    tlds: ClassVar[TextField[RegistryAccountCondition]] = TextField("tlds", RegistryAccountCondition)
    """`tlds`, a list of values, each a string. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""

    @staticmethod
    def field(name: str) -> TextField[RegistryAccountCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, RegistryAccountCondition)
