# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

FinancialTransactionFields = Union[Literal["id", "var_date", "amount", "process_id", "currency", "customer", "process_action", "process_type", "process_identifier", "billables", "charges_per_account"], FieldText]
"""What a `fields` selection of `FinancialTransaction` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "id": "id",
    "var_date": "date",
    "amount": "amount",
    "process_id": "processId",
    "currency": "currency",
    "customer": "customer",
    "process_action": "processAction",
    "process_type": "processType",
    "process_identifier": "processIdentifier",
    "billables": "billables",
    "charges_per_account": "chargesPerAccount",
}
