# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

ProcessFields = Union[Literal["reservation", "transaction", "refund", "command", "id", "user", "customer", "status", "created_date", "updated_date", "started_date", "type", "identifier", "action", "resume_types", "billables", "error", "status_detail", "command_type"], FieldText]
"""What a `fields` selection of `Process` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "reservation": "reservation",
    "transaction": "transaction",
    "refund": "refund",
    "command": "command",
    "id": "id",
    "user": "user",
    "customer": "customer",
    "status": "status",
    "created_date": "createdDate",
    "updated_date": "updatedDate",
    "started_date": "startedDate",
    "type": "type",
    "identifier": "identifier",
    "action": "action",
    "resume_types": "resumeTypes",
    "billables": "billables",
    "error": "error",
    "status_detail": "statusDetail",
    "command_type": "commandType",
}
