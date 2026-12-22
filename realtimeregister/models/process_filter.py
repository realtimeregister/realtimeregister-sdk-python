# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401
from realtimeregister.models.process_status import ProcessStatus


class ProcessCondition(Filter):
    """A condition of `list_processes`'s `filter`, made by a handle of ProcessFilter."""

    __slots__ = ()


class ProcessFilter:
    """The fields `list_processes` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `ProcessFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("ProcessFilter holds field handles; it is not instantiated")

    status: ClassVar[EnumField[ProcessStatus, ProcessCondition]] = EnumField("status", ProcessCondition)
    """`status`, an enum value. The listing can also order by it."""
    status_detail: ClassVar[TextField[ProcessCondition]] = TextField("statusDetail", ProcessCondition)
    """`statusDetail`, a string. The listing can also order by it."""
    id: ClassVar[NumberField[int, ProcessCondition]] = NumberField("id", ProcessCondition)
    """`id`, an integer. The listing can also order by it."""
    created_date: ClassVar[TimeField[ProcessCondition]] = TimeField("createdDate", ProcessCondition)
    """`createdDate`, a timestamp. The listing can also order by it."""
    updated_date: ClassVar[TimeField[ProcessCondition]] = TimeField("updatedDate", ProcessCondition)
    """`updatedDate`, a timestamp. The listing can also order by it."""
    started_date: ClassVar[TimeField[ProcessCondition]] = TimeField("startedDate", ProcessCondition)
    """`startedDate`, a timestamp. The listing can also order by it."""
    error: ClassVar[TextField[ProcessCondition]] = TextField("error", ProcessCondition)
    """`error`, a string."""
    type: ClassVar[TextField[ProcessCondition]] = TextField("type", ProcessCondition)
    """`type`, a string. The listing can also order by it."""
    action: ClassVar[TextField[ProcessCondition]] = TextField("action", ProcessCondition)
    """`action`, a string. The listing can also order by it."""
    identifier: ClassVar[TextField[ProcessCondition]] = TextField("identifier", ProcessCondition)
    """`identifier`, a string. The listing can also order by it."""
    user_login: ClassVar[TextField[ProcessCondition]] = TextField("userLogin", ProcessCondition)
    """`userLogin`, a string. The listing can also order by it."""
    account_login: ClassVar[TextField[ProcessCondition]] = TextField("accountLogin", ProcessCondition)
    """`accountLogin`, a string. The listing can also order by it."""
    billable_action: ClassVar[TextField[ProcessCondition]] = TextField("billableAction", ProcessCondition)
    """`billableAction`, a string."""
    billable_product: ClassVar[TextField[ProcessCondition]] = TextField("billableProduct", ProcessCondition)
    """`billableProduct`, a string."""
    billable_provider: ClassVar[TextField[ProcessCondition]] = TextField("billableProvider", ProcessCondition)
    """`billableProvider`, a string."""
    billable_quantity: ClassVar[NumberField[int, ProcessCondition]] = NumberField("billableQuantity", ProcessCondition)
    """`billableQuantity`, an integer."""
    refunded: ClassVar[BooleanField[ProcessCondition]] = BooleanField("refunded", ProcessCondition)
    """`refunded`, a boolean. The listing can also order by it."""
    detail_status: ClassVar[EnumField[str, ProcessCondition]] = EnumField("detailStatus", ProcessCondition)
    """`detailStatus`, an enum value. One of `SSL_REQUIRES_ATTENTION`."""

    @staticmethod
    def field(name: str) -> TextField[ProcessCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, ProcessCondition)
