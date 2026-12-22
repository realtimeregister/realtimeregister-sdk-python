"""Realtime Register api client, for version 2.18.0 of the api."""



import datetime
from enum import Enum
import decimal
import json
import logging
import mimetypes
import os
import re
import tempfile
import uuid

from urllib.parse import quote
from typing import Any, Tuple, Optional, List, Dict, Union
from pydantic import SecretStr, TypeAdapter, ValidationError
from urllib3.util.retry import Retry

from realtimeregister.configuration import Configuration
from realtimeregister.api_response import ApiResponse, T as ApiResponseT
import realtimeregister.models
from realtimeregister import rest
from realtimeregister import tolerance
from realtimeregister import binary
from realtimeregister.pagination import sparse_mirror
from realtimeregister.caching import InMemoryCache
from realtimeregister.exceptions import ApiError, ApiValueError

RequestSerialized = Tuple[str, str, Dict[str, str], Optional[str], List[str]]


# This api trims responses on request (`fields=` selections, exports), so a
# 2xx body missing schema-required fields is a partial response the caller asked for, not
# corruption. The strict pydantic models refuse such a body outright; response_deserialize
# below catches that one case - every validation error a missing field, nothing else
# wrong - and reads the body as the model's sparse mirror instead (`_sparse`). Only for a
# request that asked for a trim (see `trim_requested`): the same body answering a request
# that asked for nothing is a server dropping required fields, and fails validation like
# any other malformed answer.


def trim_requested(query: Dict[str, Any]) -> bool:
    """Whether an operation's query arguments ask the api to trim its answer.

    `query` is the operation's query parameters by wire name, as the caller passed them:
    a `fields` selection and `export=true` are the two ways this api leaves out fields the
    schema calls required (`total=false` leaves out only the total, which is optional). Decided from the arguments, not from the
    shape of the validation failure: that decision made every 2xx body missing required
    fields a "requested trim", so a malformed answer to a plain call came back as an
    all-None model.
    """
    return query.get("fields") is not None or query.get("export") is True


def _model_class(name: Optional[str]) -> Any:
    """The generated model a response type name stands for, or None."""
    if not name:
        return None
    return getattr(realtimeregister.models, name, None)


_logger = logging.getLogger("realtimeregister")


_CONTROL_NAMES = {"\r": "a carriage return", "\n": "a line feed", "\t": "a tab", "\0": "a NUL"}


def _first_control(value: str) -> int:
    """The index of the first control character (U+0000-U+001F, U+007F) in value, or -1."""
    for index, char in enumerate(value):
        if char < " " or char == "\x7f":
            return index
    return -1


def _describe_control(value: str, at: int) -> str:
    """The control character at `at`, named - never the value around it."""
    char = value[at]
    name = _CONTROL_NAMES.get(char)
    code = f"U+{ord(char):04X} at position {at} of {len(value)}"
    return f"{name}, {code}" if name else code


def _api_key_refusal(key: str, at: int) -> str:
    return (
        f"the api key contains a control character ({_describe_control(key, at)}): it goes"
        " out in the Authorization header, where a line break ends the header and starts"
        " another, so it is refused and nothing was sent. A key read from a file or an"
        " environment variable often ends in a newline - trim it"
    )


def check_api_key(api_key: Optional[str]) -> None:
    """Raises ValueError when the api key holds a control character.

    A line break in a header ends it where it stands: a key of "k\\r\\nX-Evil: 1" would go
    out as a header of its own, and a key read from a file with its newline would end the
    headers there. The message names the character and where it is, never the key - a
    refusal ends up in a log.
    """
    if api_key is None:
        return
    at = _first_control(api_key)
    if at >= 0:
        raise ValueError(_api_key_refusal(api_key, at))


def check_headers(headers: Optional[Dict[str, Any]]) -> None:
    """Raises ValueError when a header value holds a control character - checked where the
    request is sent, so a key written into `api_client.default_headers` after the facade
    was built is refused too. urllib3 refuses one as well, but its message quotes the
    value: for Authorization, the key."""
    for name, value in (headers or {}).items():
        if not isinstance(value, str):
            continue
        at = _first_control(value)
        if at < 0:
            continue
        if str(name).lower() == "authorization":
            # the value is "ApiKey <key>": the position is counted in the key, as the
            # facade's own check counts it
            space = value.find(" ")
            key = value[space + 1:] if 0 <= space < at else value
            raise ValueError(_api_key_refusal(key, _first_control(key)))
        raise ValueError(
            f"the {name} header contains a control character ({_describe_control(value, at)}):"
            " a line break in a header ends it and starts another, so nothing was sent"
        )


def _debug_request(method: str, url: str, headers: Optional[Dict[str, Any]], body: Any) -> None:
    """The request as `Configuration.debug` logs it: method, url, headers and body, with
    the Authorization header's credential as [REDACTED] - debug output ends up in logs,
    and the api key must not."""
    shown = []
    for name, value in (headers or {}).items():
        if name.lower() == "authorization":
            scheme, _, credential = str(value).partition(" ")
            value = f"{scheme} [REDACTED]" if credential else "[REDACTED]"
        shown.append(f"{name}: {value}")
    _logger.debug("%s %s\n%s%s", method, url, "\n".join(shown),
                  "" if body is None else f"\n\n{body}")


def _sparse(response_text: str, name: str, refused: ValidationError) -> Any:
    """A trimmed 2xx body the response type refused, read back as its sparse mirror.

    A `fields` read is already decoded as the generated Sparse model; this is for a trim
    that goes deeper than that model relaxes (a nested object missing its own required
    fields), and for `export=true`, which trims without a Sparse type.
    `sparse_mirror` is the model with every property optional all the way down, and a
    subclass of it, so the answer is still the type the method promised - validated,
    aliased, typed - and an unselected property reads as None because it is None. A body
    the mirror refuses too is malformed, and raises.
    """
    model = _model_class(name)
    if model is None or not hasattr(model, "model_fields"):
        raise refused
    return sparse_mirror(model).model_validate(json.loads(response_text))


#: What urllib3 may retry: a failed *connection*, for every method, up to three times -
#: nothing was sent, so nothing can arrive twice. Nothing else is retried. urllib3's
#: default ``Retry(3)`` also resends a request whose connection failed after it went out
#: (a reset, a read timeout, a TLS error on the answer), and the api may already have
#: acted on it (there is no idempotency key): ``read=0`` and ``other=0`` take that away
#: for every method, so a command is sent once, a GET waits its deadline once, and a lost
#: answer raises. urllib3's check that drops a pooled connection the api closed while it
#: sat idle stays on, so a request still goes out on a live connection.
#:
#: An answer is never retried: ``status=0`` and ``respect_retry_after_header=False``
#: keep urllib3 from resending a GET answered 429 or 503 with a ``Retry-After`` header
#: after sleeping as long as it says. Every answer reaches the caller at once, a 429 as
#: :class:`TooManyRequestsError`.
READ_RETRIES = Retry(total=3, connect=3, read=0, other=0, status=0,
                     respect_retry_after_header=False)

#: How long to wait for the connection itself, in seconds.
DEFAULT_CONNECT_TIMEOUT = 10.0

#: The deadline for a read - any GET. One minute.
DEFAULT_READ_TIMEOUT = 60.0

#: The deadline for a write - POST, PUT, PATCH, DELETE. Five minutes, because a command
#: can be doing real work at a registry rather than just answering.
DEFAULT_WRITE_TIMEOUT = 300.0

#: The deadline for a streamed export. One hour: an export is every
#: matching record in one response, and how long that takes is the size of the estate,
#: not a sign of trouble.
DEFAULT_EXPORT_TIMEOUT = 3600.0


class Timeouts:
    """The deadlines of a client, in seconds, by the kind of call: `RealtimeRegisterClient(api_key,
    timeouts=Timeouts(read=30))`.

    A GET gets `read`, every other method `write`, an export `export`, and each waits at
    most `connect` for its connection. Each is the longest the api may stay silent rather
    than a total, so a transfer that is still delivering is never cut off - only a stalled
    one. A request whose connection cannot be made is tried up to three more times, each
    with its own deadline; once sent, a request is never sent again. `None` waits forever.
    """

    def __init__(
        self,
        read: float | None = DEFAULT_READ_TIMEOUT,
        write: float | None = DEFAULT_WRITE_TIMEOUT,
        export: float | None = DEFAULT_EXPORT_TIMEOUT,
        connect: float | None = DEFAULT_CONNECT_TIMEOUT,
    ) -> None:
        self.read = read
        self.write = write
        self.export = export
        self.connect = connect

    def for_request(self, method: str, url: str = "") -> tuple:
        """The (connect, read) pair for a request: `read` for a GET, `write` for any other
        method. `url` is not consulted: an export asks for `for_export` itself."""
        return (self.connect, self.read if method.upper() == "GET" else self.write)

    def for_export(self) -> tuple:
        """The (connect, read) pair for a streamed export."""
        return (self.connect, self.export)


class ApiClient:
    """What the operations of a RealtimeRegisterClient send their requests through."""

    PRIMITIVE_TYPES = (float, bool, bytes, str, int)
    NATIVE_TYPES_MAPPING = {
        'int': int,
        'long': int,
        'float': float,
        'str': str,
        'bool': bool,
        'date': datetime.date,
        'datetime': datetime.datetime,
        'decimal': decimal.Decimal,
        'UUID': uuid.UUID,
        'object': object,
    }
    _pool = None

    def __init__(
        self,
        configuration=None,
        header_name=None,
        header_value=None,
        cookie=None,
        customer=None,
        timeouts=None,
        cache=None
    ) -> None:
        # use default configuration if none is provided
        if configuration is None:
            configuration = Configuration.get_default()
        self.configuration = configuration

        self.rest_client = rest.RESTClientObject(configuration)
        # A command is sent once: see READ_RETRIES. The pool manager builds its pools
        # lazily from these keywords, so nothing has been built with urllib3's default yet.
        if configuration.retries is None:
            self.rest_client.pool_manager.connection_pool_kw["retries"] = READ_RETRIES
        self.default_headers = {}
        if header_name is not None:
            self.default_headers[header_name] = header_value
        self.cookie = cookie
        # A third of this api is scoped to a customer handle - those operations carry it
        # as the first path segment, 5 as a required command field. It is client-level
        # configuration, so it is set once here (the facade takes it next to the api
        # key) and the generated operations fill it in; they no longer take it as an
        # argument. A client speaks for one customer: to act for another, build a
        # second client.
        self.customer = customer
        # Deadlines, because urllib3 waits forever otherwise. Chosen per request from
        # the http method - see `Timeouts`. A per call `_request_timeout` still wins.
        self.timeouts = timeouts if timeouts is not None else Timeouts()
        # what the `*_cached` twins answer from: this client's own, never one shared by
        # every client of the process unless the caller hands the same one to each
        self.cache = cache if cache is not None else InMemoryCache()
        # Set default User-Agent.
        self.user_agent = 'rtr-python/0.1.0'
        self.client_side_validation = configuration.client_side_validation

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        pass

    @property
    def user_agent(self):
        """User agent for this API client"""
        return self.default_headers['User-Agent']

    @user_agent.setter
    def user_agent(self, value):
        self.default_headers['User-Agent'] = value

    def require_customer(self) -> str:
        """The configured customer handle, for an operation that is scoped to one."""
        if not self.customer:
            raise ApiValueError(
                "this operation is scoped to a customer, and the client was built"
                " without one - RealtimeRegisterClient(api_key, customer=...)"
            )
        return self.customer

    def set_default_header(self, header_name, header_value):
        self.default_headers[header_name] = header_value


    _default = None

    @classmethod
    def get_default(cls):
        """Return new instance of ApiClient.

        This method returns newly created, based on default constructor,
        object of ApiClient class or returns a copy of default
        ApiClient.

        :return: The ApiClient object.
        """
        if cls._default is None:
            cls._default = ApiClient()
        return cls._default

    @classmethod
    def set_default(cls, default):
        """Set default instance of ApiClient.

        It stores default ApiClient.

        :param default: object of ApiClient.
        """
        cls._default = default

    def param_serialize(
        self,
        method,
        resource_path,
        path_params=None,
        query_params=None,
        header_params=None,
        body=None,
        post_params=None,
        files=None, auth_settings=None,
        collection_formats=None,
        _host=None,
        _request_auth=None
    ) -> RequestSerialized:

        """Builds the HTTP request params needed by the request.
        :param method: Method to call.
        :param resource_path: Path to method endpoint.
        :param path_params: Path parameters in the url.
        :param query_params: Query parameters in the url.
        :param header_params: Header parameters to be
            placed in the request header.
        :param body: Request body.
        :param post_params dict: Request post form parameters,
            for `application/x-www-form-urlencoded`, `multipart/form-data`.
        :param auth_settings list: Auth Settings names for the request.
        :param files dict: key -> filename, value -> filepath,
            for `multipart/form-data`.
        :param collection_formats: dict of collection formats for path, query,
            header, and post parameters.
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the authentication
                              in the spec for a single request.
        :return: tuple of form (method, url, header_params, body, post_params), the
            url with its query
        """

        config = self.configuration

        # header parameters
        # the caller's own headers win over the client's defaults
        header_params = {**self.default_headers, **(header_params or {})}
        if self.cookie:
            header_params['Cookie'] = self.cookie
        if header_params:
            header_params = self.sanitize_for_serialization(header_params)
            header_params = dict(
                self.parameters_to_tuples(header_params,collection_formats)
            )

        # path parameters
        if path_params:
            path_params = self.sanitize_for_serialization(path_params)
            path_params = self.parameters_to_tuples(
                path_params,
                collection_formats
            )
            for k, v in path_params:
                # "", "." and ".." are not one segment once in the url: the http library
                # resolves dot segments, and the call would reach another endpoint
                if str(v) in ("", ".", ".."):
                    raise ApiValueError(
                        f"path parameter {k} is {str(v)!r}: a path parameter cannot be"
                        " empty, '.' or '..'"
                    )
                # specified safe chars, encode everything
                resource_path = resource_path.replace(
                    '{%s}' % k,
                    quote(str(v), safe=config.safe_chars_for_path_param)
                )

        # post parameters
        if post_params or files:
            post_params = post_params if post_params else []
            post_params = self.sanitize_for_serialization(post_params)
            post_params = self.parameters_to_tuples(
                post_params,
                collection_formats
            )
            if files:
                post_params.extend(self.files_parameters(files))

        # auth setting
        self.update_params_for_auth(
            header_params,
            query_params,
            auth_settings,
            resource_path,
            method,
            body,
            request_auth=_request_auth
        )

        # body
        if body:
            body = self.sanitize_for_serialization(body)

        # request url
        if _host is None or self.configuration.ignore_operation_servers:
            url = self.configuration.host + resource_path
        else:
            # use server/host defined in path or operation instead
            url = _host + resource_path

        # query parameters
        if query_params:
            query_params = self.sanitize_for_serialization(query_params)
            url_query = self.parameters_to_url_query(
                query_params,
                collection_formats
            )
            url += "?" + url_query

        return method, url, header_params, body, post_params

    def call_api(
        self,
        method,
        url,
        header_params=None,
        body=None,
        post_params=None,
        _request_timeout=None
    ) -> rest.RESTResponse:
        """Makes the HTTP request (synchronous)
        :param method: Method to call.
        :param url: Path to method endpoint.
        :param header_params: Header parameters to be
            placed in the request header.
        :param body: Request body.
        :param post_params dict: Request post form parameters,
            for `application/x-www-form-urlencoded`, `multipart/form-data`.
        :param _request_timeout: timeout setting for this request.
        :return: RESTResponse
        """

        # before the debug log and before urllib3, whose refusal quotes the value
        check_headers(header_params)
        if self.configuration.debug:
            _debug_request(method, url, header_params, body)
        # a call that got no answer raises TransportError (rest.py)
        response_data = self.rest_client.request(
            method, url,
            headers=header_params,
            body=body, post_params=post_params,
            _request_timeout=(
                _request_timeout if _request_timeout is not None
                else self.timeouts.for_request(method)
            )
        )

        return response_data

    def response_deserialize(
        self,
        response_data: rest.RESTResponse,
        response_types_map: Optional[Dict[str, ApiResponseT]]=None,
        trimmed: bool = False
    ) -> ApiResponse[ApiResponseT]:
        """Deserializes response into an object.
        :param response_data: RESTResponse object to be deserialized.
        :param response_types_map: dict of response types.
        :param trimmed: whether the request asked for a trimmed answer (`trim_requested`).
        :return: ApiResponse
        """

        msg = "RESTResponse.read() must be called before passing it to response_deserialize()"
        assert response_data.data is not None, msg

        response_type = response_types_map.get(str(response_data.status), None)
        if not response_type and isinstance(response_data.status, int) and 100 <= response_data.status <= 599:
            # if not found, look for '1XX', '2XX', etc.
            response_type = response_types_map.get(str(response_data.status)[0] + "XX", None)

        # If the response_type has not matched (eg. did not match the previous if statements) and the default response is available, use it.
        if response_type is None and str(response_data.status) not in response_types_map \
            and (not isinstance(response_data.status, int) or not 100 <= response_data.status <= 599 or str(response_data.status)[0] + "XX" not in response_types_map) \
            and 'default' in response_types_map:
            response_type = response_types_map['default']

        # deserialize response data
        response_text = None
        return_data = None
        # An enum value this client has never seen must not fail the response it appears
        # in. That tolerance belongs on the read path, not in `Enum._missing_`
        # where it also swallowed a typo at a call site, so it is scoped to exactly this:
        # turning a response into models.
        reading = tolerance.begin_reading()
        try:
            if response_type == "bytes":
                # `format: byte`: the body is base64 text, and the caller gets the bytes
                # it encodes - a certificate download hands back the certificate, not
                # its base64. The wire is still on the ApiResponse, as raw_data.
                return_data = binary.decode(response_data.data)
            elif response_type == "bytearray":
                return_data = response_data.data
            elif response_type == "file":
                return_data = self.__deserialize_file(response_data)
            elif response_type is not None:
                match = None
                content_type = response_data.headers.get('content-type')
                if content_type is not None:
                    match = re.search(r"charset=([a-zA-Z\-\d]+)[\s;]?", content_type)
                encoding = match.group(1) if match else "utf-8"
                response_text = response_data.data.decode(encoding)
                try:
                    return_data = self.deserialize(response_text, response_type, content_type)
                except ValidationError as e:
                    # tuned: a trimmed 2xx response (see `_sparse` above). Only when
                    # the request asked for the trim, and every failing field was absent or
                    # null - the generated from_dict reads absent keys as None, so pydantic
                    # reports them as type errors with input None rather than as
                    # "missing". A field with an actual wrong value still raises.
                    if trimmed and 200 <= response_data.status <= 299 and all(err.get("type") == "missing" or err.get("input") is None for err in e.errors()):
                        return_data = _sparse(response_text, str(response_type), e)
                    else:
                        raise
        finally:
            tolerance.end_reading(reading)
            if not 200 <= response_data.status <= 299:
                raise ApiError.from_response(
                    http_resp=response_data,
                    body=response_text,
                    data=return_data,
                )

        return ApiResponse(
            status_code = response_data.status,
            data = return_data,
            headers = response_data.headers,
            raw_data = response_data.data
        )

    def sanitize_for_serialization(self, obj, *, response: bool = False):
        """Builds a JSON POST object.

        If obj is None, return None.
        If obj is SecretStr, return obj.get_secret_value()
        If obj is str, int, long, float, bool, return directly.
        If obj is datetime.datetime, datetime.date
            convert to string in iso8601 format. A naive datetime - one without a
            timezone - is refused in a request: it names no point in time, and the api
            refuses a timestamp without a zone in a body anyway. `response=True` lets one
            through, for writing back a response the client already read (the cache).
        If obj is decimal.Decimal return string representation.
        If obj is list, sanitize each element in the list.
        If obj is dict, return the dict.
        If obj is a model, return the properties dict.

        :param obj: The data to serialize.
        :return: The serialized form of data.
        """
        if obj is None:
            return None
        elif isinstance(obj, Enum):
            return obj.value
        elif isinstance(obj, SecretStr):
            return obj.get_secret_value()
        elif isinstance(obj, self.PRIMITIVE_TYPES):
            return obj
        elif isinstance(obj, uuid.UUID):
            return str(obj)
        elif isinstance(obj, list):
            return [
                self.sanitize_for_serialization(sub_obj, response=response) for sub_obj in obj
            ]
        elif isinstance(obj, tuple):
            return tuple(
                self.sanitize_for_serialization(sub_obj, response=response) for sub_obj in obj
            )
        elif isinstance(obj, datetime.datetime):
            if not response and obj.utcoffset() is None:
                raise ValueError(
                    f"a naive datetime ({obj.isoformat()}) has no timezone, so it names no point "
                    "in time and is not sent: pass an aware one, e.g. datetime.now(timezone.utc), "
                    "or give it its zone with .replace(tzinfo=timezone.utc)"
                )
            return obj.isoformat()
        elif isinstance(obj, datetime.date):
            return obj.isoformat()
        elif isinstance(obj, decimal.Decimal):
            return str(obj)
        elif isinstance(obj, dict):
            return {
                key: self.sanitize_for_serialization(val, response=response)
                for key, val in obj.items()
            }

        # Convert model obj to dict, leaving out
        # the attributes which value is None.
        # Convert attribute name to json key in
        # model definition for request.
        if hasattr(obj, 'to_dict') and callable(getattr(obj, 'to_dict')):
            obj_dict = obj.to_dict()
        else:
            obj_dict = obj.__dict__

        return self.sanitize_for_serialization(obj_dict, response=response)


    def deserialize(self, response_text: str, response_type: str, content_type: Optional[str]):
        """Deserializes response into an object.

        :param response_text: the body of the response, as text.
        :param response_type: class literal for
            deserialized object, or string of class name.
        :param content_type: content type of response.

        :return: deserialized object.
        """

        # fetch data from response object
        if content_type is None:
            try:
                data = json.loads(response_text)
            except ValueError:
                data = response_text
        elif re.match(r'^application/(json|[\w!#$&.+\-^_]+\+json)\s*(;|$)', content_type, re.IGNORECASE):
            if response_text == "":
                data = ""
            else:
                data = json.loads(response_text)
        elif re.match(r'^text\/[a-z.+-]+\s*(;|$)', content_type, re.IGNORECASE):
            data = response_text
        else:
            raise ApiValueError(
                "the api answered with a content type this client cannot read: {0}".format(content_type)
            )

        return self.__deserialize(data, response_type)

    def __deserialize(self, data, klass):
        """Deserializes dict, list, str into an object.

        :param data: dict, list or str.
        :param klass: class literal, or string of class name.

        :return: object.
        """
        if data is None:
            return None

        if isinstance(klass, str):
            if klass.startswith('Optional['):
                m = re.match(r'Optional\[(.*)]', klass)
                assert m is not None, "Malformed Optional type definition"
                # data is not None here, so the optionality is already resolved
                return self.__deserialize(data, m.group(1))

            if klass.startswith('List['):
                m = re.match(r'List\[(.*)]', klass)
                assert m is not None, "Malformed List type definition"
                sub_kls = m.group(1)
                return [self.__deserialize(sub_data, sub_kls)
                        for sub_data in data]

            if klass.startswith('Dict['):
                m = re.match(r'Dict\[([^,]*), (.*)]', klass)
                assert m is not None, "Malformed Dict type definition"
                sub_kls = m.group(2)
                return {k: self.__deserialize(v, sub_kls)
                        for k, v in data.items()}

            # convert str to class
            if klass in self.NATIVE_TYPES_MAPPING:
                klass = self.NATIVE_TYPES_MAPPING[klass]
            else:
                klass = getattr(realtimeregister.models, klass)

        if klass in self.PRIMITIVE_TYPES:
            return self.__deserialize_primitive(data, klass)
        elif klass is object:
            return self.__deserialize_object(data)
        elif klass is datetime.date:
            return self.__deserialize_date(data)
        elif klass is datetime.datetime:
            return self.__deserialize_datetime(data)
        elif klass is decimal.Decimal:
            return decimal.Decimal(data)
        elif klass is uuid.UUID:
            return uuid.UUID(data)
        elif issubclass(klass, Enum):
            return self.__deserialize_enum(data, klass)
        else:
            return self.__deserialize_model(data, klass)

    def parameters_to_tuples(self, params, collection_formats):
        """Get parameters as list of tuples, formatting collections.

        :param params: Parameters as dict or list of two-tuples
        :param dict collection_formats: Parameter collection formats
        :return: Parameters as list of tuples, collections formatted
        """
        new_params: List[Tuple[str, str]] = []
        if collection_formats is None:
            collection_formats = {}
        for k, v in params.items() if isinstance(params, dict) else params:
            if isinstance(v, bool):
                v = str(v).lower()
            if k in collection_formats:
                collection_format = collection_formats[k]
                if collection_format == 'multi':
                    new_params.extend(
                        (k, str(value).lower() if isinstance(value, bool) else value)
                        for value in v
                    )
                else:
                    if collection_format == 'ssv':
                        delimiter = ' '
                    elif collection_format == 'tsv':
                        delimiter = '\t'
                    elif collection_format == 'pipes':
                        delimiter = '|'
                    else:  # csv is the default
                        delimiter = ','
                    new_params.append(
                        (k, delimiter.join(
                            str(value).lower() if isinstance(value, bool) else str(value)
                            for value in v)))
            else:
                new_params.append((k, v))
        return new_params

    def explode_query_object(self, name, obj):
        """form style, explode: one query parameter per entry, keyed by the property name; a list repeats the name, None is left out"""
        obj = self.sanitize_for_serialization(obj)
        if not isinstance(obj, dict):
            obj = {name: obj}
        return [(k, item) for k, v in obj.items() for item in (v if isinstance(v, (list, tuple)) else [v]) if item is not None]

    def parameters_to_url_query(self, params, collection_formats):
        """Get parameters as list of tuples, formatting collections.

        :param params: Parameters as dict or list of two-tuples
        :param dict collection_formats: Parameter collection formats
        :return: URL query string (e.g. a=Hello%20World&b=123)
        """
        new_params: List[Tuple[str, str]] = []
        if collection_formats is None:
            collection_formats = {}
        for k, v in params.items() if isinstance(params, dict) else params:
            if isinstance(v, bool):
                v = str(v).lower()
            if isinstance(v, (int, float)):
                v = str(v)
            if isinstance(v, dict):
                v = json.dumps(v)

            # a collection format applies only to a list; an exploded entry may share a declared array parameter's name
            if k in collection_formats and isinstance(v, (list, tuple)):
                collection_format = collection_formats[k]
                if collection_format == 'multi':
                    new_params.extend(
                        (quote(str(k)), quote(str(value).lower() if isinstance(value, bool) else str(value)))
                        for value in v
                    )
                else:
                    if collection_format == 'ssv':
                        delimiter = ' '
                    elif collection_format == 'tsv':
                        delimiter = '\t'
                    elif collection_format == 'pipes':
                        delimiter = '|'
                    else:  # csv is the default
                        delimiter = ','
                    new_params.append(
                        (quote(str(k)), delimiter.join(
                            quote(str(value).lower() if isinstance(value, bool) else str(value))
                            for value in v))
                    )
            else:
                # names are quoted too: an exploded object's names are runtime data
                new_params.append((quote(str(k)), quote(str(v))))

        return "&".join(["=".join(map(str, item)) for item in new_params])

    def files_parameters(
        self,
        files: Dict[str, Union[str, bytes, List[str], List[bytes], Tuple[str, bytes]]],
    ):
        """Builds form parameters.

        :param files: File parameters.
        :return: Form parameters with files.
        """
        params = []
        for k, v in files.items():
            if isinstance(v, str):
                with open(v, 'rb') as f:
                    filename = os.path.basename(f.name)
                    filedata = f.read()
            elif isinstance(v, bytes):
                filename = k
                filedata = v
            elif isinstance(v, tuple):
                filename, filedata = v
            elif isinstance(v, list):
                for file_param in v:
                    params.extend(self.files_parameters({k: file_param}))
                continue
            else:
                raise ValueError("Unsupported file value")
            mimetype = (
                mimetypes.guess_type(filename)[0]
                or 'application/octet-stream'
            )
            params.append(
                tuple([k, tuple([filename, filedata, mimetype])])
            )
        return params

    def select_header_accept(self, accepts: List[str]) -> Optional[str]:
        """Returns `Accept` based on an array of accepts provided.

        :param accepts: List of headers.
        :return: Accept (e.g. application/json).
        """
        if not accepts:
            return None

        for accept in accepts:
            if re.search('json', accept, re.IGNORECASE):
                return accept

        return accepts[0]

    def select_header_content_type(self, content_types):
        """Returns `Content-Type` based on an array of content_types provided.

        :param content_types: List of content-types.
        :return: Content-Type (e.g. application/json).
        """
        if not content_types:
            return None

        for content_type in content_types:
            if re.search('json', content_type, re.IGNORECASE):
                return content_type

        return content_types[0]

    def update_params_for_auth(
        self,
        headers,
        queries,
        auth_settings,
        resource_path,
        method,
        body,
        request_auth=None
    ) -> None:
        """Updates header and query params based on authentication setting.

        :param headers: Header parameters dict to be updated.
        :param queries: Query parameters tuple list to be updated.
        :param auth_settings: Authentication setting identifiers list.
        :resource_path: A string representation of the HTTP request resource path.
        :method: A string representation of the HTTP request method.
        :body: A object representing the body of the HTTP request.
        The object type is the return value of sanitize_for_serialization().
        :param request_auth: if set, the provided settings will
                             override the token in the configuration.
        """
        if not auth_settings:
            return

        if request_auth:
            self._apply_auth_params(
                headers,
                queries,
                resource_path,
                method,
                body,
                request_auth
            )
        else:
            for auth in auth_settings:
                auth_setting = self.configuration.auth_settings().get(auth)
                if auth_setting:
                    self._apply_auth_params(
                        headers,
                        queries,
                        resource_path,
                        method,
                        body,
                        auth_setting
                    )

    def _apply_auth_params(
        self,
        headers,
        queries,
        resource_path,
        method,
        body,
        auth_setting
    ) -> None:
        """Updates the request parameters based on a single auth_setting

        :param headers: Header parameters dict to be updated.
        :param queries: Query parameters tuple list to be updated.
        :resource_path: A string representation of the HTTP request resource path.
        :method: A string representation of the HTTP request method.
        :body: A object representing the body of the HTTP request.
        The object type is the return value of sanitize_for_serialization().
        :param auth_setting: auth settings for the endpoint
        """
        if auth_setting['in'] == 'cookie':
            if not 'Cookie' in headers:
                headers['Cookie'] = ""
            else:
                headers['Cookie'] += "; "
            # Account for cookie value containing spaces and special characters, excluding base64 delimiters
            cookie_value = quote(str(auth_setting['value']), safe="!#$%&'()*+-./:<=>?@[]^_`{|}~%+/=")
            headers['Cookie'] += f"{auth_setting['key']}={cookie_value}"
        elif auth_setting['in'] == 'header':
            if auth_setting['type'] != 'http-signature':
                headers[auth_setting['key']] = auth_setting['value']
        elif auth_setting['in'] == 'query':
            queries.append((auth_setting['key'], auth_setting['value']))
        else:
            raise ApiValueError(
                'Authentication token must be in `query` or `header`'
            )

    def __deserialize_file(self, response):
        """Deserializes body to file

        Saves response body into a file in a temporary folder,
        using the filename from the `Content-Disposition` header if provided.

        handle file downloading
        save response body into a tmp file and return the instance

        :param response:  RESTResponse.
        :return: file path.
        """
        fd, path = tempfile.mkstemp(dir=self.configuration.temp_folder_path)
        os.close(fd)
        os.remove(path)

        content_disposition = response.headers.get("Content-Disposition")
        if content_disposition:
            m = re.search(
                r'filename=[\'"]?([^\'"\s]+)[\'"]?',
                content_disposition
            )
            assert m is not None, "Unexpected 'content-disposition' header value"
            filename = os.path.basename(m.group(1))  # Strip any directory traversal
            if filename in ("", ".", ".."):  # fall back to tmp filename
                filename = os.path.basename(path)
            path = os.path.join(os.path.dirname(path), filename)

        with open(path, "wb") as f:
            f.write(response.data)

        return path

    def __deserialize_primitive(self, data, klass):
        """Deserializes string to primitive type.

        :param data: str.
        :param klass: class literal.

        :return: int, long, float, str, bool.
        """
        try:
            return klass(data)
        except UnicodeEncodeError:
            return str(data)
        except TypeError:
            return data

    def __deserialize_object(self, value):
        """Return an original value.

        :return: object.
        """
        return value

    def __deserialize_date(self, string):
        """Deserializes an iso 8601 string to a date."""
        try:
            return TypeAdapter(datetime.date).validate_python(string)
        except ValidationError:
            raise ApiValueError("the api answered `{0}` where it declares a date".format(string))

    def __deserialize_datetime(self, string):
        """Deserializes an iso 8601 string to a datetime."""
        try:
            return TypeAdapter(datetime.datetime).validate_python(string)
        except ValidationError:
            raise ApiValueError("the api answered `{0}` where it declares a date and time".format(string))

    def __deserialize_enum(self, data, klass):
        """Deserializes a primitive to the enum `klass`."""
        try:
            return klass(data)
        except ValueError:
            raise ApiValueError("the api answered `{0}` where it declares a {1}".format(data, klass.__name__))

    def __deserialize_model(self, data, klass):
        """Deserializes list or dict to model.

        :param data: dict, list.
        :param klass: class literal.
        :return: model object.
        """

        return klass.from_dict(data)
