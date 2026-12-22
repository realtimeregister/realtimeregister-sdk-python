# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401


class NotificationCondition(Filter):
    """A condition of `list_notifications`'s `filter`, made by a handle of NotificationFilter."""

    __slots__ = ()


class NotificationFilter:
    """The fields `list_notifications` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `NotificationFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("NotificationFilter holds field handles; it is not instantiated")

    event_type: ClassVar[TextField[NotificationCondition]] = TextField("eventType", NotificationCondition)
    """`eventType`, a string. The listing can also order by it."""
    notification_type: ClassVar[TextField[NotificationCondition]] = TextField("notificationType", NotificationCondition)
    """`notificationType`, a string. The listing can also order by it."""
    id: ClassVar[NumberField[int, NotificationCondition]] = NumberField("id", NotificationCondition)
    """`id`, an integer. The listing can also order by it."""
    process: ClassVar[NumberField[int, NotificationCondition]] = NumberField("process", NotificationCondition)
    """`process`, an integer. The listing can also order by it."""
    fire_date: ClassVar[TimeField[NotificationCondition]] = TimeField("fireDate", NotificationCondition)
    """`fireDate`, a timestamp. The listing can also order by it."""
    read_date: ClassVar[TimeField[NotificationCondition]] = TimeField("readDate", NotificationCondition)
    """`readDate`, a timestamp. The listing can also order by it."""
    acknowledge_date: ClassVar[TimeField[NotificationCondition]] = TimeField("acknowledgeDate", NotificationCondition)
    """`acknowledgeDate`, a timestamp. The listing can also order by it."""
    message: ClassVar[TextField[NotificationCondition]] = TextField("message", NotificationCondition)
    """`message`, a string. The listing can also order by it."""
    reason: ClassVar[TextField[NotificationCondition]] = TextField("reason", NotificationCondition)
    """`reason`, a string. The listing can also order by it."""
    is_async: ClassVar[BooleanField[NotificationCondition]] = BooleanField("isAsync", NotificationCondition)
    """`isAsync`, a boolean. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[NotificationCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, NotificationCondition)
