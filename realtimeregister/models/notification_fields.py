# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

NotificationFields = Union[Literal["id", "fire_date", "read_date", "acknowledge_date", "delivery_date", "message", "reason", "customer", "process", "payload", "event_type", "status_detail", "notification_type", "is_async", "process_identifier", "process_type"], FieldText]
"""What a `fields` selection of `Notification` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "id": "id",
    "fire_date": "fireDate",
    "read_date": "readDate",
    "acknowledge_date": "acknowledgeDate",
    "delivery_date": "deliveryDate",
    "message": "message",
    "reason": "reason",
    "customer": "customer",
    "process": "process",
    "payload": "payload",
    "event_type": "eventType",
    "status_detail": "statusDetail",
    "notification_type": "notificationType",
    "is_async": "isAsync",
    "process_identifier": "processIdentifier",
    "process_type": "processType",
}
