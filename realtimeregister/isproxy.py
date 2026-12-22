"""
The IsProxy interface: domain availability over a line protocol of its own on a host of its own,
so it is no part of the rest api or of RealtimeRegisterClient. The host and the key are the caller's to
supply - never bake them in.
"""

from __future__ import annotations

import re
import socket
import ssl
import threading
import time
from dataclasses import dataclass, field
from types import TracebackType
from typing import Callable, Iterable, NoReturn, TypeVar

_T = TypeVar("_T")

_OK = re.compile(r"^100\s+ok\b", re.IGNORECASE)
_LOGIN_OK = re.compile(r"^100\s+login ok\b", re.IGNORECASE)
_CODE = re.compile(r"^\d{3}\s")
_ANSWER = re.compile(r"^(?P<domain>\S+)\s+(?P<status>[^()\s][^()]*?)(?:\s*\((?P<extras>.*)\))?$")
_EXTRA_SEPARATOR = re.compile(r"(?<!\\),")
_ESCAPE = re.compile(r"\\([(),])")
_NOT_IN_A_COMMAND = re.compile(r"[\s\x00-\x1f\x7f]")


class IsProxyConnectionError(Exception):
    """No session with IsProxy, or no answer on it that can be read. No api error: IsProxy is no
    part of the rest api, and this is no ApiError."""


@dataclass(frozen=True)
class IsProxyDomain:
    """What IsProxy answers for one domain name. `extras` is what a function added: `type`, `price`
    and `currency` with `premium`, `reason` with `reason`."""

    STATUS_ERROR = "error"
    STATUS_AVAILABLE = "available"
    STATUS_NOT_AVAILABLE = "not available"
    STATUS_INVALID_DOMAIN = "invalid domain"

    domain: str
    status: str
    extras: dict[str, str] = field(default_factory=dict)

    @property
    def is_available(self) -> bool:
        return self.status == self.STATUS_AVAILABLE

    @property
    def is_not_available(self) -> bool:
        return self.status == self.STATUS_NOT_AVAILABLE

    @property
    def is_invalid(self) -> bool:
        return self.status == self.STATUS_INVALID_DOMAIN

    @property
    def is_error(self) -> bool:
        return self.status == self.STATUS_ERROR


class IsProxy:
    """A session with IsProxy. It opens at the first call and stays open, which is what makes the
    interface fast: `close()` ends it, as does leaving a `with` block. An object can be shared
    between threads: calls take turns on the session.

    Every session is encrypted: STARTTLS first, a certificate verified against the host, and only
    then the key. A server that refuses is an error, and the key is never sent in the clear.

    Raises ValueError when the key holds whitespace or a control character, which would end the
    command it goes in. The message never carries the key.
    """

    DEFAULT_PORT = 2001
    #: How long to wait for the connection itself, in seconds.
    DEFAULT_CONNECT_TIMEOUT = 10.0
    #: How long to wait for the next line of an answer, in seconds.
    DEFAULT_READ_TIMEOUT = 60.0
    #: How many checks go out at once: both sides stop to write once their buffers fill up.
    _BURST = 100

    def __init__(
        self,
        host: str,
        api_key: str,
        port: int = DEFAULT_PORT,
        read_timeout: float = DEFAULT_READ_TIMEOUT,
        connect_timeout: float = DEFAULT_CONNECT_TIMEOUT,
    ) -> None:
        _refuse_in_command(api_key, "the api key")
        self._host = host
        self._api_key = api_key
        self._port = port
        self._read_timeout = read_timeout
        self._connect_timeout = connect_timeout
        self._socket: socket.socket | None = None
        self._buffer = b""
        self._enabled: list[str] = []
        self._lock = threading.RLock()

    def __enter__(self) -> IsProxy:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()

    def check(self, domain: str, tld: str) -> IsProxyDomain:
        """Raises IsProxyConnectionError when there is no session or no readable answer, and
        ValueError when the name holds whitespace or a control character."""
        return self.check_many(domain, [tld])[0]

    def check_many(self, domain: str, tlds: Iterable[str]) -> list[IsProxyDomain]:
        """Checks the name under each tld at once, as the api answers them side by side. The result
        has the order of the tlds, without a repeated one. Raises as `check` does."""
        names = list(dict.fromkeys(f"{domain}.{tld}" for tld in tlds))
        for name in names:
            _refuse_in_command(name, "the domain name")
        results: list[IsProxyDomain] = []
        for start in range(0, len(names), self._BURST):
            burst = names[start : start + self._BURST]
            results.extend(self._on_session(lambda: self._check_burst(burst)))
        return results

    def enable(self, function: str) -> bool:
        """Turns on a function of the interface - `premium` adds a price to a premium name and
        `reason` why a name is invalid, where the api gives one - for this session and the next.
        Returns whether the api took it. Raises as `check` does."""
        _refuse_in_command(function, "the function")

        def exchange() -> bool:
            if not self._send_enable(function):
                return False
            if function not in self._enabled:
                self._enabled.append(function)
            return True

        return self._on_session(exchange)

    def close(self) -> None:
        """Ends the session, if there is one. The next call opens another."""
        with self._lock:
            if self._socket is not None:
                try:
                    self._socket.sendall(b"QUIT\r\n")
                except OSError:
                    pass
                self._drop()

    def _on_session(self, exchange: Callable[[], _T]) -> _T:
        """Runs the exchange on the session, and once more on a new one if a session left open from
        earlier fails: the api closes one it has had enough of, which shows only when it is used.
        Nothing here changes anything at the api, so a second try is safe."""
        with self._lock:
            reused = self._socket is not None
            try:
                self._connect()
                return exchange()
            except IsProxyConnectionError:
                if not reused:
                    raise
            self._connect()
            return exchange()

    def _connect(self) -> None:
        if self._socket is not None:
            return
        try:
            connection = socket.create_connection((self._host, self._port), timeout=self._connect_timeout)
        except OSError as e:
            raise IsProxyConnectionError(f"cannot connect to IsProxy at {self._host}:{self._port}: {e}") from e
        connection.settimeout(self._read_timeout)
        self._socket = connection
        self._buffer = b""

        self._write("STARTTLS")
        answer = self._read()
        if not _OK.match(answer):
            self._fail(f"IsProxy refused STARTTLS, so the key was not sent: {answer}")
        # what is already here came in the clear: read after the handshake, it would pass for an
        # answer from inside it
        if self._buffer:
            self._fail(f"IsProxy at {self._host} sent more before the encryption than it should, so the key was not sent")
        context = ssl.create_default_context()
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        try:
            self._socket = context.wrap_socket(connection, server_hostname=self._host)
        except (OSError, ssl.SSLError) as e:
            self._fail(f"no TLS session with IsProxy at {self._host}, so the key was not sent: is its certificate valid for this host? {e}")
        self._write(f"LOGIN {self._api_key}")
        answer = self._read()
        if not _LOGIN_OK.match(answer):
            self._fail(f"IsProxy refused the login: {answer}")
        for function in self._enabled:
            if not self._send_enable(function):
                self._fail(f"IsProxy no longer takes the function {function}")

    def _send_enable(self, function: str) -> bool:
        self._write(f"ENABLE {function}")
        return _OK.match(self._read()) is not None

    def _check_burst(self, names: list[str]) -> list[IsProxyDomain]:
        """The checks go out together and the answers come as they are ready, in any order."""
        self._write("\r\n".join(f"IS {name}" for name in names))
        results = [self._parse(self._read()) for _ in names]
        positions = {name.lower(): position for position, name in enumerate(names)}
        return sorted(results, key=lambda result: positions.get(result.domain.lower(), len(names)))

    def _parse(self, line: str) -> IsProxyDomain:
        """`<domain> <status>`, then `(key=value,...)` when a function adds to it, with `(`, `)` and
        `,` in a value escaped by a backslash. A status this client does not know yet is kept."""
        # `400 not authenticated` has the shape of an answer, and is an error
        match = None if _CODE.match(line) else _ANSWER.match(line)
        if match is None:
            self._fail(f"an answer from IsProxy that is no check result: {line}")
        extras: dict[str, str] = {}
        if match["extras"]:
            for extra in _EXTRA_SEPARATOR.split(match["extras"]):
                key, _, value = extra.partition("=")
                extras[key] = _ESCAPE.sub(r"\1", value)
        return IsProxyDomain(match["domain"], match["status"], extras)

    def _write(self, command: str) -> None:
        if self._socket is None:
            self._fail(f"the connection to IsProxy at {self._host} was lost")
        try:
            self._socket.sendall(f"{command}\r\n".encode())
        except OSError:
            self._fail(f"the connection to IsProxy at {self._host} was lost")

    def _read(self) -> str:
        """The next line of an answer. The read deadline holds for the whole line, so a server
        sending it a byte at a time cannot keep the call waiting past it."""
        deadline = time.monotonic() + self._read_timeout
        while b"\n" not in self._buffer:
            if self._socket is None:
                self._fail(f"the connection to IsProxy at {self._host} was lost")
            try:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise socket.timeout
                self._socket.settimeout(remaining)
                chunk = self._socket.recv(65536)
            except socket.timeout:
                self._fail(f"IsProxy at {self._host} did not answer within {self._read_timeout} seconds")
            except OSError:
                self._fail(f"the connection to IsProxy at {self._host} was lost")
            if not chunk:
                self._fail(f"the connection to IsProxy at {self._host} was lost")
            self._buffer += chunk
        if self._socket is not None:
            # the TLS handshake and the writes wait as long as a whole line may
            self._socket.settimeout(self._read_timeout)
        line, self._buffer = self._buffer.split(b"\n", 1)
        return line.decode("utf-8", "replace").strip()

    def _fail(self, message: str) -> NoReturn:
        """Ends the session, as a late answer on it would be read as the answer to the next check."""
        self._drop()
        raise IsProxyConnectionError(message)

    def _drop(self) -> None:
        if self._socket is not None:
            try:
                self._socket.close()
            except OSError:
                pass
            self._socket = None
            self._buffer = b""


def _refuse_in_command(value: str, what: str) -> None:
    """It goes into a command of words on one line, so anything else would end the word or the
    command: a line break in a name sends a command of its own, and a space in `IS` makes the first
    word an api key. The message never carries the value."""
    if value == "" or _NOT_IN_A_COMMAND.search(value):
        raise ValueError(f"{what} is empty or holds whitespace or a control character, so it is refused")
