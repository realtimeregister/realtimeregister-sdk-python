# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.price import Price
from realtimeregister.models.price_change import PriceChange
from realtimeregister.models.promo import Promo
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class PriceList(BaseModel):
    """
    A topical list of prices for all products applicable for the customer
    """ # noqa: E501
    prices: List[Price] = Field(description="A list of prices")
    price_changes: Optional[List[PriceChange]] = Field(default=None, description="A list of price changes", validation_alias="priceChanges", serialization_alias="priceChanges")
    promos: Optional[List[Promo]] = Field(default=None, description="A list of promos")
    __properties: ClassVar[List[str]] = ["prices", "priceChanges", "promos"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


    def to_str(self) -> str:
        """Returns the string representation of the model using alias"""
        return pprint.pformat(self.model_dump(by_alias=True))

    def to_json(self) -> str:
        """Returns the JSON representation of the model using alias"""
        return json.dumps(to_jsonable_python(self.to_dict()))

    @classmethod
    def from_json(cls, json_str: str) -> Optional[Self]:
        """Create an instance of PriceList from a JSON string"""
        return cls.from_dict(json.loads(json_str))

    def to_dict(self) -> Dict[str, Any]:
        """Return the dictionary representation of the model using alias.

        This has the following differences from calling pydantic's
        `self.model_dump(by_alias=True)`:

        * `None` is only added to the output dict for nullable fields that
          were set at model initialization. Other fields with value `None`
          are ignored.
        """
        excluded_fields: Set[str] = set([
        ])

        _dict = self.model_dump(
            by_alias=True,
            exclude=excluded_fields,
            exclude_none=True,
        )
        # override the default output from pydantic by calling `to_dict()` of each item in prices (list)
        _items = []
        if self.prices:
            for _item_prices in self.prices:
                _items.append(_item_prices.to_dict() if _item_prices is not None else None)
            _dict['prices'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in price_changes (list)
        _items = []
        if self.price_changes:
            for _item_price_changes in self.price_changes:
                _items.append(_item_price_changes.to_dict() if _item_price_changes is not None else None)
            _dict['priceChanges'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in promos (list)
        _items = []
        if self.promos:
            for _item_promos in self.promos:
                _items.append(_item_promos.to_dict() if _item_promos is not None else None)
            _dict['promos'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of PriceList from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "prices": [Price.from_dict(_item) for _item in obj["prices"]] if obj.get("prices") is not None else None,
            "priceChanges": [PriceChange.from_dict(_item) for _item in obj["priceChanges"]] if obj.get("priceChanges") is not None else None,
            "promos": [Promo.from_dict(_item) for _item in obj["promos"]] if obj.get("promos") is not None else None
        }))
        return _obj


