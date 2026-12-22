"""Realtime Register api client, for version 2.18.0 of the api."""


import warnings
from pydantic import validate_call, ConfigDict, Field, StrictFloat, StrictStr, StrictInt
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple, Union, overload
from typing_extensions import Annotated

from realtimeregister import tolerance
from pydantic import Field, StrictBool, StrictInt, StrictStr
from typing import Any, Dict, Optional
from typing_extensions import Annotated
from realtimeregister.models.check_domain_response import CheckDomainResponse
from realtimeregister.models.create_domain_command import CreateDomainCommand
from realtimeregister.models.create_domain_response import CreateDomainResponse
from realtimeregister.models.dns_zone import DnsZone
from realtimeregister.models.domain import Domain
from realtimeregister.models.domain_info import DomainInfo
from realtimeregister.models.domain_response import DomainResponse
from realtimeregister.models.domains_list import DomainsList
from realtimeregister.models.incoming_transfer_domain_command import IncomingTransferDomainCommand
from realtimeregister.models.push_transfer_domain_command import PushTransferDomainCommand
from realtimeregister.models.recursive_type import RecursiveType
from realtimeregister.models.renew_domain_command import RenewDomainCommand
from realtimeregister.models.restore_domain_command import RestoreDomainCommand
from realtimeregister.models.transfer_action import TransferAction
from realtimeregister.models.transfer_domain_response import TransferDomainResponse
from realtimeregister.models.update_domain_command import UpdateDomainCommand
from realtimeregister.models.update_zone_command import UpdateZoneCommand
from realtimeregister.models.domain_fields import DomainFields
from realtimeregister.models.sparse_domain import SparseDomain
from realtimeregister.models.domain_filter import DomainFilter
from realtimeregister.models.domain_filter import DomainCondition
from realtimeregister.models.domain_order import DomainOrder
from realtimeregister.models.sparse_domains_list import SparseDomainsList
from realtimeregister.models.domain import Domain
from realtimeregister.models.sparse_domain import SparseDomain

from realtimeregister.api_client import ApiClient, RequestSerialized, trim_requested  # noqa: F401 - used by operations with query parameters
from realtimeregister.api_response import ApiResponse
from realtimeregister.exceptions import ApiError, ApiValueError  # noqa: F401 - used by the listings
from realtimeregister.filters import Filter, wire_list  # noqa: F401 - used by the listings
from realtimeregister.pagination import Page, Sink, _copy_export, paginate, read_sparse, stream_entities  # noqa: F401 - used by the listings
from realtimeregister.process_response import ProcessResponse, process_response  # noqa: F401 - used by the commands that start a process
from realtimeregister.models.quote_response import QuoteResponse  # noqa: F401 - used by the quote twins


class DomainsApi:
    """The domains operations of the api: `client.domains` on a RealtimeRegisterClient."""

    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client


    @validate_call
    def authorize_domain_transfer(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        process_id: Annotated[StrictInt, Field(description="Process ID of the transfer")],
        action: Annotated[TransferAction, Field(description="The action")],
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
        """Transfer authorization

        Used to approve or reject a domain transfer

        API reference: https://realtimeregister.com/docs/api/domains/authorizeDomainTransfer/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param domain_name: The domain name (required)
        :param process_id: Process ID of the transfer (required)
        :param action: The action (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._authorize_domain_transfer_serialize(
            domain_name=domain_name,
            process_id=process_id,
            action=action,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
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
    def authorize_domain_transfer_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        process_id: Annotated[StrictInt, Field(description="Process ID of the transfer")],
        action: Annotated[TransferAction, Field(description="The action")],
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
        """Transfer authorization

        Used to approve or reject a domain transfer

        API reference: https://realtimeregister.com/docs/api/domains/authorizeDomainTransfer/

        :param domain_name: The domain name (required)
        :param process_id: Process ID of the transfer (required)
        :param action: The action (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._authorize_domain_transfer_serialize(
            domain_name=domain_name,
            process_id=process_id,
            action=action,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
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



    def _authorize_domain_transfer_serialize(
        self,
        domain_name,
        process_id,
        action,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
        if process_id is not None:
            _path_params['processId'] = process_id
        if action is not None:
            _path_params['action'] = action.value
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
            resource_path='/domains/{domainName}/transfer/{processId}/{action}',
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
    def check_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        language_code: Annotated[Optional[Annotated[str, Field(min_length=1, strict=True, max_length=10)]], Field(description="For IDN domains, the TLD specific language code for the domain name")] = None,
        renew_price: Annotated[Optional[StrictBool], Field(description="If true, for available premium domains include a renewal price alongside the acquisition price")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> CheckDomainResponse:
        """Check Domain Availability

        Used to check availability of a domain name

        API reference: https://realtimeregister.com/docs/api/domains/checkDomain/

        :param domain_name: The domain name (required)
        :param language_code: For IDN domains, the TLD specific language code for the domain name
        :param renew_price: If true, for available premium domains include a renewal price alongside the acquisition price
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._check_domain_serialize(
            domain_name=domain_name,
            language_code=language_code,
            renew_price=renew_price,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "CheckDomainResponse",
            '503': "ProviderUnavailable",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
            trimmed=trim_requested({ 'languageCode': language_code, 'renewPrice': renew_price }),
        ).data


    @validate_call
    def check_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        language_code: Annotated[Optional[Annotated[str, Field(min_length=1, strict=True, max_length=10)]], Field(description="For IDN domains, the TLD specific language code for the domain name")] = None,
        renew_price: Annotated[Optional[StrictBool], Field(description="If true, for available premium domains include a renewal price alongside the acquisition price")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[CheckDomainResponse]:
        """Check Domain Availability

        Used to check availability of a domain name

        API reference: https://realtimeregister.com/docs/api/domains/checkDomain/

        :param domain_name: The domain name (required)
        :param language_code: For IDN domains, the TLD specific language code for the domain name
        :param renew_price: If true, for available premium domains include a renewal price alongside the acquisition price
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._check_domain_serialize(
            domain_name=domain_name,
            language_code=language_code,
            renew_price=renew_price,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "CheckDomainResponse",
            '503': "ProviderUnavailable",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
            trimmed=trim_requested({ 'languageCode': language_code, 'renewPrice': renew_price }),
        )



    def _check_domain_serialize(
        self,
        domain_name,
        language_code,
        renew_price,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
        # process the query parameters
        if language_code is not None:
            
            _query_params.append(('languageCode', language_code))
            
        if renew_price is not None:
            
            _query_params.append(('renewPrice', renew_price))
            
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
            resource_path='/domains/{domainName}/check',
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
    def create_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: CreateDomainCommand,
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
    ) -> ProcessResponse[CreateDomainResponse]:
        """Create Domain

        Used to register a new domain name

        For more information about DNS zone operations and the interactions with domains see our
        [Knowledge Base](https://kb.realtimeregister.com/article/355-dns-zones).

        API reference: https://realtimeregister.com/docs/api/domains/createDomain/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param domain_name: The domain name (required)
        :param command: The CreateDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[CreateDomainResponse]
        """ # noqa: E501

        _param = self._create_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CreateDomainResponse",
            '202': "CreateDomainResponse",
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
    def create_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: CreateDomainCommand,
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
    ) -> ApiResponse[CreateDomainResponse]:
        """Create Domain

        Used to register a new domain name

        For more information about DNS zone operations and the interactions with domains see our
        [Knowledge Base](https://kb.realtimeregister.com/article/355-dns-zones).

        API reference: https://realtimeregister.com/docs/api/domains/createDomain/

        :param domain_name: The domain name (required)
        :param command: The CreateDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._create_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CreateDomainResponse",
            '202': "CreateDomainResponse",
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
    def create_domain_as_quote(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: CreateDomainCommand,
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
        """What create_domain would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._create_domain_serialize(
            domain_name=domain_name,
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

    def _create_domain_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            resource_path='/domains/{domainName}',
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
    def delete_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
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
    ) -> ProcessResponse[DomainResponse]:
        """Delete Domain

        Used to delete a domain

        API reference: https://realtimeregister.com/docs/api/domains/deleteDomain/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param domain_name: The domain name (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[DomainResponse]
        """ # noqa: E501

        _param = self._delete_domain_serialize(
            domain_name=domain_name,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainResponse",
            '202': "DomainResponse",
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
    def delete_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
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
    ) -> ApiResponse[DomainResponse]:
        """Delete Domain

        Used to delete a domain

        API reference: https://realtimeregister.com/docs/api/domains/deleteDomain/

        :param domain_name: The domain name (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._delete_domain_serialize(
            domain_name=domain_name,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainResponse",
            '202': "DomainResponse",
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



    def _delete_domain_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            resource_path='/domains/{domainName}',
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
    def get_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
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
    ) -> Domain: ...

    @overload
    def get_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        fields: Sequence[DomainFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseDomain: ...

    @overload
    def get_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        fields: Optional[Sequence[DomainFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Domain, SparseDomain]: ...

    @validate_call
    def get_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        fields: Optional[Sequence[DomainFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Domain, SparseDomain]:
        """Get domain

        The response fields marked with _Gateway_ are only available on gateway accounts and only for users with the `VIEW_REGISTRY_ACCOUNT` permission.

        API reference: https://realtimeregister.com/docs/api/domains/getDomain/

        :param domain_name: The domain name (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_domain_serialize(
            domain_name=domain_name,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Domain",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDomain" if _code.startswith("2") and _type is not None else _type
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
    def get_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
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
    ) -> ApiResponse[Domain]: ...

    @overload
    def get_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        fields: Sequence[DomainFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseDomain]: ...

    @overload
    def get_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        fields: Optional[Sequence[DomainFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Domain], ApiResponse[SparseDomain]]: ...

    @validate_call
    def get_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        fields: Optional[Sequence[DomainFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Domain], ApiResponse[SparseDomain]]:
        """Get domain

        The response fields marked with _Gateway_ are only available on gateway accounts and only for users with the `VIEW_REGISTRY_ACCOUNT` permission.

        API reference: https://realtimeregister.com/docs/api/domains/getDomain/

        :param domain_name: The domain name (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_domain_serialize(
            domain_name=domain_name,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Domain",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDomain" if _code.startswith("2") and _type is not None else _type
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



    def _get_domain_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.domain_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "DomainFields")))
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
            resource_path='/domains/{domainName}',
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
    def get_domain_transfer_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        process_id: Annotated[StrictInt, Field(description="Process ID of the transfer")],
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
    ) -> TransferDomainResponse:
        """Get domain transfer information

        Used to get the status of a domain transfer. Omit the process ID (use the variant of this call without it) to retrieve the most recent transfer for the domain.

        API reference: https://realtimeregister.com/docs/api/domains/getDomainTransferInfo/

        :param domain_name: The domain name (required)
        :param process_id: Process ID of the transfer (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_domain_transfer_info_serialize(
            domain_name=domain_name,
            process_id=process_id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TransferDomainResponse",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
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
    def get_domain_transfer_info_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        process_id: Annotated[StrictInt, Field(description="Process ID of the transfer")],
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
    ) -> ApiResponse[TransferDomainResponse]:
        """Get domain transfer information

        Used to get the status of a domain transfer. Omit the process ID (use the variant of this call without it) to retrieve the most recent transfer for the domain.

        API reference: https://realtimeregister.com/docs/api/domains/getDomainTransferInfo/

        :param domain_name: The domain name (required)
        :param process_id: Process ID of the transfer (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_domain_transfer_info_serialize(
            domain_name=domain_name,
            process_id=process_id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TransferDomainResponse",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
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



    def _get_domain_transfer_info_serialize(
        self,
        domain_name,
        process_id,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
        if process_id is not None:
            _path_params['processId'] = process_id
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
            method='GET',
            resource_path='/domains/{domainName}/transfer/{processId}',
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
    def get_domain_zone(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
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
    ) -> DnsZone:
        """Get domain DNS zone

        Used to get the managed DNS zone of a domain, without having to look up the ID of the zone

        API reference: https://realtimeregister.com/docs/api/domains/getDomainZone/

        :param domain_name: The domain name (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_domain_zone_serialize(
            domain_name=domain_name,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DnsZone",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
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
    def get_domain_zone_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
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
    ) -> ApiResponse[DnsZone]:
        """Get domain DNS zone

        Used to get the managed DNS zone of a domain, without having to look up the ID of the zone

        API reference: https://realtimeregister.com/docs/api/domains/getDomainZone/

        :param domain_name: The domain name (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_domain_zone_serialize(
            domain_name=domain_name,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DnsZone",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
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



    def _get_domain_zone_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            method='GET',
            resource_path='/domains/{domainName}/zone',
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
    def get_latest_domain_transfer_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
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
    ) -> TransferDomainResponse:
        """Get domain transfer information

        Used to get the status of a domain transfer. This variant returns the most recent transfer for the domain; to retrieve a specific one, use the variant that takes a process ID.

        API reference: https://realtimeregister.com/docs/api/domains/getLatestDomainTransferInfo/

        :param domain_name: The domain name (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_latest_domain_transfer_info_serialize(
            domain_name=domain_name,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TransferDomainResponse",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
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
    def get_latest_domain_transfer_info_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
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
    ) -> ApiResponse[TransferDomainResponse]:
        """Get domain transfer information

        Used to get the status of a domain transfer. This variant returns the most recent transfer for the domain; to retrieve a specific one, use the variant that takes a process ID.

        API reference: https://realtimeregister.com/docs/api/domains/getLatestDomainTransferInfo/

        :param domain_name: The domain name (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_latest_domain_transfer_info_serialize(
            domain_name=domain_name,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TransferDomainResponse",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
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



    def _get_latest_domain_transfer_info_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            method='GET',
            resource_path='/domains/{domainName}/transfer',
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
    def info_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        authcode: Annotated[Optional[Annotated[str, Field(strict=True, max_length=64)]], Field(description="The auth code for a domain name when checking an external domain")] = None,
        type: Annotated[Optional[RecursiveType], Field(description="The recursion type for recursive registry calls.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> DomainInfo:
        """Info Domain

        Info domain call at registry of a domain name.

        API reference: https://realtimeregister.com/docs/api/domains/infoDomain/

        :param domain_name: The domain name (required)
        :param authcode: The auth code for a domain name when checking an external domain
        :param type: The recursion type for recursive registry calls.
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._info_domain_serialize(
            domain_name=domain_name,
            authcode=authcode,
            type=type,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainInfo",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
            trimmed=trim_requested({ 'authcode': authcode, 'type': type }),
        ).data


    @validate_call
    def info_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        authcode: Annotated[Optional[Annotated[str, Field(strict=True, max_length=64)]], Field(description="The auth code for a domain name when checking an external domain")] = None,
        type: Annotated[Optional[RecursiveType], Field(description="The recursion type for recursive registry calls.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[DomainInfo]:
        """Info Domain

        Info domain call at registry of a domain name.

        API reference: https://realtimeregister.com/docs/api/domains/infoDomain/

        :param domain_name: The domain name (required)
        :param authcode: The auth code for a domain name when checking an external domain
        :param type: The recursion type for recursive registry calls.
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._info_domain_serialize(
            domain_name=domain_name,
            authcode=authcode,
            type=type,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainInfo",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        response_data = self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
            trimmed=trim_requested({ 'authcode': authcode, 'type': type }),
        )



    def _info_domain_serialize(
        self,
        domain_name,
        authcode,
        type,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
        # process the query parameters
        if authcode is not None:
            
            _query_params.append(('authcode', authcode))
            
        if type is not None:
            
            _query_params.append(('type', type.value))
            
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
            resource_path='/domains/{domainName}/info',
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
    def list_domains(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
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
    ) -> DomainsList: ...

    @overload
    def list_domains(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DomainFields],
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
    ) -> SparseDomainsList: ...

    @overload
    def list_domains(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DomainFields]] = None,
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
    ) -> Union[DomainsList, SparseDomainsList]: ...

    @validate_call
    def list_domains(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DomainFields]] = None,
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
    ) -> Union[DomainsList, SparseDomainsList]:
        """List domains

        The response fields marked with _Gateway_ are only available on gateway accounts and only for users with the
        `VIEW_REGISTRY_ACCOUNT` permission.

        The request parameters are expected in the generic listing request format, available filter and order fields are listed
        below.

        | Name            | Type                | Sortable |
        | --------------- | ------------------- | -------- |
        | domainName      | String              | ✓        |
        | createdDate     | Timestamp           | ✓        |
        | updatedDate     | Timestamp           | ✓        |
        | expiryDate      | Timestamp           | ✓        |
        | registrant      | String              | ✓        |
        | brand           | String              | ✓        |
        | autoRenew       | Boolean             | ✓        |
        | childHosts      | List <String> |          |
        | languageCode    | String              | ✓        |
        | ns              | List <String> |          |
        | publicKey       | List <String> |          |
        | status          | List <Enum>   |          |
        | admin           | String              |          |
        | billing         | String              |          |
        | tech            | String              |          |
        | dnsSec          | Boolean             |          |
        | privacyProtect  | Boolean             |          |
        | premium         | Boolean             |          |
        | gateway         | Boolean             |          |
        | tld             | String              | ✓        |
        | sld             | String              | ✓        |
        | autoRenewPeriod | Integer             |          |
        | registryAccount | String              | ✓        |
        | registry        | String              | ✓        |
        | zone            | Enum                | ✓        |
        | template        | String              | ✓        |

        API reference: https://realtimeregister.com/docs/api/domains/listDomains/

        :param filter: The conditions to select entities by, each made by a handle of
            DomainFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_domains_serialize(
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
            '200': "DomainsList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDomainsList" if _code.startswith("2") and _type is not None else _type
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
    def list_domains_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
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
    ) -> ApiResponse[DomainsList]: ...

    @overload
    def list_domains_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DomainFields],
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
    ) -> ApiResponse[SparseDomainsList]: ...

    @overload
    def list_domains_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DomainFields]] = None,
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
    ) -> Union[ApiResponse[DomainsList], ApiResponse[SparseDomainsList]]: ...

    @validate_call
    def list_domains_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DomainFields]] = None,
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
    ) -> Union[ApiResponse[DomainsList], ApiResponse[SparseDomainsList]]:
        """List domains

        The response fields marked with _Gateway_ are only available on gateway accounts and only for users with the
        `VIEW_REGISTRY_ACCOUNT` permission.

        The request parameters are expected in the generic listing request format, available filter and order fields are listed
        below.

        | Name            | Type                | Sortable |
        | --------------- | ------------------- | -------- |
        | domainName      | String              | ✓        |
        | createdDate     | Timestamp           | ✓        |
        | updatedDate     | Timestamp           | ✓        |
        | expiryDate      | Timestamp           | ✓        |
        | registrant      | String              | ✓        |
        | brand           | String              | ✓        |
        | autoRenew       | Boolean             | ✓        |
        | childHosts      | List <String> |          |
        | languageCode    | String              | ✓        |
        | ns              | List <String> |          |
        | publicKey       | List <String> |          |
        | status          | List <Enum>   |          |
        | admin           | String              |          |
        | billing         | String              |          |
        | tech            | String              |          |
        | dnsSec          | Boolean             |          |
        | privacyProtect  | Boolean             |          |
        | premium         | Boolean             |          |
        | gateway         | Boolean             |          |
        | tld             | String              | ✓        |
        | sld             | String              | ✓        |
        | autoRenewPeriod | Integer             |          |
        | registryAccount | String              | ✓        |
        | registry        | String              | ✓        |
        | zone            | Enum                | ✓        |
        | template        | String              | ✓        |

        API reference: https://realtimeregister.com/docs/api/domains/listDomains/

        :param filter: The conditions to select entities by, each made by a handle of
            DomainFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_domains_serialize(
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
            '200': "DomainsList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDomainsList" if _code.startswith("2") and _type is not None else _type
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



    def count_domains(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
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
        """How many records list_domains matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_domains(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_domains: the api's answer to a count holds no total")
        return total

    @overload
    def list_domains_pages(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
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
    ) -> Iterator[Page[DomainsList, Domain]]: ...

    @overload
    def list_domains_pages(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DomainFields],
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
    ) -> Iterator[Page[SparseDomainsList, SparseDomain]]: ...

    @overload
    def list_domains_pages(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DomainFields]] = None,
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
    ) -> Union[Iterator[Page[DomainsList, Domain]], Iterator[Page[SparseDomainsList, SparseDomain]]]: ...

    @validate_call
    def list_domains_pages(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DomainFields]] = None,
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
    ) -> Union[Iterator[Page[DomainsList, Domain]], Iterator[Page[SparseDomainsList, SparseDomain]]]:
        """Every page of list_domains, each fetched as the one before it is done.

        The same arguments as list_domains; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_domains reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_domains,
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
    def list_domains_all(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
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
    ) -> Iterator[Domain]: ...

    @overload
    def list_domains_all(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DomainFields],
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
    ) -> Iterator[SparseDomain]: ...

    @overload
    def list_domains_all(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DomainFields]] = None,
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
    ) -> Iterator[Union[Domain, SparseDomain]]: ...

    @validate_call
    def list_domains_all(
        self,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DomainFields]] = None,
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
    ) -> Iterator[Union[Domain, SparseDomain]]:
        """Every record of list_domains: the records of list_domains_pages, one after the other."""
        for _page in self.list_domains_pages(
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
    def export_domains(
        self,
        fields: Sequence[DomainFields],
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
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
    ) -> Iterator[SparseDomain]:
        """Every record list_domains matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_domains requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseDomain]:
            _response_data = self._export_domains_send(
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
                    _record = read_sparse(SparseDomain, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_domains_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[DomainCondition]] = None,
        order: Optional[Sequence[DomainOrder]] = None,
        fields: Optional[Sequence[DomainFields]] = None,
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
        """Writes the export of list_domains into `sink` as the api sends it.

        The request of `export_domains`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_domains_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_domains_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_domains_serialize(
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
            '200': "DomainsList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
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

    def _list_domains_serialize(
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
            from realtimeregister.models.domain_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "DomainOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.domain_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "DomainFields")))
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
            resource_path='/domains',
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
    def push_transfer_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: PushTransferDomainCommand,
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
    ) -> ProcessResponse[TransferDomainResponse]:
        """Push transfer domain

        Used to initiate a push transfer of a domain

        API reference: https://realtimeregister.com/docs/api/domains/pushTransferDomain/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param domain_name: The domain name (required)
        :param command: The PushTransferDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[TransferDomainResponse]
        """ # noqa: E501

        _param = self._push_transfer_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TransferDomainResponse",
            '202': "TransferDomainResponse",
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
    def push_transfer_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: PushTransferDomainCommand,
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
    ) -> ApiResponse[TransferDomainResponse]:
        """Push transfer domain

        Used to initiate a push transfer of a domain

        API reference: https://realtimeregister.com/docs/api/domains/pushTransferDomain/

        :param domain_name: The domain name (required)
        :param command: The PushTransferDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._push_transfer_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TransferDomainResponse",
            '202': "TransferDomainResponse",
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



    def _push_transfer_domain_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            resource_path='/domains/{domainName}/transfer/push',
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
    def renew_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: RenewDomainCommand,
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
    ) -> ProcessResponse[DomainResponse]:
        """Renew Domain

        Used to renew a domain

        API reference: https://realtimeregister.com/docs/api/domains/renewDomain/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param domain_name: The domain name (required)
        :param command: The RenewDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[DomainResponse]
        """ # noqa: E501

        _param = self._renew_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainResponse",
            '202': "DomainResponse",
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
    def renew_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: RenewDomainCommand,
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
    ) -> ApiResponse[DomainResponse]:
        """Renew Domain

        Used to renew a domain

        API reference: https://realtimeregister.com/docs/api/domains/renewDomain/

        :param domain_name: The domain name (required)
        :param command: The RenewDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._renew_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainResponse",
            '202': "DomainResponse",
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
    def renew_domain_as_quote(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: RenewDomainCommand,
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
        """What renew_domain would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._renew_domain_serialize(
            domain_name=domain_name,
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

    def _renew_domain_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            resource_path='/domains/{domainName}/renew',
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
    def restore_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: RestoreDomainCommand,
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
    ) -> ProcessResponse[DomainResponse]:
        """Restore Domain

        Used to restore a domain

        API reference: https://realtimeregister.com/docs/api/domains/restoreDomain/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param domain_name: The domain name (required)
        :param command: The RestoreDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[DomainResponse]
        """ # noqa: E501

        _param = self._restore_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainResponse",
            '202': "DomainResponse",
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
    def restore_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: RestoreDomainCommand,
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
    ) -> ApiResponse[DomainResponse]:
        """Restore Domain

        Used to restore a domain

        API reference: https://realtimeregister.com/docs/api/domains/restoreDomain/

        :param domain_name: The domain name (required)
        :param command: The RestoreDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._restore_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainResponse",
            '202': "DomainResponse",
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
    def restore_domain_as_quote(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: RestoreDomainCommand,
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
        """What restore_domain would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._restore_domain_serialize(
            domain_name=domain_name,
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

    def _restore_domain_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            resource_path='/domains/{domainName}/restore',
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
    def transfer_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: IncomingTransferDomainCommand,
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
    ) -> ProcessResponse[TransferDomainResponse]:
        """Transfer Domain

        Used to transfer a domain name to your account

        API reference: https://realtimeregister.com/docs/api/domains/transferDomain/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param domain_name: The domain name (required)
        :param command: The IncomingTransferDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[TransferDomainResponse]
        """ # noqa: E501

        _param = self._transfer_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TransferDomainResponse",
            '202': "TransferDomainResponse",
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
    def transfer_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: IncomingTransferDomainCommand,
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
    ) -> ApiResponse[TransferDomainResponse]:
        """Transfer Domain

        Used to transfer a domain name to your account

        API reference: https://realtimeregister.com/docs/api/domains/transferDomain/

        :param domain_name: The domain name (required)
        :param command: The IncomingTransferDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._transfer_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TransferDomainResponse",
            '202': "TransferDomainResponse",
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
    def transfer_domain_as_quote(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: IncomingTransferDomainCommand,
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
        """What transfer_domain would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._transfer_domain_serialize(
            domain_name=domain_name,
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

    def _transfer_domain_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            resource_path='/domains/{domainName}/transfer',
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
    def update_domain(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: UpdateDomainCommand,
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
    ) -> ProcessResponse[DomainResponse]:
        """Update Domain

        Used to update a domain name. Only specified fields are updated, to remove an optional field specify it as empty.

        API reference: https://realtimeregister.com/docs/api/domains/updateDomain/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param domain_name: The domain name (required)
        :param command: The UpdateDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[DomainResponse]
        """ # noqa: E501

        _param = self._update_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainResponse",
            '202': "DomainResponse",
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
    def update_domain_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: UpdateDomainCommand,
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
    ) -> ApiResponse[DomainResponse]:
        """Update Domain

        Used to update a domain name. Only specified fields are updated, to remove an optional field specify it as empty.

        API reference: https://realtimeregister.com/docs/api/domains/updateDomain/

        :param domain_name: The domain name (required)
        :param command: The UpdateDomainCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._update_domain_serialize(
            domain_name=domain_name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DomainResponse",
            '202': "DomainResponse",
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
    def update_domain_as_quote(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: UpdateDomainCommand,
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
        """What update_domain would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._update_domain_serialize(
            domain_name=domain_name,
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

    def _update_domain_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            resource_path='/domains/{domainName}/update',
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
    def update_domain_zone(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: UpdateZoneCommand,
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
        """Update domain DNS zone

        Used to update the managed DNS zone of a domain, without having to look up the ID of the zone. Behaves the same as updating the DNS zone by its ID.

        API reference: https://realtimeregister.com/docs/api/domains/updateDomainZone/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param domain_name: The domain name (required)
        :param command: The UpdateZoneCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._update_domain_zone_serialize(
            domain_name=domain_name,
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
    def update_domain_zone_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        command: UpdateZoneCommand,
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
        """Update domain DNS zone

        Used to update the managed DNS zone of a domain, without having to look up the ID of the zone. Behaves the same as updating the DNS zone by its ID.

        API reference: https://realtimeregister.com/docs/api/domains/updateDomainZone/

        :param domain_name: The domain name (required)
        :param command: The UpdateZoneCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._update_domain_zone_serialize(
            domain_name=domain_name,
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



    def _update_domain_zone_serialize(
        self,
        domain_name,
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
        if domain_name is not None:
            _path_params['domainName'] = domain_name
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
            resource_path='/domains/{domainName}/zone/update',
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


