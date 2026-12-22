# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

ProcessOrder = Union[Literal["status", "-status", "status_detail", "-status_detail", "id", "-id", "created_date", "-created_date", "updated_date", "-updated_date", "started_date", "-started_date", "type", "-type", "action", "-action", "identifier", "-identifier", "user_login", "-user_login", "account_login", "-account_login", "refunded", "-refunded"], OrderText]
"""How `list_processes` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "status": "status",
    "-status": "-status",
    "status_detail": "statusDetail",
    "-status_detail": "-statusDetail",
    "id": "id",
    "-id": "-id",
    "created_date": "createdDate",
    "-created_date": "-createdDate",
    "updated_date": "updatedDate",
    "-updated_date": "-updatedDate",
    "started_date": "startedDate",
    "-started_date": "-startedDate",
    "type": "type",
    "-type": "-type",
    "action": "action",
    "-action": "-action",
    "identifier": "identifier",
    "-identifier": "-identifier",
    "user_login": "userLogin",
    "-user_login": "-userLogin",
    "account_login": "accountLogin",
    "-account_login": "-accountLogin",
    "refunded": "refunded",
    "-refunded": "-refunded",
}
