"""The client: one object for the whole api.

    client = RealtimeRegisterClient(api_key, customer="widgets")
    client.domains.list_domains()
"""
from __future__ import annotations

import enum
from typing import Any, Callable, Optional, Sequence

from realtimeregister.api_client import ApiClient, Timeouts, check_api_key
from realtimeregister.caching import CacheProvider
from realtimeregister.configuration import Configuration
from realtimeregister.api.acme_api import AcmeApi
from realtimeregister.api.brands_api import BrandsApi
from realtimeregister.api.contacts_api import ContactsApi
from realtimeregister.api.dns_api import DnsApi
from realtimeregister.api.domains_api import DomainsApi
from realtimeregister.api.financial_api import FinancialApi
from realtimeregister.api.hosts_api import HostsApi
from realtimeregister.api.notifications_api import NotificationsApi
from realtimeregister.api.processes_api import ProcessesApi
from realtimeregister.api.providers_api import ProvidersApi
from realtimeregister.api.sitelock_api import SitelockApi
from realtimeregister.api.ssl_api import SslApi
from realtimeregister.models.command_billable import CommandBillable
from realtimeregister.models.quote import Quote


def command_billables(quote: Quote) -> list[CommandBillable]:
    """A quote's lines as a command's `billables`, to consent to the charges it names.

    Only product, action and quantity: a command refuses a line's prices. A line whose
    action this client does not know goes back as the api wrote it.
    """
    return [
        CommandBillable(product=line.product, action=line.action, quantity=line.quantity)
        for line in quote.billables or []
    ]


class ApiEnvironment(enum.Enum):
    """Where a client sends its requests. OTE is the test environment, with keys of its own."""

    PRODUCTION = "https://api.yoursrs.com/v2"
    OTE = "https://api.yoursrs-ote.com/v2"


class RealtimeRegisterClient:
    """A client of the Realtime Register api: one attribute per group of operations
    (`client.domains`, `client.contacts`, ...).

    :param api_key: The plain api key; the client writes the `Authorization` header. A key
        holding a control character - the newline a key read from a file keeps - is
        refused with a ValueError, and the message never carries the key.
    :param customer: The customer handle the customer-scoped operations act for. The
        operations under `/customers/{customer}/...` do not take one, and a command that
        carries it in its body has it filled in when left unset. To act for another
        customer, build a second client.
    :param environment: Production, or `ApiEnvironment.OTE`, the test environment.
    :param timeouts: The deadlines of a read, a command, an export and a connection.
    :param cache: Where the `*_cached` operations keep answers: an in-memory map of this
        client's own unless given one, which may be shared (see `CacheProvider`).
    :param proxy: The url of an http proxy; without one, the environment's
        (`HTTPS_PROXY`, `NO_PROXY`).
    :param middleware: Layers around the sending of every request: each takes the next
        send function and returns one, the first in the list seeing a request first.
    :param base_url: Another address of the api, such as a local test server; wins over
        `environment`.

    Close it with `close()`, or use it in a `with` block.
    """

    def __init__(
        self,
        api_key: str,
        *,
        customer: Optional[str] = None,
        environment: ApiEnvironment = ApiEnvironment.PRODUCTION,
        timeouts: Optional[Timeouts] = None,
        cache: Optional[CacheProvider] = None,
        proxy: Optional[str] = None,
        middleware: Sequence[Callable[[Callable[..., Any]], Callable[..., Any]]] = (),
        base_url: Optional[str] = None,
    ) -> None:
        if not api_key:
            raise ValueError("an api key is required")
        # refused here, before anything is built, and again before every request (the
        # Authorization header can be written later, on api_client.default_headers): a
        # control character - the newline a key read from a file keeps - would end the
        # header. The message never carries the key.
        check_api_key(api_key)
        # every path this client builds starts with a slash of its own, so one on the end of
        # the url would send the request to `//domains`, which an api answers 404
        host = (environment.value if base_url is None else base_url).rstrip("/")
        self.api_client = ApiClient(Configuration(host=host, proxy=proxy), customer=customer,
                                    timeouts=timeouts, cache=cache)
        # a layer takes the send function and returns one: the first in the list sees a request
        # first. The read-only retries sit below, in the pool; the deadline is the
        # `_request_timeout` a layer passes on
        send = self.api_client.rest_client.request
        for layer in reversed(middleware):
            send = layer(send)
        self.api_client.rest_client.request = send
        self.api_client.default_headers["Authorization"] = "ApiKey " + api_key
        self.acme = AcmeApi(self.api_client)
        self.brands = BrandsApi(self.api_client)
        self.contacts = ContactsApi(self.api_client)
        self.dns = DnsApi(self.api_client)
        self.domains = DomainsApi(self.api_client)
        self.financial = FinancialApi(self.api_client)
        self.hosts = HostsApi(self.api_client)
        self.notifications = NotificationsApi(self.api_client)
        self.processes = ProcessesApi(self.api_client)
        self.providers = ProvidersApi(self.api_client)
        self.sitelock = SitelockApi(self.api_client)
        self.ssl = SslApi(self.api_client)

    def __enter__(self) -> "RealtimeRegisterClient":
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def close(self) -> None:
        """Closes the pooled connections. Safe to call twice."""
        self.api_client.rest_client.pool_manager.clear()
