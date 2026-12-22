# coding: utf-8

"""Realtime Register api client, for version 2.18.0 of the api."""


from __future__ import annotations

from typing import ClassVar

from realtimeregister.filters import BooleanField, EnumField, Filter, NumberField, TextField, TimeField  # noqa: F401


class FinancialTransactionCondition(Filter):
    """A condition of `list_financial_transactions`'s `filter`, made by a handle of FinancialTransactionFilter."""

    __slots__ = ()


class FinancialTransactionFilter:
    """The fields `list_financial_transactions` filters on, one field handle per field.

    Each handle makes the conditions the listing's `filter` takes, with a method per
    operator the field's type allows; conditions on the same field may repeat. A field
    name only known as text goes through `FinancialTransactionFilter.field(name)`.
    """

    __slots__ = ()

    def __init__(self) -> None:
        raise TypeError("FinancialTransactionFilter holds field handles; it is not instantiated")

    id: ClassVar[NumberField[int, FinancialTransactionCondition]] = NumberField("id", FinancialTransactionCondition)
    """`id`, an integer. The listing can also order by it."""
    var_date: ClassVar[TimeField[FinancialTransactionCondition]] = TimeField("date", FinancialTransactionCondition)
    """`date`, a timestamp. The listing can also order by it."""
    amount: ClassVar[NumberField[int, FinancialTransactionCondition]] = NumberField("amount", FinancialTransactionCondition)
    """`amount`, an integer. The listing can also order by it."""
    process_id: ClassVar[NumberField[int, FinancialTransactionCondition]] = NumberField("processId", FinancialTransactionCondition)
    """`processId`, an integer. The listing can also order by it."""
    process_type: ClassVar[TextField[FinancialTransactionCondition]] = TextField("processType", FinancialTransactionCondition)
    """`processType`, a string. The listing can also order by it."""
    process_action: ClassVar[TextField[FinancialTransactionCondition]] = TextField("processAction", FinancialTransactionCondition)
    """`processAction`, a string. The listing can also order by it."""
    process_identifier: ClassVar[TextField[FinancialTransactionCondition]] = TextField("processIdentifier", FinancialTransactionCondition)
    """`processIdentifier`, a string. The listing can also order by it."""
    billable_amount: ClassVar[NumberField[int, FinancialTransactionCondition]] = NumberField("billableAmount", FinancialTransactionCondition)
    """`billableAmount`, a list of values, each an integer. A condition on a list matches an entity when any of its values matches; `ne` and `not_in` match when none does."""
    billable_product: ClassVar[TextField[FinancialTransactionCondition]] = TextField("billableProduct", FinancialTransactionCondition)
    """`billableProduct`, a string."""
    billable_action: ClassVar[TextField[FinancialTransactionCondition]] = TextField("billableAction", FinancialTransactionCondition)
    """`billableAction`, a string."""
    billable_provider_name: ClassVar[TextField[FinancialTransactionCondition]] = TextField("billableProviderName", FinancialTransactionCondition)
    """`billableProviderName`, a string."""
    currency: ClassVar[TextField[FinancialTransactionCondition]] = TextField("currency", FinancialTransactionCondition)
    """`currency`, a string. The listing can also order by it."""

    @staticmethod
    def field(name: str) -> TextField[FinancialTransactionCondition]:
        """A text handle for a field name only known as text. Besides strings, its methods take
        numbers, booleans, dates and enum values, and format them the way the typed handles do.
        Refuses a name the filter parameter cannot carry (ASCII letters only). Its conditions
        still fit this listing alone."""
        return TextField(name, FinancialTransactionCondition)
