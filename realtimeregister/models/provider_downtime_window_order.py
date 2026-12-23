# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

from typing import Dict, Literal, Union

from realtimeregister.filters import OrderText

ProviderDowntimeWindowOrder = Union[Literal["id", "-id", "start_date", "-start_date", "end_date", "-end_date", "name", "-name"], OrderText]
"""How `list_provider_downtime_windows` can be ordered: a field it sorts on, as the attribute is named, `-` before it for descending. A value only known as text goes in an `OrderText`, as the api spells it."""

WIRE_VALUES: Dict[str, str] = {
    "id": "id",
    "-id": "-id",
    "start_date": "startDate",
    "-start_date": "-startDate",
    "end_date": "endDate",
    "-end_date": "-endDate",
    "name": "name",
    "-name": "-name",
}
