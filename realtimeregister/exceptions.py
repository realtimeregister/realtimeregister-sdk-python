"""Realtime Register api client, for version 2.18.1 of the api."""


from __future__ import annotations

import json
from typing import TYPE_CHECKING, Any, Dict, NoReturn, Optional, Tuple, Type
from typing_extensions import Self

from realtimeregister.process_response import process_id_of

class ApiValueError(ValueError):
    """A value this client cannot send or read: a call it refuses before anything goes out
    (no customer configured, a request it cannot build) or an answer it cannot decode."""

    def __init__(self, msg, path_to_item=None) -> None:
        self.path_to_item = path_to_item
        full_msg = msg
        if path_to_item:
            full_msg = "{0} at {1}".format(msg, render_path(path_to_item))
        super().__init__(full_msg)


class ApiError(Exception):
    """A call to the api that failed: the base of every error a call raises.

    The api answered with an error status - then `status`, `headers` and `body` hold its
    answer, `data` the error body read as a model (the subclass for its `type` types it),
    and `process_id` the `X-Process-Id` of the call - or it did not answer at all, which
    raises the subclass `TransportError`.
    """

    def __init__(
        self,
        status: Optional[int] = None,
        reason: Optional[str] = None,
        http_resp=None,
        *,
        body: Optional[str] = None,
        data: Optional[Any] = None,
    ) -> None:
        self.status = status
        self.reason = reason
        self.body = body
        self.data = data
        self.headers = None
        # The X-Process-Id of the failed call, None when the response carried none. Read
        # on every error status: whether a failure has one depends on how far into the
        # api the request got before it failed - after the process was created, or
        # before (authentication) - not on the status the spec declares the header for.
        # It is what support asks for, and what get_process looks up.
        self.process_id: Optional[int] = None

        if http_resp:
            if self.status is None:
                self.status = http_resp.status
            if self.reason is None:
                self.reason = http_resp.reason
            if self.body is None:
                try:
                    self.body = http_resp.data.decode('utf-8')
                except Exception:
                    pass
            self.headers = http_resp.headers
            self.process_id = process_id_of(http_resp.headers)
        super().__init__(self.status, self.reason)

    @classmethod
    def from_response(
        cls,
        *,
        http_resp,
        body: Optional[str],
        data: Optional[Any],
    ) -> NoReturn:
        # The api discriminates its errors by the body's `type`, on any status - also one
        # the operation does not declare (a registry that is down answers a command 503
        # ProviderUnavailable). So the body is read as an SrsError whatever the status, and
        # a type this client knows raises as its own exception (ObjectExistsError, every
        # one an ApiError with the typed model on `.data`), so the caller writes
        # `except ObjectExistsError` instead of testing `isinstance(error.data, ...)`. A
        # type it does not know yet raises the status error below, with the base
        # SrsError (`type`, `message`) on `.data`. A body that is no SrsError keeps what
        # the declared status made of it. A typed error is the status error too: a 404
        # ObjectDoesNotExist is caught by `except ObjectDoesNotExistError` and by
        # `except NotFoundError` alike. The spec ties no type to one status (every 4xx
        # body is any SrsError), so the pair is made when it arrives (_typed_on_status).
        error = _srs_error(http_resp, body)
        # A 429 is the api's concurrency limit, and the status alone says so: whatever the
        # method, and whatever body a proxy in between put on it.
        if http_resp.status == 429:
            raise TooManyRequestsError(http_resp=http_resp, body=body,
                                       data=error if error is not None else data)
        by_status = _STATUS_ERRORS.get(http_resp.status)
        if by_status is None and 500 <= http_resp.status <= 599:
            by_status = ServerError
        if error is not None:
            data = error
            typed = _DISCRIMINATED_EXCEPTIONS.get(type(error).__name__)
            if typed is not None:
                if by_status is not None:
                    typed = _typed_on_status(typed, by_status)
                raise typed(http_resp=http_resp, body=body, data=error)
        raise (by_status or ApiError)(http_resp=http_resp, body=body, data=data)

    def __str__(self) -> str:
        """The api's own words first: `ObjectExists: Domain example.com already exists
        (HTTP 400, process 123)`. Without an error body, the status and the start of
        whatever body came."""
        kind = getattr(self.data, "type", None)
        message = getattr(self.data, "message", None)
        if kind or message:
            text = ": ".join(part for part in (kind, message) if part)
        elif self.reason and self.status is None:
            text = self.reason
        elif self.body:
            text = self.body if len(self.body) <= 200 else self.body[:200] + "..."
        else:
            text = self.reason or "no body"
        where = []
        if self.status is not None:
            where.append(f"HTTP {self.status}")
        if self.process_id is not None:
            where.append(f"process {self.process_id}")
        return f"{text} ({', '.join(where)})" if where else text


class TransportError(ApiError):
    """The api gave no answer: the connection was refused or lost, the name did not
    resolve, TLS failed, or a deadline ran out. `status` is None, and the error of the
    http stack is the `__cause__`.

    A command whose answer was lost may still have run: it is never sent again by the
    client, and whether it ran is for `list_processes` to say.
    """


class BadRequestError(ApiError):
    """HTTP 400: also the error its body's `type` raises (ValidationApiError, ...), so
    catching it catches every bad request."""


class UnauthorizedError(ApiError):
    """HTTP 401: the api key was refused."""


class ForbiddenError(ApiError):
    """HTTP 403: the api key may not do this."""


class NotFoundError(ApiError):
    """HTTP 404: also the error its body's `type` raises (ObjectDoesNotExistError, ...), so
    catching it catches every not-found."""


class ConflictError(ApiError):
    """HTTP 409: also the error its body's `type` raises."""


class UnprocessableEntityError(ApiError):
    """HTTP 422: also the error its body's `type` raises."""


class ServerError(ApiError):
    """HTTP 5xx: also the error its body's `type` raises (ProviderUnavailableError, ...),
    so catching it catches every server failure."""


class TooManyRequestsError(ApiError):
    """HTTP 429: the command was not run, because the customer's concurrent command limit
    was reached - as many of its commands were already running as the limit allows, and
    the queue that waits for one of them to finish was full too.

    Nothing was done (``process_id`` is None: no process was created), so it is safe to
    send the same call again once a running command finishes. The api sends no body and no
    ``Retry-After`` with it, and the client does not resend on its own; ``status``,
    ``headers`` and ``body`` are there as on any ApiError."""


_STATUS_ERRORS: Dict[int, Type[ApiError]] = {
    400: BadRequestError,
    401: UnauthorizedError,
    403: ForbiddenError,
    404: NotFoundError,
    409: ConflictError,
    422: UnprocessableEntityError,
}


# One exception per type of the api's errors, raised by ApiError.from_response above when
# the error body is that type. Named the way python names exceptions: the api type without
# its own trailing Exception/Error, plus `Error` (ObjectExistsError); `ValidationApiError`
# keeps the infix, because pydantic's ValidationError is what this package raises for a bad
# argument (prepare_spec.py, PLATFORM_NAMES). Every one subclasses ApiError and types
# `.data` as its model. The models are imported for the
# type checker only: the models package imports this module.
if TYPE_CHECKING:
    from realtimeregister.models.authcode_invalid_details import AuthcodeInvalidDetails
    from realtimeregister.models.billable_acknowledgment_needed_details import BillableAcknowledgmentNeededDetails
    from realtimeregister.models.constraint_violation_details import ConstraintViolationDetails
    from realtimeregister.models.contact_update_validation_details import ContactUpdateValidationDetails
    from realtimeregister.models.deposit_too_small_details import DepositTooSmallDetails
    from realtimeregister.models.dns_configuration_details import DnsConfigurationDetails
    from realtimeregister.models.insufficient_credit_details import InsufficientCreditDetails
    from realtimeregister.models.internal_srs_details import InternalSRSDetails
    from realtimeregister.models.invalid_csr_details import InvalidCSRDetails
    from realtimeregister.models.invalid_message import InvalidMessage
    from realtimeregister.models.no_contract_details import NoContractDetails
    from realtimeregister.models.object_does_not_exist import ObjectDoesNotExist
    from realtimeregister.models.object_exists import ObjectExists
    from realtimeregister.models.object_status_prohibits_operation import ObjectStatusProhibitsOperation
    from realtimeregister.models.process_details import ProcessDetails
    from realtimeregister.models.process_status_prohibits_resume import ProcessStatusProhibitsResume
    from realtimeregister.models.provider_connection_details import ProviderConnectionDetails
    from realtimeregister.models.provider_unavailable import ProviderUnavailable
    from realtimeregister.models.unrecognized_property_details import UnrecognizedPropertyDetails
    from realtimeregister.models.unsupported_tld import UnsupportedTld
    from realtimeregister.models.validation_details import ValidationDetails


class AuthcodeInvalidError(ApiError):
    """The api's `AuthcodeInvalidError` error, its body on `.data`."""

    data: AuthcodeInvalidDetails


class BillableAcknowledgmentNeededError(ApiError):
    """The api's `BillableAcknowledgmentNeededException` error, its body on `.data`."""

    data: BillableAcknowledgmentNeededDetails


class ConstraintViolationError(ApiError):
    """The api's `ConstraintViolationException` error, its body on `.data`."""

    data: ConstraintViolationDetails


class ContactUpdateValidationError(ApiError):
    """The api's `ContactUpdateValidationError` error, its body on `.data`."""

    data: ContactUpdateValidationDetails


class DepositTooSmallError(ApiError):
    """The api's `DepositTooSmallException` error, its body on `.data`."""

    data: DepositTooSmallDetails


class DnsConfigurationError(ApiError):
    """The api's `DnsConfigurationException` error, its body on `.data`."""

    data: DnsConfigurationDetails


class InsufficientCreditError(ApiError):
    """The api's `InsufficientCreditException` error, its body on `.data`."""

    data: InsufficientCreditDetails


class InternalSRSError(ApiError):
    """The api's `InternalSRSError` error, its body on `.data`."""

    data: InternalSRSDetails


class InvalidCSRError(ApiError):
    """The api's `InvalidCSRException` error, its body on `.data`."""

    data: InvalidCSRDetails


class InvalidMessageError(ApiError):
    """The api's `InvalidMessage` error, its body on `.data`."""

    data: InvalidMessage


class NoContractError(ApiError):
    """The api's `NoContractException` error, its body on `.data`."""

    data: NoContractDetails


class ObjectDoesNotExistError(ApiError):
    """The api's `ObjectDoesNotExist` error, its body on `.data`."""

    data: ObjectDoesNotExist


class ObjectExistsError(ApiError):
    """The api's `ObjectExists` error, its body on `.data`."""

    data: ObjectExists


class ObjectStatusProhibitsOperationError(ApiError):
    """The api's `ObjectStatusProhibitsOperation` error, its body on `.data`."""

    data: ObjectStatusProhibitsOperation


class ProcessError(ApiError):
    """The api's `ProcessError` error, its body on `.data`."""

    data: ProcessDetails


class ProcessStatusProhibitsResumeError(ApiError):
    """The api's `ProcessStatusProhibitsResume` error, its body on `.data`."""

    data: ProcessStatusProhibitsResume


class ProviderConnectionError(ApiError):
    """The api's `ProviderConnectionError` error, its body on `.data`."""

    data: ProviderConnectionDetails


class ProviderUnavailableError(ApiError):
    """The api's `ProviderUnavailable` error, its body on `.data`."""

    data: ProviderUnavailable


class UnrecognizedPropertyError(ApiError):
    """The api's `UnrecognizedPropertyException` error, its body on `.data`."""

    data: UnrecognizedPropertyDetails


class UnsupportedTldError(ApiError):
    """The api's `UnsupportedTld` error, its body on `.data`."""

    data: UnsupportedTld


class ValidationApiError(ApiError):
    """The api's `ValidationError` error, its body on `.data`."""

    data: ValidationDetails


# keyed by the model's class name, which SrsError.from_dict picked by the body's `type`
_DISCRIMINATED_EXCEPTIONS: Dict[str, Type[ApiError]] = {
    "AuthcodeInvalidDetails": AuthcodeInvalidError,
    "BillableAcknowledgmentNeededDetails": BillableAcknowledgmentNeededError,
    "ConstraintViolationDetails": ConstraintViolationError,
    "ContactUpdateValidationDetails": ContactUpdateValidationError,
    "DepositTooSmallDetails": DepositTooSmallError,
    "DnsConfigurationDetails": DnsConfigurationError,
    "InsufficientCreditDetails": InsufficientCreditError,
    "InternalSRSDetails": InternalSRSError,
    "InvalidCSRDetails": InvalidCSRError,
    "InvalidMessage": InvalidMessageError,
    "NoContractDetails": NoContractError,
    "ObjectDoesNotExist": ObjectDoesNotExistError,
    "ObjectExists": ObjectExistsError,
    "ObjectStatusProhibitsOperation": ObjectStatusProhibitsOperationError,
    "ProcessDetails": ProcessError,
    "ProcessStatusProhibitsResume": ProcessStatusProhibitsResumeError,
    "ProviderConnectionDetails": ProviderConnectionError,
    "ProviderUnavailable": ProviderUnavailableError,
    "UnrecognizedPropertyDetails": UnrecognizedPropertyError,
    "UnsupportedTld": UnsupportedTldError,
    "ValidationDetails": ValidationApiError,
}


_TYPED_ON_STATUS: Dict[Tuple[Type[ApiError], Type[ApiError]], Type[ApiError]] = {}


def _typed_on_status(typed: Type[ApiError], by_status: Type[ApiError]) -> Type[ApiError]:
    """The error for a typed body on a status that has a class of its own: a subclass of
    both, named as the typed one (its repr and traceback read `ObjectDoesNotExistError`),
    made once per pair."""
    combined = _TYPED_ON_STATUS.get((typed, by_status))
    if combined is None:
        def __reduce__(self: ApiError) -> Any:
            # pickle finds a class by its name, and this name is the typed error's own
            return (_unpickle_typed_on_status, (typed, by_status, self.args), self.__dict__)

        combined = type(typed.__name__, (typed, by_status), {
            "__module__": typed.__module__,
            "__qualname__": typed.__qualname__,
            "__doc__": typed.__doc__,
            "__reduce__": __reduce__,
        })
        _TYPED_ON_STATUS[(typed, by_status)] = combined
    return combined


def _unpickle_typed_on_status(
    typed: Type[ApiError], by_status: Type[ApiError], args: Tuple[Any, ...]
) -> ApiError:
    return _typed_on_status(typed, by_status)(*args)


def _srs_error(http_resp, body: Optional[str]) -> Optional[Any]:
    """The error body read as an SrsError - the subtype its `type` names, the base SrsError
    for a type this client does not know - or None when it is empty, no json, or no
    SrsError."""
    text = body
    if text is None and http_resp is not None:
        try:
            text = http_resp.data.decode("utf-8")
        except Exception:
            return None
    if not text:
        return None
    try:
        parsed = json.loads(text)
    except ValueError:
        return None
    if not isinstance(parsed, dict) or not isinstance(parsed.get("type"), str):
        return None
    # imported here: the models package imports this module
    from realtimeregister import tolerance
    from realtimeregister.models.srs_error import SrsError
    with tolerance.tolerant_enums():
        try:
            return SrsError.from_dict(parsed)
        except ValueError:  # pydantic's ValidationError is one
            pass
        try:
            # a known type whose own fields do not read still has the base's type and message
            return SrsError.model_validate(
                {"type": parsed["type"], "message": parsed.get("message")})
        except ValueError:
            return None


def render_path(path_to_item):
    """Returns a string representation of a path"""
    result = ""
    for pth in path_to_item:
        if isinstance(pth, int):
            result += "[{0}]".format(pth)
        else:
            result += "['{0}']".format(pth)
    return result
