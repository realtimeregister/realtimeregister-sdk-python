# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

FinancialTransactionOrder = Union[Literal["id", "-id", "date", "-date", "amount", "-amount", "process_id", "-process_id", "process_type", "-process_type", "process_action", "-process_action", "process_identifier", "-process_identifier", "currency", "-currency"], OrderText]
"""How `list_financial_transactions` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "id": "id",
    "-id": "-id",
    "date": "date",
    "-date": "-date",
    "amount": "amount",
    "-amount": "-amount",
    "process_id": "processId",
    "-process_id": "-processId",
    "process_type": "processType",
    "-process_type": "-processType",
    "process_action": "processAction",
    "-process_action": "-processAction",
    "process_identifier": "processIdentifier",
    "-process_identifier": "-processIdentifier",
    "currency": "currency",
    "-currency": "-currency",
}
