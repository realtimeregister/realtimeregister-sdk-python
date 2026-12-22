"""What a command that starts a process hands back.

The api answers every command that creates a
process with an `X-Process-Id` header, and with 202 instead of 200/201 when it only
accepted the command and a notification follows. Neither is in the body - `DomainResponse`
has no async flag - so a client returning only the deserialized model loses both. The
plain method of every such operation returns a ProcessResponse instead; the
`*_with_http_info` variant stays as it is.

Two commands answer with their status alone (`cancel_process`, `retrieve_dns_zone`):
no body and no `X-Process-Id`, so theirs is a ProcessResponse[None] whose `process_id`
is None and whose `is_async` is True when the api only accepted the command (202).
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Generic, Optional, TypeVar

T = TypeVar("T")

PROCESS_ID_HEADER = "X-Process-Id"
_DIGITS = re.compile(r"[0-9]+")
_INT64_MAX = 2**63 - 1
# ASCII whitespace as WHATWG Infra defines it: tab, LF, FF, CR, space
_ASCII_WHITESPACE = " \t\n\f\r"


@dataclass(frozen=True)
class ProcessResponse(Generic[T]):
    """The outcome of a command that started a process.

    process_id: the `X-Process-Id` the api answered with - what its notifications and
        `processes.get_process(process_id=...)` refer to, and what support asks for.
        None when the response carried no such header, or one that is not a process id.
        One rule in every client of this api: the header name in any case, its first
        value up to a comma, ASCII whitespace trimmed, then ASCII digits only and within
        a signed 64-bit integer - anything else is None, never an exception.
    is_async: True when the api answered 202: it accepted the command and a notification
        follows. False on 200/201 - which does not promise the process has completed:
        a few commands answer 200 while their process still runs.
    result: the deserialized body, None for an operation that answers without one, such
        as createSiteLockSite's 202.
    """

    process_id: int | None
    is_async: bool
    result: T


def process_id_of(headers: Any) -> Optional[int]:
    """Reads `X-Process-Id` off a response's headers by the rule ProcessResponse states.

    The command the header came with already succeeded or failed on its own terms, so an
    unreadable id must not turn that answer into a different exception. `int()` alone
    would also take `1_000`, `-5` and non-ascii digits, none of which is a process id.
    """
    if not headers:
        return None
    wanted = PROCESS_ID_HEADER.lower()
    # urllib3's header container is case-insensitive itself, but a plain dict (a test
    # double, ApiResponse.headers after pydantic copied it) is not. Its items() hands over
    # a repeated header one value at a time, so the first match is the first value
    for name, value in headers.items():
        if str(name).lower() == wanted:
            text = str(value).split(",", 1)[0].strip(_ASCII_WHITESPACE)
            if not _DIGITS.fullmatch(text):
                return None
            number = int(text)
            return number if number <= _INT64_MAX else None
    return None


def process_response(http_resp: Any, result: Any) -> ProcessResponse[Any]:
    """Builds the ProcessResponse of a 2xx answer from the raw response and its body."""
    return ProcessResponse(
        process_id=process_id_of(http_resp.headers),
        is_async=http_resp.status == 202,
        result=result,
    )
