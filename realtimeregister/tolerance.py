# coding: utf-8
"""Where an enum is allowed to be lenient.

An enum of this api can gain a value at any time, so an answer carrying one this client
has never heard of must not fail the whole body. Such a value reads as a member made for
it: the value as the api sent it, `is_known` False, and sent back as it came.

The subtlety is *where*. `Enum._missing_` is the hook for **every** lookup, so a fallback
there also took `ContactRole("ADMNI")` at a call site, and a typo in a request went to the
api. So the fallback is scoped: on while this client reads an answer, off everywhere
else. Reading is tolerant, writing is not.
"""
import enum
import threading
from contextlib import contextmanager
from typing import Any, Callable, Dict, Iterator, TypeVar

_state = threading.local()


class OpenEnum(enum.Enum):
    """The base of every enum of this client: a value the api sends that the enum does not
    list reads as a member of its own, keeping the value, instead of failing the answer.

    Such a member is no attribute of the enum and equals no listed member; `is_known` tells
    it apart. Outside an answer an unlisted value is refused as by any enum.
    """

    @classmethod
    def _missing_(cls, value: object) -> Any:
        if not reading_response():
            return None
        try:
            member = cls._member_type_.__new__(cls, value)  # type: ignore[attr-defined, call-overload]
        except (TypeError, ValueError):
            return None
        member._name_ = str(value)
        member._value_ = value
        return member

    @property
    def is_known(self) -> bool:
        """False for a value the api sent that this client does not know yet."""
        return type(self)._value2member_map_.get(self._value_) is self


def reading_response() -> bool:
    """Whether the caller is inside response deserialization."""
    return getattr(_state, "reading", False)


def begin_reading() -> bool:
    """Opens the tolerant scope; returns the previous state to hand back to `end_reading`."""
    previous = getattr(_state, "reading", False)
    _state.reading = True
    return previous


def end_reading(previous: bool) -> None:
    """Closes the tolerant scope, restoring whatever was in force before it."""
    _state.reading = previous


@contextmanager
def tolerant_enums() -> Iterator[None]:
    """Marks response deserialization, where an unknown enum value is tolerated.

    Reentrant, and thread-local: a client deserializing on one thread never makes an
    enum lookup on another thread lenient.
    """
    previous = begin_reading()
    try:
        yield
    finally:
        end_reading(previous)


# A command is strict where code builds it and tolerant where the api answers it. Sent, a
# field it does not have is a typo, and dropping it sends another command;
# answered - a process reports the command that started it - it is a newer api, or a field
# the api adds (a SiteLock account's customer), and refusing it would lose the whole
# process. The same from_dict serves both, so the difference is where it is called from:
# every model the api answers reads its nested models inside `read_answer`, and a command
# read there is an answer. Called by code, outside any answer, it is a command being built.

_T = TypeVar("_T")


def answering() -> bool:
    """Whether the model being read is part of a model the api answers."""
    return getattr(_state, "answering", False)


def read_answer(build: Callable[[], _T]) -> _T:
    """Builds a model the api answers: the models nested in it read as part of an answer.

    Reentrant and thread-local, like the enum scope above, and closed when `build` returns
    or raises, so it never outlives the model it reads.
    """
    previous = getattr(_state, "answering", False)
    _state.answering = True
    try:
        return build()
    finally:
        _state.answering = previous


def _loose(name: str) -> str:
    return name.replace("_", "").replace("-", "").lower()


def sent_fields(model: Any, obj: Dict[str, Any]) -> Dict[str, Any]:
    """The fields of a command built from a dict, by wire name; a field it does not have refused.

    A field is named by its wire name (`autoRenew`, as the api reference and from_json have
    it) or by its python name (`auto_renew`, as the constructor takes it). A key that is
    neither raises ValueError naming it, and the field it was probably meant to be, rather
    than being dropped from the command.
    """
    wire = {name: (field.serialization_alias or field.alias or name) for name, field in model.model_fields.items()}
    names = set(wire.values())
    fields: Dict[str, Any] = {}
    given: Dict[str, str] = {}
    for key, value in obj.items():
        name = key if key in names else wire.get(key)
        if name is None:
            near = [known for known in sorted(names) if _loose(known) == _loose(str(key))]
            hint = " (did you mean %r?)" % near[0] if near else ""
            raise ValueError("%s has no field %r%s; its fields are %s" % (
                model.__name__, key, hint, ", ".join(sorted(names))))
        if name in fields:
            raise ValueError("%s: %r and %r are the same field; give it once" % (
                model.__name__, given[name], key))
        fields[name] = value
        given[name] = key
    return fields
