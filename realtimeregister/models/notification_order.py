# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

NotificationOrder = Union[Literal["event_type", "-event_type", "notification_type", "-notification_type", "id", "-id", "process", "-process", "fire_date", "-fire_date", "read_date", "-read_date", "acknowledge_date", "-acknowledge_date", "message", "-message", "reason", "-reason", "is_async", "-is_async"], OrderText]
"""How `list_notifications` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "event_type": "eventType",
    "-event_type": "-eventType",
    "notification_type": "notificationType",
    "-notification_type": "-notificationType",
    "id": "id",
    "-id": "-id",
    "process": "process",
    "-process": "-process",
    "fire_date": "fireDate",
    "-fire_date": "-fireDate",
    "read_date": "readDate",
    "-read_date": "-readDate",
    "acknowledge_date": "acknowledgeDate",
    "-acknowledge_date": "-acknowledgeDate",
    "message": "message",
    "-message": "-message",
    "reason": "reason",
    "-reason": "-reason",
    "is_async": "isAsync",
    "-is_async": "-isAsync",
}
