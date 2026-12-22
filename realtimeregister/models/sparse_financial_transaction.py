# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from realtimeregister.models.transaction_billable import TransactionBillable
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python
from realtimeregister import tolerance

class SparseFinancialTransaction(BaseModel):
    """
    A financial transaction

    The shape a `fields` selection answers with: FinancialTransaction with every property optional. Only the guarantee differs - the properties, their types and their documentation are the same. Ask without `fields` to get a full FinancialTransaction and its guarantees back.
    """ # noqa: E501
    id: Optional[StrictInt] = Field(default=None, description="The transaction ID")
    var_date: Optional[datetime] = Field(default=None, description="The date the transaction was executed", validation_alias="date", serialization_alias="date")
    amount: Optional[StrictInt] = Field(default=None, description="The value of the transaction, in cents")
    process_id: Optional[StrictInt] = Field(default=None, description="The process ID", validation_alias="processId", serialization_alias="processId")
    currency: Optional[StrictStr] = Field(default=None, description="The currency of the transaction")
    customer: Optional[StrictStr] = Field(default=None, description="The customer the transaction belongs to")
    process_action: Optional[StrictStr] = Field(default=None, description="The action performed on the entity this process relates to (e.g. \"create\", \"update\", ...), left out when the process is not known, as for top-ups", validation_alias="processAction", serialization_alias="processAction")
    process_type: Optional[StrictStr] = Field(default=None, description="The type of entity this process relates to (e.g. \"domain\", \"contact\", ...), left out when the process is not known, as for top-ups", validation_alias="processType", serialization_alias="processType")
    process_identifier: Optional[StrictStr] = Field(default=None, description="The identifier of entity this process relates to (e.g. the domain name or contact handle), left out when the process is not known, as for top-ups", validation_alias="processIdentifier", serialization_alias="processIdentifier")
    billables: Optional[List[TransactionBillable]] = Field(default=None, description="The products billed in this transaction")
    charges_per_account: Optional[Dict[str, StrictInt]] = Field(default=None, description="Account charges made for this transaction, map of currency and amount in cents", validation_alias="chargesPerAccount", serialization_alias="chargesPerAccount")
    __properties: ClassVar[List[str]] = ["id", "date", "amount", "processId", "currency", "customer", "processAction", "processType", "processIdentifier", "billables", "chargesPerAccount"]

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
        """Create an instance of SparseFinancialTransaction from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in billables (list)
        _items = []
        if self.billables:
            for _item_billables in self.billables:
                _items.append(_item_billables.to_dict() if _item_billables is not None else None)
            _dict['billables'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SparseFinancialTransaction from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        # answered by the api: a command nested in it is read as an answer (tolerance.py)
        _obj = tolerance.read_answer(lambda: cls.model_validate({
            "id": obj.get("id"),
            "date": obj.get("date"),
            "amount": obj.get("amount"),
            "processId": obj.get("processId"),
            "currency": obj.get("currency"),
            "customer": obj.get("customer"),
            "processAction": obj.get("processAction"),
            "processType": obj.get("processType"),
            "processIdentifier": obj.get("processIdentifier"),
            "billables": [TransactionBillable.from_dict(_item) for _item in obj["billables"]] if obj.get("billables") is not None else None,
            "chargesPerAccount": obj.get("chargesPerAccount")
        }))
        return _obj


