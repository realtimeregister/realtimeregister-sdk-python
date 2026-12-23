"""Realtime Register api client, for version 2.18.1 of the api."""


import warnings
from pydantic import validate_call, ConfigDict, Field, StrictFloat, StrictStr, StrictInt
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple, Union, overload
from typing_extensions import Annotated

from realtimeregister import tolerance
from pydantic import Field, StrictBool, StrictInt, StrictStr
from typing import Any, Dict, Optional
from typing_extensions import Annotated
from realtimeregister.models.create_dns_zone_response import CreateDnsZoneResponse
from realtimeregister.models.create_template_command import CreateTemplateCommand
from realtimeregister.models.create_zone_command import CreateZoneCommand
from realtimeregister.models.dns_template import DnsTemplate
from realtimeregister.models.dns_templates_list import DnsTemplatesList
from realtimeregister.models.dns_zone import DnsZone
from realtimeregister.models.dns_zone_stats import DnsZoneStats
from realtimeregister.models.dns_zones_list import DnsZonesList
from realtimeregister.models.update_template_command import UpdateTemplateCommand
from realtimeregister.models.update_zone_command import UpdateZoneCommand
from realtimeregister.models.sparse_dns_template import SparseDnsTemplate
from realtimeregister.models.sparse_dns_zone import SparseDnsZone
from realtimeregister.models.dns_zone_stats_fields import DnsZoneStatsFields
from realtimeregister.models.sparse_dns_zone_stats import SparseDnsZoneStats
from realtimeregister.models.dns_template_filter import DnsTemplateFilter
from realtimeregister.models.dns_template_filter import DnsTemplateCondition
from realtimeregister.models.dns_template_order import DnsTemplateOrder
from realtimeregister.models.dns_template_fields import DnsTemplateFields
from realtimeregister.models.sparse_dns_templates_list import SparseDnsTemplatesList
from realtimeregister.models.dns_template import DnsTemplate
from realtimeregister.models.sparse_dns_template import SparseDnsTemplate
from realtimeregister.models.dns_zone_filter import DnsZoneFilter
from realtimeregister.models.dns_zone_filter import DnsZoneCondition
from realtimeregister.models.dns_zone_order import DnsZoneOrder
from realtimeregister.models.dns_zone_fields import DnsZoneFields
from realtimeregister.models.sparse_dns_zones_list import SparseDnsZonesList
from realtimeregister.models.dns_zone import DnsZone
from realtimeregister.models.sparse_dns_zone import SparseDnsZone

from realtimeregister.api_client import ApiClient, RequestSerialized, trim_requested  # noqa: F401 - used by operations with query parameters
from realtimeregister.api_response import ApiResponse
from realtimeregister.exceptions import ApiError, ApiValueError  # noqa: F401 - used by the listings
from realtimeregister.filters import Filter, wire_list  # noqa: F401 - used by the listings
from realtimeregister.pagination import Page, Sink, _copy_export, paginate, read_sparse, stream_entities  # noqa: F401 - used by the listings
from realtimeregister.process_response import ProcessResponse, process_response  # noqa: F401 - used by the commands that start a process
from realtimeregister.models.quote_response import QuoteResponse  # noqa: F401 - used by the quote twins


class DnsApi:
    """The dns operations of the api: `client.dns` on a RealtimeRegisterClient."""

    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client


    @validate_call
    def ack_ds_update(
        self,
        process_id: Annotated[StrictInt, Field(description="The process ID")],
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
    ) -> None:
        """Acknowledge DS update

        Used to notify the DNS service the DS record / Key Data has been updated at the domain provider and the key rollover can continue. Only applicable to unmanaged zones.

        API reference: https://realtimeregister.com/docs/api/dns/ackDsUpdate/

        :param process_id: The process ID (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._ack_ds_update_serialize(
            process_id=process_id,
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
        ).data


    @validate_call
    def ack_ds_update_with_http_info(
        self,
        process_id: Annotated[StrictInt, Field(description="The process ID")],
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
        """Acknowledge DS update

        Used to notify the DNS service the DS record / Key Data has been updated at the domain provider and the key rollover can continue. Only applicable to unmanaged zones.

        API reference: https://realtimeregister.com/docs/api/dns/ackDsUpdate/

        :param process_id: The process ID (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._ack_ds_update_serialize(
            process_id=process_id,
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



    def _ack_ds_update_serialize(
        self,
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
            method='POST',
            resource_path='/processes/{processId}/ack-ds-update',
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
    def create_dns_template(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        command: CreateTemplateCommand,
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
        """Create DNS template

        Used to create a DNS template.

        DNS templates are used as a template of DNS-records to create/update Premium or Basic DNS-zones when creating/updating
        domains with a Premium or Basic DNS-zone.

        API reference: https://realtimeregister.com/docs/api/dns/createDnsTemplate/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param name: The name of the template (required)
        :param command: The CreateTemplateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._create_dns_template_serialize(
            name=name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': None,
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
    def create_dns_template_with_http_info(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        command: CreateTemplateCommand,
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
        """Create DNS template

        Used to create a DNS template.

        DNS templates are used as a template of DNS-records to create/update Premium or Basic DNS-zones when creating/updating
        domains with a Premium or Basic DNS-zone.

        API reference: https://realtimeregister.com/docs/api/dns/createDnsTemplate/

        :param name: The name of the template (required)
        :param command: The CreateTemplateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._create_dns_template_serialize(
            name=name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': None,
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



    def _create_dns_template_serialize(
        self,
        name,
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
        # the customer is client-level configuration, not an argument: the parameter was
        # lifted out of the signature and the `{customer}` segment is filled in here, so
        # percent-encoding stays the generated serializer's job
        _path_params['customer'] = self.api_client.require_customer()
        if name is not None:
            _path_params['name'] = name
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
            resource_path='/customers/{customer}/dnstemplates/{name}',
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
    def create_dns_zone(
        self,
        command: CreateZoneCommand,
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
    ) -> ProcessResponse[CreateDnsZoneResponse]:
        """Create DNS zone

        Used to create an unmanaged DNS zone, only one zone can exist per service. If a zone exists for the specified service that is pending deletion, the existing zone is removed immediately in order to allow the creation of the new zone.

        For a description of the different DNS services and their capabilities, see our
        [Knowledge Base](https://kb.realtimeregister.com/article/355-dns-zones).

        API reference: https://realtimeregister.com/docs/api/dns/createDnsZone/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param command: The CreateZoneCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[CreateDnsZoneResponse]
        """ # noqa: E501

        _param = self._create_dns_zone_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CreateDnsZoneResponse",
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
    def create_dns_zone_with_http_info(
        self,
        command: CreateZoneCommand,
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
    ) -> ApiResponse[CreateDnsZoneResponse]:
        """Create DNS zone

        Used to create an unmanaged DNS zone, only one zone can exist per service. If a zone exists for the specified service that is pending deletion, the existing zone is removed immediately in order to allow the creation of the new zone.

        For a description of the different DNS services and their capabilities, see our
        [Knowledge Base](https://kb.realtimeregister.com/article/355-dns-zones).

        API reference: https://realtimeregister.com/docs/api/dns/createDnsZone/

        :param command: The CreateZoneCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._create_dns_zone_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CreateDnsZoneResponse",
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



    def _create_dns_zone_serialize(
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
            resource_path='/dns/zones',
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
    def delete_dns_template(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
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
        """Delete DNS template

        Used to delete a DNS template

        API reference: https://realtimeregister.com/docs/api/dns/deleteDnsTemplate/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param name: The name of the template (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._delete_dns_template_serialize(
            name=name,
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
    def delete_dns_template_with_http_info(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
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
        """Delete DNS template

        Used to delete a DNS template

        API reference: https://realtimeregister.com/docs/api/dns/deleteDnsTemplate/

        :param name: The name of the template (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._delete_dns_template_serialize(
            name=name,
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



    def _delete_dns_template_serialize(
        self,
        name,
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
        # the customer is client-level configuration, not an argument: the parameter was
        # lifted out of the signature and the `{customer}` segment is filled in here, so
        # percent-encoding stays the generated serializer's job
        _path_params['customer'] = self.api_client.require_customer()
        if name is not None:
            _path_params['name'] = name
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
            resource_path='/customers/{customer}/dnstemplates/{name}',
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
    def delete_dns_zone(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
        """Delete DNS zone

        Used to delete a DNS zone.

        Managed zones can only be removed through [domain update](/docs/api/domains/updateDomain/)
        and are automatically removed when the domain is deleted or transferred out.

        API reference: https://realtimeregister.com/docs/api/dns/deleteDnsZone/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param zone_id: The DNS zone ID (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._delete_dns_zone_serialize(
            zone_id=zone_id,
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
    def delete_dns_zone_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
        """Delete DNS zone

        Used to delete a DNS zone.

        Managed zones can only be removed through [domain update](/docs/api/domains/updateDomain/)
        and are automatically removed when the domain is deleted or transferred out.

        API reference: https://realtimeregister.com/docs/api/dns/deleteDnsZone/

        :param zone_id: The DNS zone ID (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._delete_dns_zone_serialize(
            zone_id=zone_id,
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



    def _delete_dns_zone_serialize(
        self,
        zone_id,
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
        if zone_id is not None:
            _path_params['zoneId'] = zone_id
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
            resource_path='/dns/zones/{zoneId}',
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
    def get_dns_template(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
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
    ) -> DnsTemplate: ...

    @overload
    def get_dns_template(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        *,
        fields: Sequence[DnsTemplateFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseDnsTemplate: ...

    @overload
    def get_dns_template(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        *,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[DnsTemplate, SparseDnsTemplate]: ...

    @validate_call
    def get_dns_template(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        *,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[DnsTemplate, SparseDnsTemplate]:
        """Get template

        Used to get a template

        API reference: https://realtimeregister.com/docs/api/dns/getDnsTemplate/

        :param name: The name of the template (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_dns_template_serialize(
            name=name,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DnsTemplate",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsTemplate" if _code.startswith("2") and _type is not None else _type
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
    def get_dns_template_with_http_info(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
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
    ) -> ApiResponse[DnsTemplate]: ...

    @overload
    def get_dns_template_with_http_info(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        *,
        fields: Sequence[DnsTemplateFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseDnsTemplate]: ...

    @overload
    def get_dns_template_with_http_info(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        *,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[DnsTemplate], ApiResponse[SparseDnsTemplate]]: ...

    @validate_call
    def get_dns_template_with_http_info(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        *,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[DnsTemplate], ApiResponse[SparseDnsTemplate]]:
        """Get template

        Used to get a template

        API reference: https://realtimeregister.com/docs/api/dns/getDnsTemplate/

        :param name: The name of the template (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_dns_template_serialize(
            name=name,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DnsTemplate",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsTemplate" if _code.startswith("2") and _type is not None else _type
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



    def _get_dns_template_serialize(
        self,
        name,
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
        # the customer is client-level configuration, not an argument: the parameter was
        # lifted out of the signature and the `{customer}` segment is filled in here, so
        # percent-encoding stays the generated serializer's job
        _path_params['customer'] = self.api_client.require_customer()
        if name is not None:
            _path_params['name'] = name
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.dns_template_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "DnsTemplateFields")))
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
            resource_path='/customers/{customer}/dnstemplates/{name}',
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
    def get_dns_zone(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
    ) -> DnsZone: ...

    @overload
    def get_dns_zone(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Sequence[DnsZoneFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseDnsZone: ...

    @overload
    def get_dns_zone(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Optional[Sequence[DnsZoneFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[DnsZone, SparseDnsZone]: ...

    @validate_call
    def get_dns_zone(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Optional[Sequence[DnsZoneFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[DnsZone, SparseDnsZone]:
        """Get DNS zone

        Used to get a DNS zone. For managed zones this call is also available on the url `/domains/{domainName}/zone`.

        API reference: https://realtimeregister.com/docs/api/dns/getDnsZone/

        :param zone_id: The DNS zone ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_dns_zone_serialize(
            zone_id=zone_id,
            fields=fields,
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
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsZone" if _code.startswith("2") and _type is not None else _type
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
    def get_dns_zone_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
    ) -> ApiResponse[DnsZone]: ...

    @overload
    def get_dns_zone_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Sequence[DnsZoneFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseDnsZone]: ...

    @overload
    def get_dns_zone_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Optional[Sequence[DnsZoneFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[DnsZone], ApiResponse[SparseDnsZone]]: ...

    @validate_call
    def get_dns_zone_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Optional[Sequence[DnsZoneFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[DnsZone], ApiResponse[SparseDnsZone]]:
        """Get DNS zone

        Used to get a DNS zone. For managed zones this call is also available on the url `/domains/{domainName}/zone`.

        API reference: https://realtimeregister.com/docs/api/dns/getDnsZone/

        :param zone_id: The DNS zone ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_dns_zone_serialize(
            zone_id=zone_id,
            fields=fields,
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
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsZone" if _code.startswith("2") and _type is not None else _type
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



    def _get_dns_zone_serialize(
        self,
        zone_id,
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
        if zone_id is not None:
            _path_params['zoneId'] = zone_id
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.dns_zone_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "DnsZoneFields")))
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
            resource_path='/dns/zones/{zoneId}',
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
    def get_dns_zone_statistics(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
    ) -> DnsZoneStats: ...

    @overload
    def get_dns_zone_statistics(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Sequence[DnsZoneStatsFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseDnsZoneStats: ...

    @overload
    def get_dns_zone_statistics(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Optional[Sequence[DnsZoneStatsFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[DnsZoneStats, SparseDnsZoneStats]: ...

    @validate_call
    def get_dns_zone_statistics(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Optional[Sequence[DnsZoneStatsFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[DnsZoneStats, SparseDnsZoneStats]:
        """Get DNS zone statistics

        Used to get DNS zone statistics

        API reference: https://realtimeregister.com/docs/api/dns/getDnsZoneStatistics/

        :param zone_id: The DNS zone ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_dns_zone_statistics_serialize(
            zone_id=zone_id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DnsZoneStats",
            '404': None,
            '403': None,
            '503': "ProviderUnavailable",
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsZoneStats" if _code.startswith("2") and _type is not None else _type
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
    def get_dns_zone_statistics_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
    ) -> ApiResponse[DnsZoneStats]: ...

    @overload
    def get_dns_zone_statistics_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Sequence[DnsZoneStatsFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseDnsZoneStats]: ...

    @overload
    def get_dns_zone_statistics_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Optional[Sequence[DnsZoneStatsFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[DnsZoneStats], ApiResponse[SparseDnsZoneStats]]: ...

    @validate_call
    def get_dns_zone_statistics_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
        *,
        fields: Optional[Sequence[DnsZoneStatsFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[DnsZoneStats], ApiResponse[SparseDnsZoneStats]]:
        """Get DNS zone statistics

        Used to get DNS zone statistics

        API reference: https://realtimeregister.com/docs/api/dns/getDnsZoneStatistics/

        :param zone_id: The DNS zone ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_dns_zone_statistics_serialize(
            zone_id=zone_id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DnsZoneStats",
            '404': None,
            '403': None,
            '503': "ProviderUnavailable",
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsZoneStats" if _code.startswith("2") and _type is not None else _type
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



    def _get_dns_zone_statistics_serialize(
        self,
        zone_id,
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
        if zone_id is not None:
            _path_params['zoneId'] = zone_id
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.dns_zone_stats_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "DnsZoneStatsFields")))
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
            resource_path='/dns/zones/{zoneId}/stats',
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
    def key_rollover_dns_zone(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
    ) -> None:
        """Request a key rollover for a DNSSEC signed zone

        Request a key rollover for a DNSSEC signed zone. Normally this is initiated by the DNS service when necessary, this call can however be used to initiate the process to test your key rollover automation for unmanaged zones.

        API reference: https://realtimeregister.com/docs/api/dns/keyRolloverDnsZone/

        :param zone_id: The DNS zone ID (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._key_rollover_dns_zone_serialize(
            zone_id=zone_id,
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
        ).data


    @validate_call
    def key_rollover_dns_zone_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
        """Request a key rollover for a DNSSEC signed zone

        Request a key rollover for a DNSSEC signed zone. Normally this is initiated by the DNS service when necessary, this call can however be used to initiate the process to test your key rollover automation for unmanaged zones.

        API reference: https://realtimeregister.com/docs/api/dns/keyRolloverDnsZone/

        :param zone_id: The DNS zone ID (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._key_rollover_dns_zone_serialize(
            zone_id=zone_id,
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



    def _key_rollover_dns_zone_serialize(
        self,
        zone_id,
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
        if zone_id is not None:
            _path_params['zoneId'] = zone_id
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
            resource_path='/dns/zones/{zoneId}/key-rollover',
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
    def list_dns_templates(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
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
    ) -> DnsTemplatesList: ...

    @overload
    def list_dns_templates(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DnsTemplateFields],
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
    ) -> SparseDnsTemplatesList: ...

    @overload
    def list_dns_templates(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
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
    ) -> Union[DnsTemplatesList, SparseDnsTemplatesList]: ...

    @validate_call
    def list_dns_templates(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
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
    ) -> Union[DnsTemplatesList, SparseDnsTemplatesList]:
        """List templates

        Used to list and search templates.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name        | Type      | Sortable |
        | ----------- | --------- | -------- |
        | name        | String    | ✓        |
        | createdDate | Timestamp | ✓        |
        | updatedDate | Timestamp | ✓        |

        API reference: https://realtimeregister.com/docs/api/dns/listDnsTemplates/

        :param filter: The conditions to select entities by, each made by a handle of
            DnsTemplateFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_dns_templates_serialize(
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
            '200': "DnsTemplatesList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsTemplatesList" if _code.startswith("2") and _type is not None else _type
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
    def list_dns_templates_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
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
    ) -> ApiResponse[DnsTemplatesList]: ...

    @overload
    def list_dns_templates_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DnsTemplateFields],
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
    ) -> ApiResponse[SparseDnsTemplatesList]: ...

    @overload
    def list_dns_templates_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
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
    ) -> Union[ApiResponse[DnsTemplatesList], ApiResponse[SparseDnsTemplatesList]]: ...

    @validate_call
    def list_dns_templates_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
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
    ) -> Union[ApiResponse[DnsTemplatesList], ApiResponse[SparseDnsTemplatesList]]:
        """List templates

        Used to list and search templates.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name        | Type      | Sortable |
        | ----------- | --------- | -------- |
        | name        | String    | ✓        |
        | createdDate | Timestamp | ✓        |
        | updatedDate | Timestamp | ✓        |

        API reference: https://realtimeregister.com/docs/api/dns/listDnsTemplates/

        :param filter: The conditions to select entities by, each made by a handle of
            DnsTemplateFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_dns_templates_serialize(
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
            '200': "DnsTemplatesList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsTemplatesList" if _code.startswith("2") and _type is not None else _type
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



    def count_dns_templates(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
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
        """How many records list_dns_templates matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_dns_templates(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_dns_templates: the api's answer to a count holds no total")
        return total

    @overload
    def list_dns_templates_pages(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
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
    ) -> Iterator[Page[DnsTemplatesList, DnsTemplate]]: ...

    @overload
    def list_dns_templates_pages(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DnsTemplateFields],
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
    ) -> Iterator[Page[SparseDnsTemplatesList, SparseDnsTemplate]]: ...

    @overload
    def list_dns_templates_pages(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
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
    ) -> Union[Iterator[Page[DnsTemplatesList, DnsTemplate]], Iterator[Page[SparseDnsTemplatesList, SparseDnsTemplate]]]: ...

    @validate_call
    def list_dns_templates_pages(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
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
    ) -> Union[Iterator[Page[DnsTemplatesList, DnsTemplate]], Iterator[Page[SparseDnsTemplatesList, SparseDnsTemplate]]]:
        """Every page of list_dns_templates, each fetched as the one before it is done.

        The same arguments as list_dns_templates; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_dns_templates reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_dns_templates,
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
    def list_dns_templates_all(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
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
    ) -> Iterator[DnsTemplate]: ...

    @overload
    def list_dns_templates_all(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DnsTemplateFields],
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
    ) -> Iterator[SparseDnsTemplate]: ...

    @overload
    def list_dns_templates_all(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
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
    ) -> Iterator[Union[DnsTemplate, SparseDnsTemplate]]: ...

    @validate_call
    def list_dns_templates_all(
        self,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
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
    ) -> Iterator[Union[DnsTemplate, SparseDnsTemplate]]:
        """Every record of list_dns_templates: the records of list_dns_templates_pages, one after the other."""
        for _page in self.list_dns_templates_pages(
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
    def export_dns_templates(
        self,
        fields: Sequence[DnsTemplateFields],
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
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
    ) -> Iterator[SparseDnsTemplate]:
        """Every record list_dns_templates matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_dns_templates requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseDnsTemplate]:
            _response_data = self._export_dns_templates_send(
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
                    _record = read_sparse(SparseDnsTemplate, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_dns_templates_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[DnsTemplateCondition]] = None,
        order: Optional[Sequence[DnsTemplateOrder]] = None,
        fields: Optional[Sequence[DnsTemplateFields]] = None,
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
        """Writes the export of list_dns_templates into `sink` as the api sends it.

        The request of `export_dns_templates`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_dns_templates_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_dns_templates_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_dns_templates_serialize(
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
            '200': "DnsTemplatesList",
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

    def _list_dns_templates_serialize(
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
        # the customer is client-level configuration, not an argument: the parameter was
        # lifted out of the signature and the `{customer}` segment is filled in here, so
        # percent-encoding stays the generated serializer's job
        _path_params['customer'] = self.api_client.require_customer()
        # process the query parameters
        if filter is not None:
            # the listing's conditions (filters.py): one query parameter each, in the order
            # given, so a field may repeat - `domainName:not_like=a%&domainName:not_like=b%`
            _query_params.extend((_condition.key, _condition.value) for _condition in filter)
        # the api's values in the order given, comma separated: the form the api documents
        if order is not None:
            from realtimeregister.models.dns_template_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "DnsTemplateOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.dns_template_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "DnsTemplateFields")))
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
            resource_path='/customers/{customer}/dnstemplates',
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
    def list_dns_zones(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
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
    ) -> DnsZonesList: ...

    @overload
    def list_dns_zones(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DnsZoneFields],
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
    ) -> SparseDnsZonesList: ...

    @overload
    def list_dns_zones(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsZoneFields]] = None,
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
    ) -> Union[DnsZonesList, SparseDnsZonesList]: ...

    @validate_call
    def list_dns_zones(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsZoneFields]] = None,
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
    ) -> Union[DnsZonesList, SparseDnsZonesList]:
        """List DNS zones

        Used to list and search DNS zones.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name         | Type                | Sortable |
        | ------------ | ------------------- | -------- |
        | id           | Integer             | ✓        |
        | name         | String              | ✓        |
        | createdDate  | Timestamp           | ✓        |
        | updatedDate  | Timestamp           | ✓        |
        | deletionDate | Timestamp           | ✓        |
        | service      | Enum                | ✓        |
        | template     | String              | ✓        |
        | master       | String              | ✓        |
        | dnssec       | Boolean             | ✓        |
        | ns           | List <String> |          |
        | managed      | Boolean             | ✓        |
        | content      | List <String> |          |
        | publicKey    | List <String> |          |

        API reference: https://realtimeregister.com/docs/api/dns/listDnsZones/

        :param filter: The conditions to select entities by, each made by a handle of
            DnsZoneFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_dns_zones_serialize(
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
            '200': "DnsZonesList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsZonesList" if _code.startswith("2") and _type is not None else _type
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
    def list_dns_zones_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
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
    ) -> ApiResponse[DnsZonesList]: ...

    @overload
    def list_dns_zones_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DnsZoneFields],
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
    ) -> ApiResponse[SparseDnsZonesList]: ...

    @overload
    def list_dns_zones_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsZoneFields]] = None,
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
    ) -> Union[ApiResponse[DnsZonesList], ApiResponse[SparseDnsZonesList]]: ...

    @validate_call
    def list_dns_zones_with_http_info(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsZoneFields]] = None,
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
    ) -> Union[ApiResponse[DnsZonesList], ApiResponse[SparseDnsZonesList]]:
        """List DNS zones

        Used to list and search DNS zones.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name         | Type                | Sortable |
        | ------------ | ------------------- | -------- |
        | id           | Integer             | ✓        |
        | name         | String              | ✓        |
        | createdDate  | Timestamp           | ✓        |
        | updatedDate  | Timestamp           | ✓        |
        | deletionDate | Timestamp           | ✓        |
        | service      | Enum                | ✓        |
        | template     | String              | ✓        |
        | master       | String              | ✓        |
        | dnssec       | Boolean             | ✓        |
        | ns           | List <String> |          |
        | managed      | Boolean             | ✓        |
        | content      | List <String> |          |
        | publicKey    | List <String> |          |

        API reference: https://realtimeregister.com/docs/api/dns/listDnsZones/

        :param filter: The conditions to select entities by, each made by a handle of
            DnsZoneFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_dns_zones_serialize(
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
            '200': "DnsZonesList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseDnsZonesList" if _code.startswith("2") and _type is not None else _type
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



    def count_dns_zones(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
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
        """How many records list_dns_zones matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_dns_zones(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_dns_zones: the api's answer to a count holds no total")
        return total

    @overload
    def list_dns_zones_pages(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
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
    ) -> Iterator[Page[DnsZonesList, DnsZone]]: ...

    @overload
    def list_dns_zones_pages(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DnsZoneFields],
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
    ) -> Iterator[Page[SparseDnsZonesList, SparseDnsZone]]: ...

    @overload
    def list_dns_zones_pages(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsZoneFields]] = None,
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
    ) -> Union[Iterator[Page[DnsZonesList, DnsZone]], Iterator[Page[SparseDnsZonesList, SparseDnsZone]]]: ...

    @validate_call
    def list_dns_zones_pages(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsZoneFields]] = None,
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
    ) -> Union[Iterator[Page[DnsZonesList, DnsZone]], Iterator[Page[SparseDnsZonesList, SparseDnsZone]]]:
        """Every page of list_dns_zones, each fetched as the one before it is done.

        The same arguments as list_dns_zones; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_dns_zones reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_dns_zones,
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
    def list_dns_zones_all(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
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
    ) -> Iterator[DnsZone]: ...

    @overload
    def list_dns_zones_all(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[DnsZoneFields],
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
    ) -> Iterator[SparseDnsZone]: ...

    @overload
    def list_dns_zones_all(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsZoneFields]] = None,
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
    ) -> Iterator[Union[DnsZone, SparseDnsZone]]: ...

    @validate_call
    def list_dns_zones_all(
        self,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[DnsZoneFields]] = None,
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
    ) -> Iterator[Union[DnsZone, SparseDnsZone]]:
        """Every record of list_dns_zones: the records of list_dns_zones_pages, one after the other."""
        for _page in self.list_dns_zones_pages(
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
    def export_dns_zones(
        self,
        fields: Sequence[DnsZoneFields],
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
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
    ) -> Iterator[SparseDnsZone]:
        """Every record list_dns_zones matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_dns_zones requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseDnsZone]:
            _response_data = self._export_dns_zones_send(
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
                    _record = read_sparse(SparseDnsZone, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_dns_zones_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[DnsZoneCondition]] = None,
        order: Optional[Sequence[DnsZoneOrder]] = None,
        fields: Optional[Sequence[DnsZoneFields]] = None,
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
        """Writes the export of list_dns_zones into `sink` as the api sends it.

        The request of `export_dns_zones`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_dns_zones_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_dns_zones_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_dns_zones_serialize(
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
            '200': "DnsZonesList",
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

    def _list_dns_zones_serialize(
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
            from realtimeregister.models.dns_zone_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "DnsZoneOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.dns_zone_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "DnsZoneFields")))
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
            resource_path='/dns/zones',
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
    def retrieve_dns_zone(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
        """Retrieve a zone from its master

        Initiate a retrieval from the master. Normally this is initiated via DNS NOTIFY, this call can however be used for debugging purposes.

        API reference: https://realtimeregister.com/docs/api/dns/retrieveDnsZone/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param zone_id: The DNS zone ID (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._retrieve_dns_zone_serialize(
            zone_id=zone_id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '202': None,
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
    def retrieve_dns_zone_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
        """Retrieve a zone from its master

        Initiate a retrieval from the master. Normally this is initiated via DNS NOTIFY, this call can however be used for debugging purposes.

        API reference: https://realtimeregister.com/docs/api/dns/retrieveDnsZone/

        :param zone_id: The DNS zone ID (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._retrieve_dns_zone_serialize(
            zone_id=zone_id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '202': None,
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



    def _retrieve_dns_zone_serialize(
        self,
        zone_id,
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
        if zone_id is not None:
            _path_params['zoneId'] = zone_id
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
            resource_path='/dns/zones/{zoneId}/retrieve',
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
    def update_dns_template(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        command: UpdateTemplateCommand,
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
        """Update DNS template

        Used to update a DNS template.

        DNS templates can be linked to multiple zones. When a DNS-template is then updated, the update will be forced to all
        zones connected to that template.

        API reference: https://realtimeregister.com/docs/api/dns/updateDnsTemplate/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param name: The name of the template (required)
        :param command: The UpdateTemplateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._update_dns_template_serialize(
            name=name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '202': None,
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
    def update_dns_template_with_http_info(
        self,
        name: Annotated[str, Field(min_length=3, strict=True, max_length=40, description="The name of the template")],
        command: UpdateTemplateCommand,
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
        """Update DNS template

        Used to update a DNS template.

        DNS templates can be linked to multiple zones. When a DNS-template is then updated, the update will be forced to all
        zones connected to that template.

        API reference: https://realtimeregister.com/docs/api/dns/updateDnsTemplate/

        :param name: The name of the template (required)
        :param command: The UpdateTemplateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._update_dns_template_serialize(
            name=name,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '202': None,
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



    def _update_dns_template_serialize(
        self,
        name,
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
        # the customer is client-level configuration, not an argument: the parameter was
        # lifted out of the signature and the `{customer}` segment is filled in here, so
        # percent-encoding stays the generated serializer's job
        _path_params['customer'] = self.api_client.require_customer()
        if name is not None:
            _path_params['name'] = name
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
            resource_path='/customers/{customer}/dnstemplates/{name}/update',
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
    def update_dns_zone(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
        """Update DNS zone

        Used to update a DNS zone. For managed zones this call is also available on the url `/domains/{domainName}/zone/update`.

        For managed zones the name servers and DNSSEC settings can only be changed through
        [domain update](/docs/api/domains/updateDomain/).

        API reference: https://realtimeregister.com/docs/api/dns/updateDnsZone/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param zone_id: The DNS zone ID (required)
        :param command: The UpdateZoneCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._update_dns_zone_serialize(
            zone_id=zone_id,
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
    def update_dns_zone_with_http_info(
        self,
        zone_id: Annotated[StrictInt, Field(description="The DNS zone ID")],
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
        """Update DNS zone

        Used to update a DNS zone. For managed zones this call is also available on the url `/domains/{domainName}/zone/update`.

        For managed zones the name servers and DNSSEC settings can only be changed through
        [domain update](/docs/api/domains/updateDomain/).

        API reference: https://realtimeregister.com/docs/api/dns/updateDnsZone/

        :param zone_id: The DNS zone ID (required)
        :param command: The UpdateZoneCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._update_dns_zone_serialize(
            zone_id=zone_id,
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



    def _update_dns_zone_serialize(
        self,
        zone_id,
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
        if zone_id is not None:
            _path_params['zoneId'] = zone_id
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
            resource_path='/dns/zones/{zoneId}/update',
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


