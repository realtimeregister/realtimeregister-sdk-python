"""Realtime Register api client, for version 2.18.1 of the api."""


import warnings
from pydantic import validate_call, ConfigDict, Field, StrictFloat, StrictStr, StrictInt
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple, Union, overload
from typing_extensions import Annotated

from realtimeregister import tolerance
from pydantic import Field, StrictBool, StrictInt, StrictStr
from typing import Any, Dict, Optional
from typing_extensions import Annotated
from realtimeregister.models.acme_credentials import AcmeCredentials
from realtimeregister.models.acme_subscription import AcmeSubscription
from realtimeregister.models.acme_subscriptions_list import AcmeSubscriptionsList
from realtimeregister.models.create_acme_subscription_command import CreateACMESubscriptionCommand
from realtimeregister.models.renew_acme_subscription_command import RenewACMESubscriptionCommand
from realtimeregister.models.update_acme_subscription_command import UpdateACMESubscriptionCommand
from realtimeregister.models.acme_subscription_fields import AcmeSubscriptionFields
from realtimeregister.models.sparse_acme_subscription import SparseAcmeSubscription
from realtimeregister.models.acme_subscription_filter import AcmeSubscriptionFilter
from realtimeregister.models.acme_subscription_filter import AcmeSubscriptionCondition
from realtimeregister.models.acme_subscription_order import AcmeSubscriptionOrder
from realtimeregister.models.sparse_acme_subscriptions_list import SparseAcmeSubscriptionsList
from realtimeregister.models.acme_subscription import AcmeSubscription
from realtimeregister.models.sparse_acme_subscription import SparseAcmeSubscription

from realtimeregister.api_client import ApiClient, RequestSerialized, trim_requested  # noqa: F401 - used by operations with query parameters
from realtimeregister.api_response import ApiResponse
from realtimeregister.exceptions import ApiError, ApiValueError  # noqa: F401 - used by the listings
from realtimeregister.filters import Filter, wire_list  # noqa: F401 - used by the listings
from realtimeregister.pagination import Page, Sink, _copy_export, paginate, read_sparse, stream_entities  # noqa: F401 - used by the listings
from realtimeregister.process_response import ProcessResponse, process_response  # noqa: F401 - used by the commands that start a process
from realtimeregister.models.quote_response import QuoteResponse  # noqa: F401 - used by the quote twins


class AcmeApi:
    """The acme operations of the api: `client.acme` on a RealtimeRegisterClient."""

    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client


    @validate_call
    def create_acme_subscription(
        self,
        command: CreateACMESubscriptionCommand,
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ProcessResponse[AcmeCredentials]:
        """Create ACME Subscription

        Used to create an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/createAcmeSubscription/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param command: The CreateACMESubscriptionCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[AcmeCredentials]
        """ # noqa: E501

        _param = self._create_acme_subscription_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "AcmeCredentials",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        # a command that starts a process: the status (202 = accepted, a notification
        # follows) and the X-Process-Id travel next to the body, read off the raw
        # response because neither is in the payload. A non-2xx raises inside
        # response_deserialize, with the process id on the exception
        return process_response(
            response_data,
            self.api_client.response_deserialize(
                response_data=response_data,
                response_types_map=_response_types_map,
            ).data,
        )


    @validate_call
    def create_acme_subscription_with_http_info(
        self,
        command: CreateACMESubscriptionCommand,
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[AcmeCredentials]:
        """Create ACME Subscription

        Used to create an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/createAcmeSubscription/

        :param command: The CreateACMESubscriptionCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._create_acme_subscription_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "AcmeCredentials",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )



    @validate_call
    def create_acme_subscription_as_quote(
        self,
        command: CreateACMESubscriptionCommand,
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> QuoteResponse:
        """What create_acme_subscription would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._create_acme_subscription_serialize(
            command=command,
            _headers=_headers,
        )
        # the quote twin of the same request: the api's native `quote=true` parameter
        _method, _url, _header_params, _body, _post_params = _param
        _url += ("&" if "?" in _url else "?") + "quote=true"
        _response_data = self.api_client.call_api(
            _method, _url, _header_params, _body, _post_params,
            _request_timeout=_request_timeout,
        )
        _response_data.read()
        # A quote answers 200 whatever the command itself returns - `createDomain` is
        # 201/202, but a quote is a price, not a creation - so the success entry is the
        # quote's own status and not the operation's. The failures *are* the operation's:
        # taking only 400 and 500, as this did, left every other status the spec declares
        # untyped on the quote path and typed on the plain call, for the same request.
        _quote_types_map: Dict[str, Optional[str]] = {
            '200': "QuoteResponse",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        return self.api_client.response_deserialize(
            response_data=_response_data,
            response_types_map=_quote_types_map,
        ).data

    def _create_acme_subscription_serialize(
        self,
        command,
        _headers,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Optional[str]] = dict(_headers or {})
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        # process the query parameters
        # process the header parameters
        # process the form parameters
        # process the body parameter
        # this command carries the customer in its body; fill in the client's when the
        # caller left it unset, and never overwrite one they set themselves. On a copy: the
        # fill belongs to this request, and a command reused through a client for another
        # customer must not carry this one's
        if command is not None and getattr(command, 'customer', None) is None:
            command = command.model_copy(update={"customer": self.api_client.require_customer()})
        if command is not None:
            _body_params = command


        # set the HTTP header `Accept`
        if 'Accept' not in _header_params:
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        _default_content_type = (
            self.api_client.select_header_content_type(
                [
                    'application/json'
                ]
            )
        )
        if _default_content_type is not None:
            _header_params['Content-Type'] = _default_content_type

        # authentication setting
        _auth_settings: List[str] = [
            'ApiKeyAuth'
        ]

        return self.api_client.param_serialize(
            method='POST',
            resource_path='/ssl/acme',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=None
        )




    @validate_call
    def delete_acme_subscription(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ProcessResponse[None]:
        """Delete ACME Subscription

        Used to delete an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/deleteAcmeSubscription/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._delete_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '202': None,
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        # a command that starts a process: the status (202 = accepted, a notification
        # follows) and the X-Process-Id travel next to the body, read off the raw
        # response because neither is in the payload. A non-2xx raises inside
        # response_deserialize, with the process id on the exception
        return process_response(
            response_data,
            self.api_client.response_deserialize(
                response_data=response_data,
                response_types_map=_response_types_map,
            ).data,
        )


    @validate_call
    def delete_acme_subscription_with_http_info(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[None]:
        """Delete ACME Subscription

        Used to delete an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/deleteAcmeSubscription/

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._delete_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '202': None,
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )



    def _delete_acme_subscription_serialize(
        self,
        acme_subscription_id,
        _headers,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Optional[str]] = dict(_headers or {})
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if acme_subscription_id is not None:
            _path_params['acmeSubscriptionId'] = acme_subscription_id
        # process the query parameters
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if 'Accept' not in _header_params:
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ApiKeyAuth'
        ]

        return self.api_client.param_serialize(
            method='DELETE',
            resource_path='/ssl/acme/{acmeSubscriptionId}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=None
        )




    @overload
    def get_acme_subscription(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        fields: None = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> AcmeSubscription: ...

    @overload
    def get_acme_subscription(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        fields: Sequence[AcmeSubscriptionFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseAcmeSubscription: ...

    @overload
    def get_acme_subscription(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[AcmeSubscription, SparseAcmeSubscription]: ...

    @validate_call
    def get_acme_subscription(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[AcmeSubscription, SparseAcmeSubscription]:
        """Get

        Used to get information about an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/getAcmeSubscription/

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "AcmeSubscription",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseAcmeSubscription" if _code.startswith("2") and _type is not None else _type
                for _code, _type in _response_types_map.items()
            }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
            trimmed=trim_requested({ 'fields': fields }),
        ).data


    @overload
    def get_acme_subscription_with_http_info(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        fields: None = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[AcmeSubscription]: ...

    @overload
    def get_acme_subscription_with_http_info(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        fields: Sequence[AcmeSubscriptionFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseAcmeSubscription]: ...

    @overload
    def get_acme_subscription_with_http_info(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[AcmeSubscription], ApiResponse[SparseAcmeSubscription]]: ...

    @validate_call
    def get_acme_subscription_with_http_info(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[AcmeSubscription], ApiResponse[SparseAcmeSubscription]]:
        """Get

        Used to get information about an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/getAcmeSubscription/

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "AcmeSubscription",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseAcmeSubscription" if _code.startswith("2") and _type is not None else _type
                for _code, _type in _response_types_map.items()
            }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
            trimmed=trim_requested({ 'fields': fields }),
        )



    def _get_acme_subscription_serialize(
        self,
        acme_subscription_id,
        fields,
        _headers,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Optional[str]] = dict(_headers or {})
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if acme_subscription_id is not None:
            _path_params['acmeSubscriptionId'] = acme_subscription_id
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.acme_subscription_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "AcmeSubscriptionFields")))
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if 'Accept' not in _header_params:
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ApiKeyAuth'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/ssl/acme/{acmeSubscriptionId}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=None
        )




    @overload
    def list_acme_subscriptions(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: None = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> AcmeSubscriptionsList: ...

    @overload
    def list_acme_subscriptions(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[AcmeSubscriptionFields],
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseAcmeSubscriptionsList: ...

    @overload
    def list_acme_subscriptions(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[AcmeSubscriptionsList, SparseAcmeSubscriptionsList]: ...

    @validate_call
    def list_acme_subscriptions(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[AcmeSubscriptionsList, SparseAcmeSubscriptionsList]:
        """List ACME Subscriptions

        Used to list and search ACME subscriptions.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name          | Type                | Sortable |
        | ------------- | ------------------- | -------- |
        | id            | Integer             | ✓        |
        | domainNames   | List <String> |          |
        | product       | String              | ✓        |
        | organization  | String              | ✓        |
        | postalCode    | String              | ✓        |
        | city          | String              | ✓        |
        | state         | String              | ✓        |
        | address       | String              | ✓        |
        | status        | Enum                | ✓        |
        | country       | String              | ✓        |
        | expiryDate    | Timestamp           | ✓        |
        | createdDate   | Timestamp           | ✓        |
        | updatedDate   | Timestamp           | ✓        |
        | period        | Integer             | ✓        |
        | directoryUrl  | String              | ✓        |
        | autoRenew     | Boolean             | ✓        |
        | orgValidUntil | Timestamp           | ✓        |

        API reference: https://realtimeregister.com/docs/api/acme/listAcmeSubscriptions/

        :param filter: The conditions to select entities by, each made by a handle of
            AcmeSubscriptionFilter, whose `field(name)` takes any other field. Every
            condition is one query parameter, in the order given, and conditions on the same
            field may repeat.
        :param order: The field to use for ordering, default differs per listing. When prefixed with a minus sign ("-") ordering will be descending. To order by multiple fields, pass them as a comma separated list ("order=-createdDate,domainName"); they are applied in the order they appear. For backwards compatibility the parameter may also be repeated ("order=-createdDate&order=domainName").
        :param offset: The offset to start at
        :param limit: The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param q: Generic search over all fields
        :param total: The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._list_acme_subscriptions_serialize(
            filter=filter,
            order=order,
            offset=offset,
            limit=limit,
            fields=fields,
            q=q,
            total=total,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "AcmeSubscriptionsList",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseAcmeSubscriptionsList" if _code.startswith("2") and _type is not None else _type
                for _code, _type in _response_types_map.items()
            }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
            trimmed=trim_requested({ 'filter': filter, 'order': order, 'offset': offset, 'limit': limit, 'fields': fields, 'q': q, 'total': total }),
        ).data


    @overload
    def list_acme_subscriptions_with_http_info(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: None = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[AcmeSubscriptionsList]: ...

    @overload
    def list_acme_subscriptions_with_http_info(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[AcmeSubscriptionFields],
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseAcmeSubscriptionsList]: ...

    @overload
    def list_acme_subscriptions_with_http_info(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[AcmeSubscriptionsList], ApiResponse[SparseAcmeSubscriptionsList]]: ...

    @validate_call
    def list_acme_subscriptions_with_http_info(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[AcmeSubscriptionsList], ApiResponse[SparseAcmeSubscriptionsList]]:
        """List ACME Subscriptions

        Used to list and search ACME subscriptions.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name          | Type                | Sortable |
        | ------------- | ------------------- | -------- |
        | id            | Integer             | ✓        |
        | domainNames   | List <String> |          |
        | product       | String              | ✓        |
        | organization  | String              | ✓        |
        | postalCode    | String              | ✓        |
        | city          | String              | ✓        |
        | state         | String              | ✓        |
        | address       | String              | ✓        |
        | status        | Enum                | ✓        |
        | country       | String              | ✓        |
        | expiryDate    | Timestamp           | ✓        |
        | createdDate   | Timestamp           | ✓        |
        | updatedDate   | Timestamp           | ✓        |
        | period        | Integer             | ✓        |
        | directoryUrl  | String              | ✓        |
        | autoRenew     | Boolean             | ✓        |
        | orgValidUntil | Timestamp           | ✓        |

        API reference: https://realtimeregister.com/docs/api/acme/listAcmeSubscriptions/

        :param filter: The conditions to select entities by, each made by a handle of
            AcmeSubscriptionFilter, whose `field(name)` takes any other field. Every
            condition is one query parameter, in the order given, and conditions on the same
            field may repeat.
        :param order: The field to use for ordering, default differs per listing. When prefixed with a minus sign ("-") ordering will be descending. To order by multiple fields, pass them as a comma separated list ("order=-createdDate,domainName"); they are applied in the order they appear. For backwards compatibility the parameter may also be repeated ("order=-createdDate&order=domainName").
        :param offset: The offset to start at
        :param limit: The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param q: Generic search over all fields
        :param total: The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._list_acme_subscriptions_serialize(
            filter=filter,
            order=order,
            offset=offset,
            limit=limit,
            fields=fields,
            q=q,
            total=total,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "AcmeSubscriptionsList",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseAcmeSubscriptionsList" if _code.startswith("2") and _type is not None else _type
                for _code, _type in _response_types_map.items()
            }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
            trimmed=trim_requested({ 'filter': filter, 'order': order, 'offset': offset, 'limit': limit, 'fields': fields, 'q': q, 'total': total }),
        )



    def count_acme_subscriptions(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        q: Optional[StrictStr] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> int:
        """How many records list_acme_subscriptions matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_acme_subscriptions(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_acme_subscriptions: the api's answer to a count holds no total")
        return total

    @overload
    def list_acme_subscriptions_pages(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: None = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Iterator[Page[AcmeSubscriptionsList, AcmeSubscription]]: ...

    @overload
    def list_acme_subscriptions_pages(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[AcmeSubscriptionFields],
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Iterator[Page[SparseAcmeSubscriptionsList, SparseAcmeSubscription]]: ...

    @overload
    def list_acme_subscriptions_pages(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Iterator[Page[AcmeSubscriptionsList, AcmeSubscription]], Iterator[Page[SparseAcmeSubscriptionsList, SparseAcmeSubscription]]]: ...

    @validate_call
    def list_acme_subscriptions_pages(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Iterator[Page[AcmeSubscriptionsList, AcmeSubscription]], Iterator[Page[SparseAcmeSubscriptionsList, SparseAcmeSubscription]]]:
        """Every page of list_acme_subscriptions, each fetched as the one before it is done.

        The same arguments as list_acme_subscriptions; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_acme_subscriptions reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_acme_subscriptions,
            filter=filter,
            order=order,
            offset=offset,
            limit=limit,
            fields=fields,
            q=q,
            total=total,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )

    @overload
    def list_acme_subscriptions_all(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: None = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Iterator[AcmeSubscription]: ...

    @overload
    def list_acme_subscriptions_all(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[AcmeSubscriptionFields],
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Iterator[SparseAcmeSubscription]: ...

    @overload
    def list_acme_subscriptions_all(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Iterator[Union[AcmeSubscription, SparseAcmeSubscription]]: ...

    @validate_call
    def list_acme_subscriptions_all(
        self,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        total: Annotated[Optional[StrictBool], Field(description="The default is to return a total count of all matched entities in the result, if this is not necessary it can be omitted with this flag. This will result in a speed improvement")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Iterator[Union[AcmeSubscription, SparseAcmeSubscription]]:
        """Every record of list_acme_subscriptions: the records of list_acme_subscriptions_pages, one after the other."""
        for _page in self.list_acme_subscriptions_pages(
            filter=filter,
            order=order,
            offset=offset,
            limit=limit,
            fields=fields,
            q=q,
            total=total,
            _request_timeout=_request_timeout,
            _headers=_headers,
        ):
            yield from _page

    @validate_call
    def export_acme_subscriptions(
        self,
        fields: Sequence[AcmeSubscriptionFields],
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Iterator[SparseAcmeSubscription]:
        """Every record list_acme_subscriptions matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_acme_subscriptions requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseAcmeSubscription]:
            _response_data = self._export_acme_subscriptions_send(
                filter=filter,
                order=order,
                fields=fields,
                q=q,
                _request_timeout=_request_timeout,
                _headers=_headers,
            )
            # the body is never held whole: records are parsed off the byte stream one at
            # a time (see pagination.stream_entities)
            for _entity in stream_entities(_response_data.response):
                # a read, so an enum value this client has not heard of is tolerated here
                # exactly as it is in a plain response - and only here, not in the
                # caller's loop body while the record is handed over
                with tolerance.tolerant_enums():
                    _record = read_sparse(SparseAcmeSubscription, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_acme_subscriptions_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[AcmeSubscriptionCondition]] = None,
        order: Optional[Sequence[AcmeSubscriptionOrder]] = None,
        fields: Optional[Sequence[AcmeSubscriptionFields]] = None,
        q: Annotated[Optional[StrictStr], Field(description="Generic search over all fields")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _chunk_size: StrictInt = 65536,
    ) -> int:
        """Writes the export of list_acme_subscriptions into `sink` as the api sends it.

        The request of `export_acme_subscriptions`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_acme_subscriptions_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_acme_subscriptions_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_acme_subscriptions_serialize(
            filter=filter,
            order=order,
            offset=None,
            limit=None,
            fields=fields,
            q=q,
            total=None,
            _headers=_headers,
        )
        _url += ("&" if "?" in _url else "?") + "export=true"
        _response_types_map: Dict[str, Optional[str]] = {
            '200': "AcmeSubscriptionsList",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        # one request carrying every matching record, so it gets the export deadline
        # rather than the read one
        _response_data = self.api_client.call_api(
            _method, _url, _header_params, _body, _post_params,
            _request_timeout=(
                _request_timeout if _request_timeout is not None
                else self.api_client.timeouts.for_export()
            ),
        )
        if not 200 <= _response_data.status <= 299:
            _response_data.read()
            # raises the same typed error the listing would
            self.api_client.response_deserialize(response_data=_response_data, response_types_map=_response_types_map)
        return _response_data

    def _list_acme_subscriptions_serialize(
        self,
        filter,
        order,
        offset,
        limit,
        fields,
        q,
        total,
        _headers,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Optional[str]] = dict(_headers or {})
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        # process the query parameters
        if filter is not None:
            # the listing's conditions (filters.py): one query parameter each, in the order
            # given, so a field may repeat - `domainName:not_like=a%&domainName:not_like=b%`
            _query_params.extend((_condition.key, _condition.value) for _condition in filter)
        # the api's values in the order given, comma separated: the form the api documents
        if order is not None:
            from realtimeregister.models.acme_subscription_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "AcmeSubscriptionOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.acme_subscription_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "AcmeSubscriptionFields")))
        if q is not None:
            
            _query_params.append(('q', q))
            
        if total is not None:
            
            _query_params.append(('total', total))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if 'Accept' not in _header_params:
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ApiKeyAuth'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/ssl/acme',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=None
        )




    @validate_call
    def recreate_acme_credentials(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> AcmeCredentials:
        """Recreate/Get ACME credentials

        Used to retrieve ACME subscription credentials for the subscription in case they are lost. For Sectigo the existing credentials are returned, for other brands new credentials are created and the old are invalidated.

        API reference: https://realtimeregister.com/docs/api/acme/recreateAcmeCredentials/

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._recreate_acme_credentials_serialize(
            acme_subscription_id=acme_subscription_id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "AcmeCredentials",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    def recreate_acme_credentials_with_http_info(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[AcmeCredentials]:
        """Recreate/Get ACME credentials

        Used to retrieve ACME subscription credentials for the subscription in case they are lost. For Sectigo the existing credentials are returned, for other brands new credentials are created and the old are invalidated.

        API reference: https://realtimeregister.com/docs/api/acme/recreateAcmeCredentials/

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._recreate_acme_credentials_serialize(
            acme_subscription_id=acme_subscription_id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "AcmeCredentials",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )



    def _recreate_acme_credentials_serialize(
        self,
        acme_subscription_id,
        _headers,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Optional[str]] = dict(_headers or {})
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if acme_subscription_id is not None:
            _path_params['acmeSubscriptionId'] = acme_subscription_id
        # process the query parameters
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if 'Accept' not in _header_params:
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ApiKeyAuth'
        ]

        return self.api_client.param_serialize(
            method='POST',
            resource_path='/ssl/acme/{acmeSubscriptionId}/credentials',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=None
        )




    @validate_call
    def renew_acme_subscription(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        command: RenewACMESubscriptionCommand,
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ProcessResponse[None]:
        """Renew ACME Subscription

        Used to renew an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/renewAcmeSubscription/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param command: The RenewACMESubscriptionCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._renew_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        # a command that starts a process: the status (202 = accepted, a notification
        # follows) and the X-Process-Id travel next to the body, read off the raw
        # response because neither is in the payload. A non-2xx raises inside
        # response_deserialize, with the process id on the exception
        return process_response(
            response_data,
            self.api_client.response_deserialize(
                response_data=response_data,
                response_types_map=_response_types_map,
            ).data,
        )


    @validate_call
    def renew_acme_subscription_with_http_info(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        command: RenewACMESubscriptionCommand,
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[None]:
        """Renew ACME Subscription

        Used to renew an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/renewAcmeSubscription/

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param command: The RenewACMESubscriptionCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._renew_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )



    @validate_call
    def renew_acme_subscription_as_quote(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        command: RenewACMESubscriptionCommand,
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> QuoteResponse:
        """What renew_acme_subscription would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._renew_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            command=command,
            _headers=_headers,
        )
        # the quote twin of the same request: the api's native `quote=true` parameter
        _method, _url, _header_params, _body, _post_params = _param
        _url += ("&" if "?" in _url else "?") + "quote=true"
        _response_data = self.api_client.call_api(
            _method, _url, _header_params, _body, _post_params,
            _request_timeout=_request_timeout,
        )
        _response_data.read()
        # A quote answers 200 whatever the command itself returns - `createDomain` is
        # 201/202, but a quote is a price, not a creation - so the success entry is the
        # quote's own status and not the operation's. The failures *are* the operation's:
        # taking only 400 and 500, as this did, left every other status the spec declares
        # untyped on the quote path and typed on the plain call, for the same request.
        _quote_types_map: Dict[str, Optional[str]] = {
            '200': "QuoteResponse",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        return self.api_client.response_deserialize(
            response_data=_response_data,
            response_types_map=_quote_types_map,
        ).data

    def _renew_acme_subscription_serialize(
        self,
        acme_subscription_id,
        command,
        _headers,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Optional[str]] = dict(_headers or {})
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if acme_subscription_id is not None:
            _path_params['acmeSubscriptionId'] = acme_subscription_id
        # process the query parameters
        # process the header parameters
        # process the form parameters
        # process the body parameter
        if command is not None:
            _body_params = command


        # set the HTTP header `Accept`
        if 'Accept' not in _header_params:
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        _default_content_type = (
            self.api_client.select_header_content_type(
                [
                    'application/json'
                ]
            )
        )
        if _default_content_type is not None:
            _header_params['Content-Type'] = _default_content_type

        # authentication setting
        _auth_settings: List[str] = [
            'ApiKeyAuth'
        ]

        return self.api_client.param_serialize(
            method='POST',
            resource_path='/ssl/acme/{acmeSubscriptionId}/renew',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=None
        )




    @validate_call
    def update_acme_subscription(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        command: UpdateACMESubscriptionCommand,
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ProcessResponse[None]:
        """Update ACME Subscription

        Used to update an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/updateAcmeSubscription/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param command: The UpdateACMESubscriptionCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._update_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '202': None,
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        # a command that starts a process: the status (202 = accepted, a notification
        # follows) and the X-Process-Id travel next to the body, read off the raw
        # response because neither is in the payload. A non-2xx raises inside
        # response_deserialize, with the process id on the exception
        return process_response(
            response_data,
            self.api_client.response_deserialize(
                response_data=response_data,
                response_types_map=_response_types_map,
            ).data,
        )


    @validate_call
    def update_acme_subscription_with_http_info(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        command: UpdateACMESubscriptionCommand,
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[None]:
        """Update ACME Subscription

        Used to update an ACME subscription

        API reference: https://realtimeregister.com/docs/api/acme/updateAcmeSubscription/

        :param acme_subscription_id: The ID of the ACME subscription (required)
        :param command: The UpdateACMESubscriptionCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._update_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '202': None,
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )



    @validate_call
    def update_acme_subscription_as_quote(
        self,
        acme_subscription_id: Annotated[StrictInt, Field(description="The ID of the ACME subscription")],
        command: UpdateACMESubscriptionCommand,
        *,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> QuoteResponse:
        """What update_acme_subscription would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._update_acme_subscription_serialize(
            acme_subscription_id=acme_subscription_id,
            command=command,
            _headers=_headers,
        )
        # the quote twin of the same request: the api's native `quote=true` parameter
        _method, _url, _header_params, _body, _post_params = _param
        _url += ("&" if "?" in _url else "?") + "quote=true"
        _response_data = self.api_client.call_api(
            _method, _url, _header_params, _body, _post_params,
            _request_timeout=_request_timeout,
        )
        _response_data.read()
        # A quote answers 200 whatever the command itself returns - `createDomain` is
        # 201/202, but a quote is a price, not a creation - so the success entry is the
        # quote's own status and not the operation's. The failures *are* the operation's:
        # taking only 400 and 500, as this did, left every other status the spec declares
        # untyped on the quote path and typed on the plain call, for the same request.
        _quote_types_map: Dict[str, Optional[str]] = {
            '200': "QuoteResponse",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
            '429': None,
        }
        return self.api_client.response_deserialize(
            response_data=_response_data,
            response_types_map=_quote_types_map,
        ).data

    def _update_acme_subscription_serialize(
        self,
        acme_subscription_id,
        command,
        _headers,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Optional[str]] = dict(_headers or {})
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if acme_subscription_id is not None:
            _path_params['acmeSubscriptionId'] = acme_subscription_id
        # process the query parameters
        # process the header parameters
        # process the form parameters
        # process the body parameter
        if command is not None:
            _body_params = command


        # set the HTTP header `Accept`
        if 'Accept' not in _header_params:
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        _default_content_type = (
            self.api_client.select_header_content_type(
                [
                    'application/json'
                ]
            )
        )
        if _default_content_type is not None:
            _header_params['Content-Type'] = _default_content_type

        # authentication setting
        _auth_settings: List[str] = [
            'ApiKeyAuth'
        ]

        return self.api_client.param_serialize(
            method='POST',
            resource_path='/ssl/acme/{acmeSubscriptionId}/update',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=None
        )


