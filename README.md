# realtimeregister

The Python client for the [Realtime Register API](https://realtimeregister.com/docs/api/), for
version 2.18.0 of the api. It is synchronous, typed (`py.typed`) and needs Python 3.10 or
newer.

## Installation

> **Beta.** This is a 0.x version: its surface can still change from one minor version to the
> next. Pin the minor: `realtimeregister~=0.1.0` takes patch releases only.

From [PyPI](https://pypi.org/project/realtimeregister/):

```
pip install realtimeregister
```

## Getting started

A `RealtimeRegisterClient` has one attribute per group of operations: `client.domains`,
`client.contacts`, `client.ssl`, ... It talks to production, or to OT&E, the test environment with
keys of its own, with `environment=ApiEnvironment.OTE`. Keep the api key out of your code:

```python
import os

from realtimeregister import CreateDomainCommand, DomainFilter, ObjectExistsError, RealtimeRegisterClient

client = RealtimeRegisterClient(
    os.environ["RTR_API_KEY"],
    customer=os.environ["RTR_CUSTOMER"],
)

# a page of domains
listing = client.domains.list_domains(limit=10)

# how many a listing matches, without reading any: its filter and q select them
matching = client.domains.count_domains(filter=[DomainFilter.tld.eq("com")])

# every listing can be walked page by page, entity by entity, or exported in one request
for page in client.domains.list_domains_pages(limit=100):
    ...
for domain in client.domains.list_domains_all(filter=[DomainFilter.tld.eq("com")]):
    ...
for row in client.domains.export_domains(fields=["domain_name", "expiry_date"]):
    ...

# or write the export straight to a file, unparsed
with open("domains.json", "wb") as sink:
    client.domains.export_domains_to(sink)

# every billable command can be priced without being executed. The client fills in its own
# customer; a command that names one acts for that one
command = CreateDomainCommand(registrant="mycontact", period=12)
quote = client.domains.create_domain_as_quote(domain_name="example.com", command=command)

# a command that starts a process returns a ProcessResponse: the answer as `result`, the
# process id as `process_id`, and `is_async`: True when the api accepted the command and a
# notification follows
created = client.domains.create_domain(domain_name="example.com", command=command)
if created.is_async:
    print("pending as process", created.process_id)
else:
    print(created.result.expiry_date)  # an accepted command carries no expiry date yet

# an api error raises as its type, ObjectExistsError for an ObjectExists (see Errors below)
try:
    client.domains.create_domain(domain_name="example.com", command=command)
except ObjectExistsError as error:
    print(error.data.identifier, error.process_id)

client.close()
```

Close a client with `close()` when you are done with it, or use it in a `with` block.

A command's fields go in by either spelling: `auto_renew=` or the api reference's `autoRenew=`.
The python spelling is the one a type checker and your editor's completion know.
A field the command does not have is refused, not dropped: the constructor raises pydantic's
`pydantic.ValidationError`, and `CreateDomainCommand.from_dict({...})` and `from_json` a
`ValueError` naming the key.

**A `fields` read is typed as what it returns.** `fields` takes the names of the model's
attributes, `fields=["registrant", "expiry_date"]`, typed by `DomainFields`; a name only known as
text goes in a `FieldText`. Without `fields` a read returns the full model, with `fields` its
`Sparse` model, where every attribute is optional, so mypy or pyright make you check for None.
The same holds for the `_with_http_info`, `_pages`, `_all` and `_cached` variants, and an export
row is always the `Sparse` model.

```python
domain = client.domains.get_domain(domain_name="example.com")  # Domain
sparse = client.domains.get_domain(domain_name="example.com", fields=["registrant"])  # SparseDomain
```

**One client, one customer.** The operations under `/customers/{customer}/...` act for the
client's customer and take no customer argument, and a command that carries one in its body has
it filled in. To act for another customer, build a second client.

**The api key is refused if it holds a control character.** A key read from a file or an
environment variable often ends in a newline, which cannot go into a header: the constructor
raises a `ValueError` naming the character, never the key. Strip a key you read.

**Paging is not a snapshot.** The page and entity iterators walk the listing as a series of
requests, so records created, deleted or re-ordered while you walk can come back twice or not at
all. Use them for browsing; when the result has to be complete and coherent, export instead: one
request, streamed, with nothing shifting between pages. `export_<things>` hands you typed rows
and needs `fields`; `export_<things>_to` copies the bytes into anything with a
`write(bytes)` method, such as a file opened `"wb"`, untouched and never held whole.

## Timeouts

Each request has a deadline by its kind: `read` for a GET, `write` for a command, `export` for
an export, and `connect` for making the connection. Each is the longest the api may stay silent,
not a total, so a transfer that is still arriving is never cut off. A connection that cannot be
made is tried up to three more times; a request that went out is never sent again. They default
to 60 seconds for `read`, 300 for `write`, 3600 for `export` and 10 for `connect`, and `None`
waits forever. Set them per client, in seconds:

```python
from realtimeregister import Timeouts

client = RealtimeRegisterClient(
    os.environ["RTR_API_KEY"],
    customer=os.environ["RTR_CUSTOMER"],
    timeouts=Timeouts(read=30, write=120),
)
```

and for one call with `_request_timeout=` (seconds, or a `(connect, read)` pair).

## Filtering

A listing's `filter` is a list of conditions, one query parameter each, in the order given.
Every listing has a filter class (`DomainFilter` for `list_domains`, `ProcessFilter` for
`list_processes`, ...) with one typed handle per field, and a handle has one method per operator
its field allows. Conditions on the same field may repeat:

```python
from datetime import datetime, timezone

from realtimeregister import DomainFilter, DomainStatus

listing = client.domains.list_domains(filter=[
    # domainName:not_like=a%&domainName:not_like=b%
    DomainFilter.domain_name.not_like("a%"),
    DomainFilter.domain_name.not_like("b%"),
    # expiryDate:lt=2027-01-01T00:00:00Z, sent in UTC
    DomainFilter.expiry_date.lt(datetime(2027, 1, 1, tzinfo=timezone.utc)),
    # status:in=OK,CLIENT_HOLD
    DomainFilter.status.is_in([DomainStatus.OK, DomainStatus.CLIENT_HOLD]),
    # a field the listing does not document, or a name only known as text
    DomainFilter.field("customField").eq("x"),
])
```

`order` takes the attributes the listing sorts on, a `-` in front for descending:
`order=["-expiry_date", "domain_name"]` (a `DomainOrder` value), and `OrderText("-customField")`
for one only known as text. A listing's conditions and order values fit that listing and no
other: mypy reports the rest, and the listing refuses them with a `pydantic.ValidationError`.

| field type | operators |
| --- | --- |
| text (and `<Thing>Filter.field`) | `eq` `ne` `like` `not_like` `gt` `lt` `gte` `lte` `is_in` `not_in` `is_null` `not_null` |
| number | `eq` `ne` `gt` `lt` `gte` `lte` `is_in` `not_in` `is_null` `not_null` |
| timestamp | `eq` `gt` `lt` `gte` `lte` `is_null` `not_null` |
| boolean | `eq` `ne` `is_null` `not_null` |
| enum | `eq` `ne` `like` `not_like` `is_in` `not_in` `is_null` `not_null` |

`eq` sends `field=value`, every other operator `field:operator=value`. A timestamp goes out in
UTC with a `Z` (a naive datetime is refused, see below), an enum as its value; `like`/`not_like`
take a pattern string (`%` matches any run of characters), also on an enum field.
`is_in`/`not_in` take a list and send it as one comma-separated value; `is_null`/`not_null` take
nothing. `<Thing>Filter.field` also takes numbers, booleans and dates and formats them the same
way.

A condition the api cannot carry is refused with a `ValueError` when it is built, so nothing is
sent: an `is_in`/`not_in` with an empty list, or with a value containing a comma (the api splits
on commas), and a `<Thing>Filter.field` name that is not ASCII letters only.

## Enums

An enum the api answers with is open: a value this client does not know yet, one the api added
later, reads as a member of its own instead of failing the whole answer. It keeps the value,
equals it, and goes back out as it came; `is_known` tells it apart from the members this client
lists:

```python
domain = client.domains.get_domain(domain_name="example.com")
for status in domain.status:
    if not status.is_known:
        print("a status this client does not know yet:", status.value)
```

A value you send has to be one of the members: an unknown one is refused before anything is sent.

## Dates and times

A timestamp the client sends - a command's `expiry_date`, a filter value - has to say which zone
it is in. Pass an aware `datetime`: `datetime.now(timezone.utc)`,
`datetime(2025, 1, 2, tzinfo=timezone.utc)`, or one in any other zone, which goes out with its
offset. A naive `datetime` is refused with a `ValueError` before anything is sent: the client
does not guess whether it meant UTC or your local time. Timestamps the api returns are read as
aware datetimes.

## Caching reference data

Reference data that seldom changes - TLD metadata, brand locales, countries, providers, registry
accounts, price lists, SSL products, validation categories - has a `*_cached` twin of its
operation that answers from a cache for as long as the api reference allows (a day for most,
half an hour for provider downtime windows). The plain operation always goes to the api.

```python
info = client.providers.info_tld_cached(tld="com")
info = client.providers.info_tld_cached(tld="com")  # answered from the cache, no request
```

Each client keeps its own in-memory cache, unless it is given one with `cache=`: anything with
`get(key)`, `put(key, value, ttl)` and `clear()` over strings, `ttl` a `timedelta` (the
`CacheProvider` protocol). Give several clients the same one, or put it in a shared store:

```python
from datetime import timedelta

from realtimeregister import CacheProvider


class RedisCache:
    def __init__(self, redis) -> None:
        self.redis = redis

    def get(self, key: str) -> str | None:
        value = self.redis.get(key)
        return None if value is None else value.decode()

    def put(self, key: str, value: str, ttl: timedelta) -> None:
        self.redis.set(key, value, ex=ttl)

    def clear(self) -> None:
        self.redis.flushdb()


client = RealtimeRegisterClient(
    os.environ["RTR_API_KEY"],
    customer=os.environ["RTR_CUSTOMER"],
    cache=RedisCache(redis),
)
```

The cache key starts with the api's address and the client's customer handle, so a shared store
keeps one environment's and one customer's answers apart from another's. The handle is an
identifier, not a secret: anyone who knows it can derive the key, and every api key of one
customer shares its entries. That separates customers in a store you control; it is no boundary
against someone who can already read the store. The stored value is the answer as text, so
changing a returned model does not change what the cache holds.

## Processes

The commands that start a process on the api - creating, updating, deleting, renewing,
transferring - answer with a process id, and the api answers 202 instead of 200/201 when it only
accepted the command and a notification follows. The plain method of each such command returns a
`ProcessResponse`:

| attribute | what it holds |
| --- | --- |
| `process_id` | the process id, an `int`, which the notifications and `client.processes.get_process(process_id=...)` refer to; `None` when the answer carried none |
| `is_async` | `True` when the api accepted the command (202) and a notification follows. `False` on 200/201, which does not promise the process has completed: a few commands answer 200 while it still runs |
| `result` | the answer; `None` for a command that answers without one (`ProcessResponse[None]`) |

A failed command raises, and the error carries the same `process_id`: `None` when the api refused
the request before a process existed.

Two commands answer with their status alone: `cancel_process` (200 cancelled, 202 cancellation
requested) and `retrieve_dns_zone` (200 retrieved, 202 retrieval scheduled). They return a
`ProcessResponse[None]` like any other command without a body: `process_id` is `None`, since they
send none, and `is_async` is `True` when the api only accepted the command.

Every operation also has a `*_with_http_info` variant, which returns the status code, the
response headers and the answer together. What the client builds on an operation -
`count_<things>`, `*_pages`, `*_all`, `export_<things>`, `*_cached`, `*_as_quote` - has none.

## Errors

Everything a call raises for the api is an `ApiError`. One failure is not the api's: a 2xx
answer the client cannot read as its model raises `pydantic.ValidationError`, or
`json.JSONDecodeError` when it is not JSON at all. The api answers a failure with a body
whose `type` says what went wrong (`ObjectExists`, `ValidationError`, `ProviderUnavailable`, ...),
and each type raises as an exception of its own, the type with `Error` on the end:
`ObjectExistsError`, `ProviderUnavailableError`, `BillableAcknowledgmentNeededError`, and
`ValidationApiError` for `ValidationError`, apart from pydantic's. Its body is on `error.data`,
typed per class: `ObjectExists` on an `ObjectExistsError`, `ValidationDetails` on a
`ValidationApiError`.

| on the error | what it holds |
| --- | --- |
| `data` | the error body, typed per class |
| `status`, `headers`, `body` | the http status, the response headers, the raw body |
| `process_id` | the process id of the failed call, `None` when the api failed before it created a process |

`str(error)` starts with the api's own words: `ObjectExists: Domain example.com already exists
(HTTP 400, process 5002134197)`.

The type comes from the body on any status: a registry that is down answers a command 503
`ProviderUnavailable`, which raises `ProviderUnavailableError` with the window on `error.data`.
Every status has an error too - `BadRequestError`, `UnauthorizedError`, `ForbiddenError`,
`NotFoundError`, `ConflictError`, `UnprocessableEntityError`, `ServerError` for a 5xx - and a
typed error is also the one for its status, so `except NotFoundError` catches a 404
`ObjectDoesNotExistError` as well. A type this client does not know yet raises the status error
alone (or `ApiError`), with the type and message on `data`; a body that is empty or no json
leaves `data` `None`.

```python
from realtimeregister import ApiError, ProviderUnavailableError, ValidationApiError

try:
    client.domains.create_domain(domain_name="example.com", command=command)
except ValidationApiError as error:
    print("refused:", error.data.message)
except ProviderUnavailableError as error:
    print("try again after", error.data.end_date)
except ApiError as error:  # any other api error, a type added later included
    print(error)
```

A call that gets no answer - the connection failed, or the api stayed silent past the deadline -
raises `TransportError`, an `ApiError` with no `status` (see below).

## Consenting to a charge

Some charges need explicit consent, such as a premium domain or a registrant change: without it
the api refuses the command with a `BillableAcknowledgmentNeededError` that carries a quote. To
consent, send the quote's lines back as the command's `billables`. `command_billables` makes them
from a quote, which you get before the command or from the error.

```python
from realtimeregister import BillableAcknowledgmentNeededError, UpdateDomainCommand, command_billables

# from a quote, before the command; the total is in cents
quote = client.domains.create_domain_as_quote(domain_name="example.com", command=command).quote
print(quote.currency, quote.total)
command.billables = command_billables(quote)
client.domains.create_domain(domain_name="example.com", command=command)

# or from the error
update = UpdateDomainCommand(registrant="newcontact")
try:
    client.domains.update_domain(domain_name="example.com", command=update)
except BillableAcknowledgmentNeededError as error:
    update.billables = command_billables(error.data.quote)
    client.domains.update_domain(domain_name="example.com", command=update)
```

## When a command's answer is lost

A command - POST, PUT, PATCH, DELETE - is sent once. When its answer is lost, through a
connection error or a timeout after the request went out, the call raises `TransportError` and is
not sent again: the api may already have acted on it, and a second `create_domain` or
`renew_domain` could register or charge twice. Only a connection that could not be made is tried
again, before anything was sent.

To find out whether it ran, list the processes for that object created since just before the
call:

```python
from datetime import datetime, timedelta, timezone

from realtimeregister import ProcessFilter, TransportError

sent_at = datetime.now(timezone.utc) - timedelta(minutes=1)  # allow for clock skew
try:
    client.domains.create_domain(domain_name="example.com", command=command)
except TransportError:
    found = client.processes.list_processes(filter=[
        ProcessFilter.type.eq("domain"),
        ProcessFilter.identifier.eq("example.com"),
        ProcessFilter.action.eq("create"),
        ProcessFilter.created_date.gte(sent_at),
    ])
    # a process found: the command ran, so continue from it (found.entities[0].id);
    # none: it never arrived, so sending it again is safe
```

## Logging, a proxy or a test double

`proxy` names an http proxy; without it, the client takes the proxy from the environment,
`HTTPS_PROXY` and `NO_PROXY`, as `urllib.request.getproxies` reads them. `middleware` wraps
the sending of every request: a layer takes the next send function and returns one, the
first in the list seeing a request first. A layer that does not call it answers for it with a `realtimeregister.rest.RESTResponse`, as a test
double does. Pass `_request_timeout` on as it came, as it holds the deadline, and leave retries
to reads: a layer that retries sends a command again. The `headers` it sees hold the api key.

```python
import logging

logger = logging.getLogger("rtr")


def logged(send):
    def layer(method, url, **rest):
        response = send(method, url, **rest)
        logger.info("%s %s %s", method, url, response.status)
        return response
    return layer


client = RealtimeRegisterClient(
    os.environ["RTR_API_KEY"],
    customer=os.environ["RTR_CUSTOMER"],
    proxy="http://proxy.internal:3128",
    middleware=[logged],
)
```

## IsProxy

The [IsProxy interface](https://realtimeregister.com/docs/api/isproxy/) is the fastest way to
check many domain names. It is a protocol of its own on a host of its own, so it has a client of
its own. A session stays open between calls, because opening one is what costs the time: end it
with `close()`, or leave a `with` block. It can be shared between threads.

```python
import os

from realtimeregister import IsProxy

with IsProxy("is.yoursrs.com", os.environ["RTR_API_KEY"]) as is_proxy:
    result = is_proxy.check("example", "com")
    print(result.domain, "is available" if result.is_available else "is not available")

    # these go out together, and the api answers them side by side
    is_proxy.enable("premium")
    for result in is_proxy.check_many("example", ["nl", "com", "net", "org"]):
        print(result.domain, result.status, result.extras.get("price", ""))
```

Every session is encrypted: `STARTTLS`, a certificate verified against the host, and only then
the key. A server that refuses, no session, an answer that cannot be read and a wait past the
read deadline each raise an `IsProxyConnectionError`. A status this client does not know yet is
kept as the api gives it in `status`. The `reason` function adds why a name is invalid to
`extras`, where the api gives one. The test environment is `is.yoursrs-ote.com`.

## When the api is busy

The api runs only so many of a customer's commands at the same time. When that many are running
and the short queue that waits for one of them to finish is full too, it turns the next command
away with `429 Too Many Requests`, before running it. The call raises `TooManyRequestsError`, an
`ApiError` like every api error: nothing was done and no process was started (`process_id` is
`None`), so the same call is safe to send again once one of the customer's running commands has
finished. The client neither waits nor sends again on its own, for a read either.

```python
from realtimeregister import TooManyRequestsError

try:
    client.domains.create_domain(domain_name="example.com", command=command)
except TooManyRequestsError:
    pass  # nothing ran: send it again once one of the customer's commands has finished
```

## Certificates are bytes

A certificate download returns `bytes`, which can be written to a file as they are. What they are
depends on `format`, a `CertificateFormat`: a zip archive for `ZIP` (the default), PEM text for
`CRT`, `CSR`, `PKCS7` (a PKCS#7 container), `CA_BUNDLE` and `FULLCHAIN` (the certificate followed
by its chain), and a json array for `CA`.

```python
from realtimeregister import CertificateFormat

with open("fullchain.pem", "wb") as out:
    out.write(client.ssl.download_certificate(certificate_id=1234, format=CertificateFormat.FULLCHAIN))
```

An answer that is no base64 raises `ApiValueError`. `download_certificate_with_http_info` keeps
the answer as it arrived, as `raw_data`.

## The operations

Every operation of the api is on one of the client's attributes; `help(client.domains)` lists
what one offers. The path parameters, in the order the url names them, and then the command may
be given by position; every option - the query parameters, `fields`, `_request_timeout`,
`_headers` - is keyword-only. What each operation does, which fields it takes and what it answers is in the
api reference:

<https://realtimeregister.com/docs/api/>

## Authorization

The client sends the api key in the `Authorization` header as `ApiKey <key>`: pass the plain key
as the first argument of `RealtimeRegisterClient`.

## Source

This client is generated from the API description, and published from
<https://github.com/realtimeregister/realtimeregister-sdk-python>: report issues there.
