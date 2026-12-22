"""The conditions a listing's `filter` takes.

A listing filters on any number of conditions,
each one query parameter: `field` for `eq`, `field:operator` otherwise, so
`domainName:not_like=a%&domainName:not_like=b%` is two conditions on the same field. That
is why `filter` takes a sequence of conditions rather than a map, which holds one value per
key.

A condition is made by a field handle, which has one method per operator its type allows:

    from realtimeregister import DomainFilter, DomainStatus

    client.domains.list_domains(filter=[
        DomainFilter.domain_name.not_like("a%"),
        DomainFilter.domain_name.not_like("b%"),
        DomainFilter.status.is_in([DomainStatus.OK, DomainStatus.CLIENT_HOLD]),
        DomainFilter.field("customField").eq("x"),
    ])

Every listing has a generated `<Thing>Filter` holding one typed handle per field, whose
conditions are that listing's `<Thing>Condition` and fit no other listing;
`<Thing>Filter.field(name)` is a text handle for a field name only known as text.
A condition the api cannot carry is refused here, when it is built, so nothing is sent.
"""
from __future__ import annotations

import datetime as _datetime
import enum as _enum
import re
from collections.abc import Iterable
from typing import Any, Dict, Generic, TypeVar

__all__ = [
    "Filter",
    "FieldText",
    "OrderText",
    "TextField",
    "NumberField",
    "TimeField",
    "BooleanField",
    "EnumField",
]

V = TypeVar("V")
N = TypeVar("N", int, float)
E = TypeVar("E")
C = TypeVar("C", bound="Filter")

# the filter parameter's own pattern: a field name of ASCII letters only
_FIELD_NAME = re.compile(r"[a-zA-Z]+")


class Filter:
    """One condition of a listing's `filter`: one query parameter. A listing takes its own
    subclass, the `<Thing>Condition` next to its `<Thing>Filter`.

    `key` is the parameter name (the field, then `:operator` unless the operator is `eq`)
    and `value` the formatted value. Immutable; made by a field handle, never directly.
    """

    __slots__ = ("_key", "_value")
    _key: str
    _value: str

    def __init__(self, key: str, value: str) -> None:
        object.__setattr__(self, "_key", key)
        object.__setattr__(self, "_value", value)

    @property
    def key(self) -> str:
        """The query parameter name: `field`, or `field:operator`."""
        return self._key

    @property
    def value(self) -> str:
        """The query parameter value, formatted."""
        return self._value

    def __setattr__(self, name: str, value: Any) -> None:
        raise AttributeError("a Filter is immutable")

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Filter) and (self._key, self._value) == (other._key, other._value)

    def __hash__(self) -> int:
        return hash((self._key, self._value))

    def __str__(self) -> str:
        return f"{self._key}={self._value}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._key!r}, {self._value!r})"

    @classmethod
    def __get_pydantic_core_schema__(cls, source: Any, handler: Any) -> Any:
        # lets the @validate_call listing methods take `Sequence[<Thing>Condition]` as it is, and
        # refuse another listing's condition
        from pydantic_core import core_schema
        return core_schema.is_instance_schema(cls)


class FieldText(str):
    """A `fields` name only known as text, not one of its literal `<Entity>Fields` values. A plain
    string is refused, so a typo does not reach the api, where it would select nothing."""

    __slots__ = ()

    @classmethod
    def __get_pydantic_core_schema__(cls, source: Any, handler: Any) -> Any:
        from pydantic_core import core_schema
        return core_schema.is_instance_schema(cls)


class OrderText(str):
    """A listing's `order` value only known as text, not one of its literal `<Thing>Order` values:
    `-field` sorts descending. A plain string is refused, so a typo does not reach the api."""

    __slots__ = ()

    @classmethod
    def __get_pydantic_core_schema__(cls, source: Any, handler: Any) -> Any:
        from pydantic_core import core_schema
        return core_schema.is_instance_schema(cls)


def wire_list(values: Any, wire: Dict[str, str], kind: str) -> str:
    """`fields` or `order` as the api spells them, comma separated: each literal value by its
    api spelling, a FieldText or OrderText as it was written."""
    spelled = []
    for value in values:
        if isinstance(value, (FieldText, OrderText)):
            spelled.append(str(value))
        elif value in wire:
            spelled.append(wire[value])
        else:
            raise ValueError(f"{value!r} is no {kind} value; one only known as text, as the api spells it, goes in a FieldText or OrderText")
    return ",".join(spelled)


def _format_time(value: _datetime.datetime) -> str:
    """UTC with a Z, to the second, milliseconds only when there are any.

    An aware value is converted to UTC; a naive one is refused, as it is in a request
    body: it names no point in time, and the client does not guess its zone.
    """
    if value.utcoffset() is None:
        raise ValueError(
            f"a naive datetime ({value.isoformat()}) has no timezone, so it names no point in "
            "time and is not sent: pass an aware one, e.g. datetime.now(timezone.utc), "
            "or give it its zone with .replace(tzinfo=timezone.utc)"
        )
    value = value.astimezone(_datetime.timezone.utc)
    text = value.strftime("%Y-%m-%dT%H:%M:%S")
    millis = value.microsecond // 1000
    return f"{text}.{millis:03d}Z" if millis else f"{text}Z"


def _format(value: Any) -> str:
    if value is None:
        raise ValueError("a filter value cannot be None; use is_null() for a missing value")
    if isinstance(value, _enum.Enum):
        return str(value.value)
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        return value
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, _datetime.datetime):
        return _format_time(value)
    if isinstance(value, _datetime.date):
        return value.isoformat()
    raise TypeError(f"a filter value cannot be a {type(value).__name__}: {value!r}")


class _Field(Generic[C]):
    __slots__ = ("_name", "_make")

    def __init__(self, name: str, condition: type[C]) -> None:
        self._make = condition
        if not isinstance(name, str) or not _FIELD_NAME.fullmatch(name):
            raise ValueError(f"filter field name {name!r} is not ASCII letters only")
        self._name = name

    @property
    def name(self) -> str:
        """The field's name on the wire."""
        return self._name

    def _condition(self, operator: str, value: Any) -> C:
        key = self._name if operator == "eq" else f"{self._name}:{operator}"
        return self._make(key, _format(value))

    def _list(self, operator: str, values: Iterable[Any]) -> C:
        if isinstance(values, (str, bytes)) or not isinstance(values, Iterable):
            raise TypeError(f"{self._name}:{operator} takes a list of values, not {values!r}")
        formatted = [_format(value) for value in values]
        if not formatted:
            raise ValueError(f"{self._name}:{operator} cannot take an empty list of values")
        for text in formatted:
            if "," in text:
                raise ValueError(
                    f"{self._name}:{operator} value {text!r} contains a comma, which the api "
                    "reads as a separator between values"
                )
        return self._make(f"{self._name}:{operator}", ",".join(formatted))

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._name!r})"


class _Equality(_Field[C], Generic[V, C]):
    __slots__ = ()

    def eq(self, value: V) -> C:
        """`field=value`: equal to."""
        return self._condition("eq", value)

    def ne(self, value: V) -> C:
        """`field:ne=value`: not equal to."""
        return self._condition("ne", value)


class _Ordering(_Field[C], Generic[V, C]):
    __slots__ = ()

    def gt(self, value: V) -> C:
        """`field:gt=value`: greater than."""
        return self._condition("gt", value)

    def lt(self, value: V) -> C:
        """`field:lt=value`: less than."""
        return self._condition("lt", value)

    def gte(self, value: V) -> C:
        """`field:gte=value`: greater than or equal to."""
        return self._condition("gte", value)

    def lte(self, value: V) -> C:
        """`field:lte=value`: less than or equal to."""
        return self._condition("lte", value)


class _Membership(_Field[C], Generic[V, C]):
    __slots__ = ()

    def is_in(self, values: Iterable[V]) -> C:
        """`field:in=a,b`: one of the values. Refuses an empty list and a value with a comma."""
        return self._list("in", values)

    def not_in(self, values: Iterable[V]) -> C:
        """`field:not_in=a,b`: none of the values. Refuses an empty list and a value with a comma."""
        return self._list("not_in", values)


class _Pattern(_Field[C]):
    __slots__ = ()

    def like(self, pattern: str) -> C:
        """`field:like=pattern`: matches the pattern (`%` is any run of characters)."""
        return self._condition("like", pattern)

    def not_like(self, pattern: str) -> C:
        """`field:not_like=pattern`: does not match the pattern."""
        return self._condition("not_like", pattern)


class _Nullness(_Field[C]):
    __slots__ = ()

    def is_null(self) -> C:
        """`field:null=true`: has no value."""
        return self._condition("null", True)

    def not_null(self) -> C:
        """`field:not_null=true`: has a value."""
        return self._condition("not_null", True)


class TextField(_Equality[str, C], _Pattern[C], _Ordering[str, C], _Membership[str, C], _Nullness[C]):
    """A text field: eq ne like not_like gt lt gte lte is_in not_in is_null not_null."""

    __slots__ = ()


class NumberField(_Equality[N, C], _Ordering[N, C], _Membership[N, C], _Nullness[C]):
    """A number field: eq ne gt lt gte lte is_in not_in is_null not_null."""

    __slots__ = ()


class TimeField(_Field[C]):
    """A timestamp field: eq gt lt gte lte is_null not_null.

    A value goes out in UTC with a Z, to the second, with milliseconds only when there are
    any; an aware datetime is converted to UTC, a naive one is refused (ValueError).
    """

    __slots__ = ()

    def eq(self, value: _datetime.datetime) -> C:
        """`field=value`: at."""
        return self._condition("eq", value)

    def gt(self, value: _datetime.datetime) -> C:
        """`field:gt=value`: after."""
        return self._condition("gt", value)

    def lt(self, value: _datetime.datetime) -> C:
        """`field:lt=value`: before."""
        return self._condition("lt", value)

    def gte(self, value: _datetime.datetime) -> C:
        """`field:gte=value`: at or after."""
        return self._condition("gte", value)

    def lte(self, value: _datetime.datetime) -> C:
        """`field:lte=value`: at or before."""
        return self._condition("lte", value)

    def is_null(self) -> C:
        """`field:null=true`: has no value."""
        return self._condition("null", True)

    def not_null(self) -> C:
        """`field:not_null=true`: has a value."""
        return self._condition("not_null", True)


class BooleanField(_Equality[bool, C], _Nullness[C]):
    """A boolean field: eq ne is_null not_null."""

    __slots__ = ()


class EnumField(_Equality[E, C], _Pattern[C], _Membership[E, C], _Nullness[C]):
    """An enum field: eq ne like not_like is_in not_in is_null not_null.

    A value goes out as its wire value; `like` and `not_like` take a pattern string.
    """

    __slots__ = ()
