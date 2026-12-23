# coding: utf-8

"""Realtime Register api client, for version 2.18.1 of the api."""

# Offset paging over this api's uniform listings. Every listing answers
# `{pagination: {total, offset, limit}, entities: [...]}` behind the same offset/limit
# parameters, and has a `<operation>_pages` / `<operation>_all` pair on top of this module.

from __future__ import annotations

import copy
import json
import re
import threading
from typing import Any, Callable, Dict, Generic, Iterator, List, Optional, Protocol, TypeVar, Union, cast, get_args, get_origin, runtime_checkable

from pydantic import ValidationError, create_model

from realtimeregister.rest import stream_chunks

@runtime_checkable
class Sink(Protocol):
    """Where an export to a sink writes: anything with a binary `write` - an open file,
    `io.BytesIO`, a socket's `makefile("wb")`."""

    def write(self, data: bytes, /) -> Any: ...


L = TypeVar("L")
E = TypeVar("E")
M = TypeVar("M")


class Page(Generic[L, E]):
    """One page of a listing: the listing's answer, plus its place in the whole.

    `listing` is the answer as the client read it - `DomainsList`, or `SparseDomainsList`
    when the request gave `fields` - and `entities` its records, `Domain` or `SparseDomain`.
    The pagination numbers are lifted off it, and iterating the page iterates its entities.
    """

    def __init__(self, listing: L) -> None:
        self.listing = listing

    @property
    def entities(self) -> List[E]:
        return getattr(self.listing, "entities", None) or []

    @property
    def offset(self) -> Optional[int]:
        return getattr(getattr(self.listing, "pagination", None), "offset", None)

    @property
    def limit(self) -> Optional[int]:
        return getattr(getattr(self.listing, "pagination", None), "limit", None)

    @property
    def total(self) -> Optional[int]:
        return getattr(getattr(self.listing, "pagination", None), "total", None)

    def __iter__(self) -> Iterator[E]:
        return iter(self.entities)

    def __len__(self) -> int:
        return len(self.entities)


def paginate(fetch: Callable[..., Any], **arguments: Any) -> Iterator[Page[Any, Any]]:
    """Yields every page of a listing operation.

    `fetch` is the generated listing method and `arguments` its keyword arguments; the
    caller's `offset` is the starting point and each next call advances by the entities
    received. Only the first page pays for the count: every later request goes out with
    `total=false` (the api then omits it, so later pages read `total` as None), and the
    loop remembers the first page's total for its stop condition. Iteration stops on an
    empty page, on a short page (measured against the response's own `limit`, since the
    server may clamp the requested one), when the remembered `total` says everything
    has been seen, or when the answer carries no page size at all.
    """
    position = arguments.pop("offset", None) or 0
    total: Optional[int] = None
    first = True
    while True:
        call = dict(arguments, offset=position)
        if not first:
            call["total"] = False
        page: Page[Any, Any] = Page(fetch(**call))
        yield page
        if first:
            total = page.total
            first = False
        count = len(page)
        if count == 0 or page.limit is None or count < page.limit:
            return
        position += count
        if total is not None and position >= total:
            return


_SPARSE: Dict[type, type] = {}
# held while a mirror is built: another thread must not see the placeholder a build
# claims before it recurses (below), which is the strict model itself
_SPARSE_LOCK = threading.RLock()


def _sparse_annotation(annotation: Any) -> Any:
    """`annotation` with every model inside it replaced by that model's sparse mirror.

    A trimmed listing is trimmed all the way down: `DomainsList.entities` is
    `List[Domain]`, and it is the *entities* a `fields=` selection cuts. Lifting
    `required` on the listing alone would still refuse the body, so the rewrite follows
    the annotation into `Optional[...]`, `List[...]`, `Dict[...]` and back out.
    """
    if isinstance(annotation, type) and hasattr(annotation, "model_fields"):
        return sparse_mirror(annotation)
    origin = get_origin(annotation)
    if origin is None:
        return annotation
    arguments = tuple(_sparse_annotation(argument) for argument in get_args(annotation))
    if origin is Union:
        return Union[arguments]
    try:
        return origin[arguments]
    except TypeError:
        # a construct that cannot be rebuilt from its parts is left as it is; the worst
        # case is the shape this function exists to relax staying strict
        return annotation


def sparse_mirror(model: type) -> type:
    """A subclass of `model` with every attribute optional (default None), recursively.

    The generated Sparse models lift `required` at their own level and at the listing's
    entities; this lifts it at every level, for a trimmed body that also leaves out a
    nested object's required fields. Being a subclass, the result is still a `model` to
    `isinstance` and to a type checker. Validation and aliases are the base model's own;
    only the `required` constraints are lifted.
    """
    with _SPARSE_LOCK:
        mirror = _SPARSE.get(model)
        if mirror is not None:
            return mirror
        # claimed before recursing: a model that reaches itself through a field would
        # otherwise build its mirror forever
        _SPARSE[model] = model
        overrides: Dict[str, Any] = {}
        for name, field in model.model_fields.items():
            relaxed = _sparse_annotation(field.annotation)
            if not field.is_required() and relaxed is field.annotation:
                continue
            info = copy.deepcopy(field)
            info.annotation = Optional[relaxed] if field.is_required() else relaxed  # type: ignore[assignment]
            if field.is_required():
                info.default = None
            overrides[name] = (info.annotation, info)
        name = model.__name__ if model.__name__.startswith("Sparse") else "Sparse" + model.__name__
        mirror = create_model(name, __base__=model, **overrides)
        _SPARSE[model] = mirror
        return mirror


def read_sparse(model: "type[M]", value: Any) -> M:
    """`value` read as `model`, a generated Sparse model, however deep the trim went.

    The generated model first, with its own converters. Where the body also trimmed a
    nested object below what that model relaxes, its `sparse_mirror` - a subclass, so
    the answer is still a `model`.
    """
    try:
        # every generated model has from_dict; BaseModel itself does not declare it
        return cast(M, model.from_dict(value))  # type: ignore[attr-defined]
    except ValidationError:
        mirror: Any = sparse_mirror(model)
        return cast(M, mirror.model_validate(value))


_WHITESPACE = frozenset(b" \t\r\n")
_QUOTE, _BACKSLASH, _COLON, _COMMA, _OPEN_ARRAY, _CLOSE_ARRAY = b'"\\:,[]'
_OPENERS, _CLOSERS = frozenset(b"{["), frozenset(b"}]")
# where stream_entities is: looking for the `entities` key at the top level, past the key
# and wanting its `:`, past the colon and wanting its `[`, inside the array
_SEEK, _KEY, _VALUE, _ARRAY = range(4)


def stream_entities(response: Any, chunk_size: int = 65536) -> Iterator[Any]:
    """Yields the elements of a response body's top-level `entities` array as they
    arrive, without ever holding the whole body.

    `response` is the raw urllib3 response (unread); the parser is one small byte-level
    state machine: it tracks strings, escapes and depth, takes `entities` only as a key of
    the top-level object - not as text elsewhere, not as a key of a nested object - and
    emits one `json.loads` per complete array element. Scanning bytes is utf-8 safe -
    multibyte sequences never contain the ascii structural characters the machine acts
    on. Each byte is scanned once; only the element in flight is kept.

    The export is complete when the `]` closing `entities` has arrived (or, for a body
    without `entities`, when its top-level object closed). A body that ends before that
    raises `json.JSONDecodeError`, the error of any answer that does not decode, after the
    elements that did arrive: an http layer can see a clean end on a body cut short. The
    connection is released when the stream ends.
    """
    buffer = b""
    position = 0  # the next byte of buffer to scan
    depth = 0  # how deep the scan is, from the top of the document
    in_string = escaped = False
    start = -1  # where the string being read (before the array) or the element began
    state = _SEEK
    # Whether the scan reached the end of the array, or of a body without one. A consumer
    # that `break`s out of the loop leaves this False, and the teardown below has to treat
    # the two cases differently.
    exhausted = False
    try:
        for chunk in stream_chunks(response, chunk_size):
            buffer += chunk
            while position < len(buffer):
                byte = buffer[position]
                position += 1
                if in_string:
                    if escaped:
                        escaped = False
                    elif byte == _BACKSLASH:
                        escaped = True
                    elif byte == _QUOTE:
                        in_string = False
                        if state == _SEEK and depth == 1 and buffer[start + 1:position - 1] == b"entities":
                            state = _KEY
                    continue
                if byte in _WHITESPACE:
                    continue
                if state == _KEY:
                    state = _VALUE if byte == _COLON else _SEEK
                    if state == _VALUE:
                        continue
                elif state == _VALUE:
                    state = _SEEK
                    if byte == _OPEN_ARRAY:
                        state, depth, start = _ARRAY, depth + 1, -1
                        continue
                elif state == _ARRAY and depth == 2:
                    # between the array's own elements
                    if byte == _COMMA or byte == _CLOSE_ARRAY:
                        if start >= 0:
                            # a bare scalar element (number, true, null, a string)
                            yield json.loads(buffer[start:position - 1])
                            start = -1
                        if byte == _CLOSE_ARRAY:
                            exhausted = True
                            return
                        continue
                    if start < 0:
                        start = position - 1
                if byte == _QUOTE:
                    in_string = True
                    if state != _ARRAY:
                        start = position - 1
                elif byte in _OPENERS:
                    depth += 1
                elif byte in _CLOSERS:
                    depth -= 1
                    if state == _ARRAY and depth == 2:
                        yield json.loads(buffer[start:position])
                        start = -1
                    elif depth == 0:
                        # the top-level object closed without an `entities` array
                        exhausted = True
                        return
            # keep only what is still needed: the element in flight, or the string a key
            # may be; never re-scan it - the machine has consumed every byte once
            keep = start if start >= 0 and (state == _ARRAY or in_string) else position
            buffer = buffer[keep:]
            position -= keep
            start = start - keep if start >= keep else -1
        raise json.JSONDecodeError(
            "the export ended before its entities array closed: the answer is incomplete",
            buffer.decode("utf-8", "replace"), len(buffer))
    finally:
        if exhausted:
            # the body is already consumed, so draining costs nothing and returns the
            # connection to the pool for reuse
            try:
                response.drain_conn()
            except Exception:  # noqa: BLE001 - draining is best-effort connection hygiene
                pass
            response.release_conn()
        else:
            # Abandoned - the consumer broke out of the loop, or the body came short.
            # `drain_conn()` here would read the *rest of the export* before letting go, so
            # breaking early on a large one silently downloads all of it. Drop the
            # connection instead: one socket is cheaper than the download the caller declined.
            response.close()


# the bytes the end of a json document turns on; everything between them is skipped
_STRUCTURE = re.compile(rb'["\\{}\[\]]')


def _copy_export(response: Any, sink: Sink, chunk_size: int) -> int:
    """Writes the body of an unread export answer into `sink` as it arrives and returns
    the number of bytes written.

    The bytes are followed only far enough to tell whether the document ended: the value
    it opened closed. A body that ends before that raises `json.JSONDecodeError`, the
    error `stream_entities` raises for a cut export, after the bytes that did arrive were
    written: an http layer can see a clean end on a body cut short.
    """
    written = depth = 0
    opened = quoted = False
    escaped_at = -1  # where in the chunk a backslash in a string left the escaped byte
    for chunk in stream_chunks(response, chunk_size):
        sink.write(chunk)
        written += len(chunk)
        for match in _STRUCTURE.finditer(chunk):
            at = match.start()
            if at == escaped_at:
                continue
            byte = chunk[at]
            if quoted:
                if byte == _BACKSLASH:
                    escaped_at = at + 1
                elif byte == _QUOTE:
                    quoted = False
            elif byte == _QUOTE:
                quoted = True
            elif byte in _OPENERS:
                depth, opened = depth + 1, True
            elif byte in _CLOSERS:
                depth -= 1
        # an escape whose byte is the first of the next chunk
        escaped_at = 0 if escaped_at == len(chunk) else -1
    if not opened or depth != 0 or quoted:
        raise json.JSONDecodeError(
            "the export ended before the json it opened was closed: the answer is incomplete",
            "", written)
    return written
