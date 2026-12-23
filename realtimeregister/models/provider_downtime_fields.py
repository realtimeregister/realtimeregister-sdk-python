# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import FieldText

ProviderDowntimeFields = Union[Literal["id", "provider", "start_date", "end_date", "reason"], FieldText]
"""What a `fields` selection of `ProviderDowntime` can name, as its attributes are named. A name only known as text goes in a `FieldText`, as the api spells it."""

WIRE_NAMES: Dict[str, str] = {
    "id": "id",
    "provider": "provider",
    "start_date": "startDate",
    "end_date": "endDate",
    "reason": "reason",
}
