"""Realtime Register api client, for version 2.18.1 of the api."""


import warnings
from pydantic import validate_call, ConfigDict, Field, StrictFloat, StrictStr, StrictInt
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple, Union, overload
from typing_extensions import Annotated

from realtimeregister import tolerance
from pydantic import Field, StrictBool, StrictInt, StrictStr
from typing import Any, Dict, Optional
from typing_extensions import Annotated
from realtimeregister.models.provider_downtime import ProviderDowntime
from realtimeregister.models.provider_downtimes_list import ProviderDowntimesList
from realtimeregister.models.providers_list import ProvidersList
from realtimeregister.models.registry import Registry
from realtimeregister.models.registry_account import RegistryAccount
from realtimeregister.models.registry_accounts_list import RegistryAccountsList
from realtimeregister.models.tld_info import TldInfo
from realtimeregister.models.sparse_registry import SparseRegistry
from realtimeregister.models.sparse_provider_downtime import SparseProviderDowntime
from realtimeregister.models.registry_account_fields import RegistryAccountFields
from realtimeregister.models.sparse_registry_account import SparseRegistryAccount
from realtimeregister.models.provider_downtime_window_filter import ProviderDowntimeWindowFilter
from realtimeregister.models.provider_downtime_window_filter import ProviderDowntimeWindowCondition
from realtimeregister.models.provider_downtime_window_order import ProviderDowntimeWindowOrder
from realtimeregister.models.provider_downtime_fields import ProviderDowntimeFields
from realtimeregister.models.sparse_provider_downtimes_list import SparseProviderDowntimesList
from realtimeregister.models.provider_downtime import ProviderDowntime
from realtimeregister.models.sparse_provider_downtime import SparseProviderDowntime
from realtimeregister.models.provider_filter import ProviderFilter
from realtimeregister.models.provider_filter import ProviderCondition
from realtimeregister.models.provider_order import ProviderOrder
from realtimeregister.models.registry_fields import RegistryFields
from realtimeregister.models.sparse_providers_list import SparseProvidersList
from realtimeregister.models.registry import Registry
from realtimeregister.models.sparse_registry import SparseRegistry
from realtimeregister.models.registry_account_filter import RegistryAccountFilter
from realtimeregister.models.registry_account_filter import RegistryAccountCondition
from realtimeregister.models.registry_account_order import RegistryAccountOrder
from realtimeregister.models.sparse_registry_accounts_list import SparseRegistryAccountsList
from realtimeregister.models.registry_account import RegistryAccount
from realtimeregister.models.sparse_registry_account import SparseRegistryAccount

from realtimeregister.api_client import ApiClient, RequestSerialized, trim_requested  # noqa: F401 - used by operations with query parameters
from realtimeregister.api_response import ApiResponse
from realtimeregister.exceptions import ApiError, ApiValueError  # noqa: F401 - used by the listings
from realtimeregister.filters import Filter, wire_list  # noqa: F401 - used by the listings
from realtimeregister.pagination import Page, Sink, _copy_export, paginate, read_sparse, stream_entities  # noqa: F401 - used by the listings
from realtimeregister.process_response import ProcessResponse, process_response  # noqa: F401 - used by the commands that start a process
from realtimeregister.models.quote_response import QuoteResponse  # noqa: F401 - used by the quote twins


class ProvidersApi:
    """The providers operations of the api: `client.providers` on a RealtimeRegisterClient."""

    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client


    @overload
    def get_provider(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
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
    ) -> Registry: ...

    @overload
    def get_provider(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
        *,
        fields: Sequence[RegistryFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseRegistry: ...

    @overload
    def get_provider(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
        *,
        fields: Optional[Sequence[RegistryFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Registry, SparseRegistry]: ...

    @validate_call
    def get_provider(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
        *,
        fields: Optional[Sequence[RegistryFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Registry, SparseRegistry]:
        """Get provider

        Used to get a provider

        API reference: https://realtimeregister.com/docs/api/providers/getProvider/

        :param name: The name of the provider (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_provider_serialize(
            name=name,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Registry",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseRegistry" if _code.startswith("2") and _type is not None else _type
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
    def get_provider_with_http_info(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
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
    ) -> ApiResponse[Registry]: ...

    @overload
    def get_provider_with_http_info(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
        *,
        fields: Sequence[RegistryFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseRegistry]: ...

    @overload
    def get_provider_with_http_info(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
        *,
        fields: Optional[Sequence[RegistryFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Registry], ApiResponse[SparseRegistry]]: ...

    @validate_call
    def get_provider_with_http_info(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
        *,
        fields: Optional[Sequence[RegistryFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Registry], ApiResponse[SparseRegistry]]:
        """Get provider

        Used to get a provider

        API reference: https://realtimeregister.com/docs/api/providers/getProvider/

        :param name: The name of the provider (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_provider_serialize(
            name=name,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Registry",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseRegistry" if _code.startswith("2") and _type is not None else _type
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



    @overload
    def get_provider_cached(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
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
    ) -> Registry: ...

    @overload
    def get_provider_cached(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
        *,
        fields: Sequence[RegistryFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseRegistry: ...

    @overload
    def get_provider_cached(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
        *,
        fields: Optional[Sequence[RegistryFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Registry, SparseRegistry]: ...

    @validate_call
    def get_provider_cached(
        self,
        name: Annotated[StrictStr, Field(description="The name of the provider")],
        *,
        fields: Optional[Sequence[RegistryFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Registry, SparseRegistry]:
        """get_provider, answered from the client's cache for 86400 seconds after the api answered it.

        The plain get_provider never touches the cache. The cache is the client's
        `cache=`, an in-memory map unless it was given one; what it stores is the
        answer as the api sent it, so changing a returned model never changes the cache.
        """  # noqa: E501
        from datetime import timedelta
        from realtimeregister.caching import cache_key
        _key = cache_key(self.api_client.configuration.host, self.api_client.customer, "get_provider", name, fields)
        _cache = self.api_client.cache
        _hit = _cache.get(_key)
        if _hit is not None:
            try:
                # rebuilding a stored body is a read: a cached response carrying an enum
                # value this client has not heard of must behave like a fresh one
                with tolerance.tolerant_enums():
                    if fields is not None:
                        # a cached selection is read back as what it was: the Sparse model
                        import json as _json
                        return read_sparse(SparseRegistry, _json.loads(_hit))
                    return Registry.from_json(_hit)
            except (ValueError, TypeError):
                # an entry this client cannot read back (corrupt, or written by another
                # version) is a miss: the api is asked again and the entry replaced
                pass
        _result = self.get_provider(
            name=name,
            fields=fields,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        # through the client's own serializer, which spells a datetime as iso 8601:
        # to_json() is json.dumps over a dict still holding datetime objects, and raised
        # TypeError on the cache miss of every twin whose response carries a date
        import json as _json
        _cache.put(_key, _json.dumps(self.api_client.sanitize_for_serialization(_result, response=True)), timedelta(seconds=86400))
        return _result

    def _get_provider_serialize(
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
        if name is not None:
            _path_params['name'] = name
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.registry_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "RegistryFields")))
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
            resource_path='/providers/REGISTRY/{name}',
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
    def get_provider_downtime_window(
        self,
        id: Annotated[StrictInt, Field(description="The downtime ID")],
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
    ) -> ProviderDowntime: ...

    @overload
    def get_provider_downtime_window(
        self,
        id: Annotated[StrictInt, Field(description="The downtime ID")],
        *,
        fields: Sequence[ProviderDowntimeFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseProviderDowntime: ...

    @overload
    def get_provider_downtime_window(
        self,
        id: Annotated[StrictInt, Field(description="The downtime ID")],
        *,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ProviderDowntime, SparseProviderDowntime]: ...

    @validate_call
    def get_provider_downtime_window(
        self,
        id: Annotated[StrictInt, Field(description="The downtime ID")],
        *,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ProviderDowntime, SparseProviderDowntime]:
        """Get provider downtime

        Used to get a provider downtime window

        API reference: https://realtimeregister.com/docs/api/providers/getProviderDowntimeWindow/

        :param id: The downtime ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_provider_downtime_window_serialize(
            id=id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "ProviderDowntime",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseProviderDowntime" if _code.startswith("2") and _type is not None else _type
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
    def get_provider_downtime_window_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The downtime ID")],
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
    ) -> ApiResponse[ProviderDowntime]: ...

    @overload
    def get_provider_downtime_window_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The downtime ID")],
        *,
        fields: Sequence[ProviderDowntimeFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseProviderDowntime]: ...

    @overload
    def get_provider_downtime_window_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The downtime ID")],
        *,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[ProviderDowntime], ApiResponse[SparseProviderDowntime]]: ...

    @validate_call
    def get_provider_downtime_window_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The downtime ID")],
        *,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[ProviderDowntime], ApiResponse[SparseProviderDowntime]]:
        """Get provider downtime

        Used to get a provider downtime window

        API reference: https://realtimeregister.com/docs/api/providers/getProviderDowntimeWindow/

        :param id: The downtime ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_provider_downtime_window_serialize(
            id=id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "ProviderDowntime",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseProviderDowntime" if _code.startswith("2") and _type is not None else _type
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



    def _get_provider_downtime_window_serialize(
        self,
        id,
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
        if id is not None:
            _path_params['id'] = id
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.provider_downtime_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "ProviderDowntimeFields")))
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
            resource_path='/providers/downtime/{id}',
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
    def get_registry_account(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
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
    ) -> RegistryAccount: ...

    @overload
    def get_registry_account(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
        *,
        fields: Sequence[RegistryAccountFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseRegistryAccount: ...

    @overload
    def get_registry_account(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
        *,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[RegistryAccount, SparseRegistryAccount]: ...

    @validate_call
    def get_registry_account(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
        *,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[RegistryAccount, SparseRegistryAccount]:
        """Get registry account

        Used to get a registry account

        API reference: https://realtimeregister.com/docs/api/providers/getRegistryAccount/

        :param registry: The name of the registry (required)
        :param login_name: The registry account login name (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_registry_account_serialize(
            registry=registry,
            login_name=login_name,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "RegistryAccount",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseRegistryAccount" if _code.startswith("2") and _type is not None else _type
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
    def get_registry_account_with_http_info(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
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
    ) -> ApiResponse[RegistryAccount]: ...

    @overload
    def get_registry_account_with_http_info(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
        *,
        fields: Sequence[RegistryAccountFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseRegistryAccount]: ...

    @overload
    def get_registry_account_with_http_info(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
        *,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[RegistryAccount], ApiResponse[SparseRegistryAccount]]: ...

    @validate_call
    def get_registry_account_with_http_info(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
        *,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[RegistryAccount], ApiResponse[SparseRegistryAccount]]:
        """Get registry account

        Used to get a registry account

        API reference: https://realtimeregister.com/docs/api/providers/getRegistryAccount/

        :param registry: The name of the registry (required)
        :param login_name: The registry account login name (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_registry_account_serialize(
            registry=registry,
            login_name=login_name,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "RegistryAccount",
            '404': None,
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseRegistryAccount" if _code.startswith("2") and _type is not None else _type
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



    @overload
    def get_registry_account_cached(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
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
    ) -> RegistryAccount: ...

    @overload
    def get_registry_account_cached(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
        *,
        fields: Sequence[RegistryAccountFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseRegistryAccount: ...

    @overload
    def get_registry_account_cached(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
        *,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[RegistryAccount, SparseRegistryAccount]: ...

    @validate_call
    def get_registry_account_cached(
        self,
        registry: Annotated[StrictStr, Field(description="The name of the registry")],
        login_name: Annotated[StrictStr, Field(description="The registry account login name")],
        *,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[RegistryAccount, SparseRegistryAccount]:
        """get_registry_account, answered from the client's cache for 86400 seconds after the api answered it.

        The plain get_registry_account never touches the cache. The cache is the client's
        `cache=`, an in-memory map unless it was given one; what it stores is the
        answer as the api sent it, so changing a returned model never changes the cache.
        """  # noqa: E501
        from datetime import timedelta
        from realtimeregister.caching import cache_key
        _key = cache_key(self.api_client.configuration.host, self.api_client.customer, "get_registry_account", registry, login_name, fields)
        _cache = self.api_client.cache
        _hit = _cache.get(_key)
        if _hit is not None:
            try:
                # rebuilding a stored body is a read: a cached response carrying an enum
                # value this client has not heard of must behave like a fresh one
                with tolerance.tolerant_enums():
                    if fields is not None:
                        # a cached selection is read back as what it was: the Sparse model
                        import json as _json
                        return read_sparse(SparseRegistryAccount, _json.loads(_hit))
                    return RegistryAccount.from_json(_hit)
            except (ValueError, TypeError):
                # an entry this client cannot read back (corrupt, or written by another
                # version) is a miss: the api is asked again and the entry replaced
                pass
        _result = self.get_registry_account(
            registry=registry,
            login_name=login_name,
            fields=fields,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        # through the client's own serializer, which spells a datetime as iso 8601:
        # to_json() is json.dumps over a dict still holding datetime objects, and raised
        # TypeError on the cache miss of every twin whose response carries a date
        import json as _json
        _cache.put(_key, _json.dumps(self.api_client.sanitize_for_serialization(_result, response=True)), timedelta(seconds=86400))
        return _result

    def _get_registry_account_serialize(
        self,
        registry,
        login_name,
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
        if registry is not None:
            _path_params['registry'] = registry
        if login_name is not None:
            _path_params['loginName'] = login_name
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.registry_account_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "RegistryAccountFields")))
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
            resource_path='/registryAccounts/{registry}/{loginName}',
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
    def info_tld(
        self,
        tld: Annotated[StrictStr, Field(description="The tld without any dot (.)")],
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
    ) -> TldInfo:
        """Tld info

        Used to get TLD metadata.

        API reference: https://realtimeregister.com/docs/api/providers/infoTld/

        :param tld: The tld without any dot (.) (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._info_tld_serialize(
            tld=tld,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TldInfo",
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
    def info_tld_with_http_info(
        self,
        tld: Annotated[StrictStr, Field(description="The tld without any dot (.)")],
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
    ) -> ApiResponse[TldInfo]:
        """Tld info

        Used to get TLD metadata.

        API reference: https://realtimeregister.com/docs/api/providers/infoTld/

        :param tld: The tld without any dot (.) (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._info_tld_serialize(
            tld=tld,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "TldInfo",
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



    @validate_call
    def info_tld_cached(
        self,
        tld: Annotated[StrictStr, Field(description="The tld without any dot (.)")],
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
    ) -> TldInfo:
        """info_tld, answered from the client's cache for 86400 seconds after the api answered it.

        The plain info_tld never touches the cache. The cache is the client's
        `cache=`, an in-memory map unless it was given one; what it stores is the
        answer as the api sent it, so changing a returned model never changes the cache.
        """  # noqa: E501
        from datetime import timedelta
        from realtimeregister.caching import cache_key
        _key = cache_key(self.api_client.configuration.host, self.api_client.customer, "info_tld", tld)
        _cache = self.api_client.cache
        _hit = _cache.get(_key)
        if _hit is not None:
            try:
                # rebuilding a stored body is a read: a cached response carrying an enum
                # value this client has not heard of must behave like a fresh one
                with tolerance.tolerant_enums():
                    return TldInfo.from_json(_hit)
            except (ValueError, TypeError):
                # an entry this client cannot read back (corrupt, or written by another
                # version) is a miss: the api is asked again and the entry replaced
                pass
        _result = self.info_tld(
            tld=tld,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        # through the client's own serializer, which spells a datetime as iso 8601:
        # to_json() is json.dumps over a dict still holding datetime objects, and raised
        # TypeError on the cache miss of every twin whose response carries a date
        import json as _json
        _cache.put(_key, _json.dumps(self.api_client.sanitize_for_serialization(_result, response=True)), timedelta(seconds=86400))
        return _result

    def _info_tld_serialize(
        self,
        tld,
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
        if tld is not None:
            _path_params['tld'] = tld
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
            resource_path='/tlds/{tld}/info',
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
    def list_provider_downtime_windows(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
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
    ) -> ProviderDowntimesList: ...

    @overload
    def list_provider_downtime_windows(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[ProviderDowntimeFields],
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
    ) -> SparseProviderDowntimesList: ...

    @overload
    def list_provider_downtime_windows(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Union[ProviderDowntimesList, SparseProviderDowntimesList]: ...

    @validate_call
    def list_provider_downtime_windows(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Union[ProviderDowntimesList, SparseProviderDowntimesList]:
        """List provider downtime windows

        Used to list and search provider downtime windows.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name      | Type      | Sortable |
        | --------- | --------- | -------- |
        | id        | Integer   | ✓        |
        | startDate | Timestamp | ✓        |
        | endDate   | Timestamp | ✓        |
        | name      | String    | ✓        |

        API reference: https://realtimeregister.com/docs/api/providers/listProviderDowntimeWindows/

        :param filter: The conditions to select entities by, each made by a handle of
            ProviderDowntimeWindowFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_provider_downtime_windows_serialize(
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
            '200': "ProviderDowntimesList",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseProviderDowntimesList" if _code.startswith("2") and _type is not None else _type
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
    def list_provider_downtime_windows_with_http_info(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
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
    ) -> ApiResponse[ProviderDowntimesList]: ...

    @overload
    def list_provider_downtime_windows_with_http_info(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[ProviderDowntimeFields],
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
    ) -> ApiResponse[SparseProviderDowntimesList]: ...

    @overload
    def list_provider_downtime_windows_with_http_info(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Union[ApiResponse[ProviderDowntimesList], ApiResponse[SparseProviderDowntimesList]]: ...

    @validate_call
    def list_provider_downtime_windows_with_http_info(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Union[ApiResponse[ProviderDowntimesList], ApiResponse[SparseProviderDowntimesList]]:
        """List provider downtime windows

        Used to list and search provider downtime windows.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name      | Type      | Sortable |
        | --------- | --------- | -------- |
        | id        | Integer   | ✓        |
        | startDate | Timestamp | ✓        |
        | endDate   | Timestamp | ✓        |
        | name      | String    | ✓        |

        API reference: https://realtimeregister.com/docs/api/providers/listProviderDowntimeWindows/

        :param filter: The conditions to select entities by, each made by a handle of
            ProviderDowntimeWindowFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_provider_downtime_windows_serialize(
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
            '200': "ProviderDowntimesList",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseProviderDowntimesList" if _code.startswith("2") and _type is not None else _type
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



    def count_provider_downtime_windows(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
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
        """How many records list_provider_downtime_windows matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_provider_downtime_windows(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_provider_downtime_windows: the api's answer to a count holds no total")
        return total

    @overload
    def list_provider_downtime_windows_pages(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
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
    ) -> Iterator[Page[ProviderDowntimesList, ProviderDowntime]]: ...

    @overload
    def list_provider_downtime_windows_pages(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[ProviderDowntimeFields],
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
    ) -> Iterator[Page[SparseProviderDowntimesList, SparseProviderDowntime]]: ...

    @overload
    def list_provider_downtime_windows_pages(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Union[Iterator[Page[ProviderDowntimesList, ProviderDowntime]], Iterator[Page[SparseProviderDowntimesList, SparseProviderDowntime]]]: ...

    @validate_call
    def list_provider_downtime_windows_pages(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Union[Iterator[Page[ProviderDowntimesList, ProviderDowntime]], Iterator[Page[SparseProviderDowntimesList, SparseProviderDowntime]]]:
        """Every page of list_provider_downtime_windows, each fetched as the one before it is done.

        The same arguments as list_provider_downtime_windows; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_provider_downtime_windows reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_provider_downtime_windows,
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
    def list_provider_downtime_windows_all(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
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
    ) -> Iterator[ProviderDowntime]: ...

    @overload
    def list_provider_downtime_windows_all(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[ProviderDowntimeFields],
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
    ) -> Iterator[SparseProviderDowntime]: ...

    @overload
    def list_provider_downtime_windows_all(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Iterator[Union[ProviderDowntime, SparseProviderDowntime]]: ...

    @validate_call
    def list_provider_downtime_windows_all(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Iterator[Union[ProviderDowntime, SparseProviderDowntime]]:
        """Every record of list_provider_downtime_windows: the records of list_provider_downtime_windows_pages, one after the other."""
        for _page in self.list_provider_downtime_windows_pages(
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
    def export_provider_downtime_windows(
        self,
        fields: Sequence[ProviderDowntimeFields],
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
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
    ) -> Iterator[SparseProviderDowntime]:
        """Every record list_provider_downtime_windows matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_provider_downtime_windows requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseProviderDowntime]:
            _response_data = self._export_provider_downtime_windows_send(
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
                    _record = read_sparse(SparseProviderDowntime, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_provider_downtime_windows_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
        """Writes the export of list_provider_downtime_windows into `sink` as the api sends it.

        The request of `export_provider_downtime_windows`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_provider_downtime_windows_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_provider_downtime_windows_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_provider_downtime_windows_serialize(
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
            '200': "ProviderDowntimesList",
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

    @overload
    def list_provider_downtime_windows_cached(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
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
    ) -> ProviderDowntimesList: ...

    @overload
    def list_provider_downtime_windows_cached(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[ProviderDowntimeFields],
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
    ) -> SparseProviderDowntimesList: ...

    @overload
    def list_provider_downtime_windows_cached(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Union[ProviderDowntimesList, SparseProviderDowntimesList]: ...

    @validate_call
    def list_provider_downtime_windows_cached(
        self,
        *,
        filter: Optional[Sequence[ProviderDowntimeWindowCondition]] = None,
        order: Optional[Sequence[ProviderDowntimeWindowOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[ProviderDowntimeFields]] = None,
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
    ) -> Union[ProviderDowntimesList, SparseProviderDowntimesList]:
        """list_provider_downtime_windows, answered from the client's cache for 1800 seconds after the api answered it.

        The plain list_provider_downtime_windows never touches the cache. The cache is the client's
        `cache=`, an in-memory map unless it was given one; what it stores is the
        answer as the api sent it, so changing a returned model never changes the cache.
        """  # noqa: E501
        from datetime import timedelta
        from realtimeregister.caching import cache_key
        _key = cache_key(self.api_client.configuration.host, self.api_client.customer, "list_provider_downtime_windows", filter, order, offset, limit, fields, q, total)
        _cache = self.api_client.cache
        _hit = _cache.get(_key)
        if _hit is not None:
            try:
                # rebuilding a stored body is a read: a cached response carrying an enum
                # value this client has not heard of must behave like a fresh one
                with tolerance.tolerant_enums():
                    if fields is not None:
                        # a cached selection is read back as what it was: the Sparse model
                        import json as _json
                        return read_sparse(SparseProviderDowntimesList, _json.loads(_hit))
                    return ProviderDowntimesList.from_json(_hit)
            except (ValueError, TypeError):
                # an entry this client cannot read back (corrupt, or written by another
                # version) is a miss: the api is asked again and the entry replaced
                pass
        _result = self.list_provider_downtime_windows(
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
        # through the client's own serializer, which spells a datetime as iso 8601:
        # to_json() is json.dumps over a dict still holding datetime objects, and raised
        # TypeError on the cache miss of every twin whose response carries a date
        import json as _json
        _cache.put(_key, _json.dumps(self.api_client.sanitize_for_serialization(_result, response=True)), timedelta(seconds=1800))
        return _result

    def _list_provider_downtime_windows_serialize(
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
            from realtimeregister.models.provider_downtime_window_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "ProviderDowntimeWindowOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.provider_downtime_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "ProviderDowntimeFields")))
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
            resource_path='/providers/downtime',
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
    def list_providers(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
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
    ) -> ProvidersList: ...

    @overload
    def list_providers(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryFields],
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
    ) -> SparseProvidersList: ...

    @overload
    def list_providers(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Union[ProvidersList, SparseProvidersList]: ...

    @validate_call
    def list_providers(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Union[ProvidersList, SparseProvidersList]:
        """List providers

        Used to list and search providers.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name         | Type                | Sortable |
        | ------------ | ------------------- | -------- |
        | name         | String              | ✓        |
        | providerType | Enum                | ✓        |
        | tlds         | List <String> |          |

        API reference: https://realtimeregister.com/docs/api/providers/listProviders/

        :param filter: The conditions to select entities by, each made by a handle of
            ProviderFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_providers_serialize(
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
            '200': "ProvidersList",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseProvidersList" if _code.startswith("2") and _type is not None else _type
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
    def list_providers_with_http_info(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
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
    ) -> ApiResponse[ProvidersList]: ...

    @overload
    def list_providers_with_http_info(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryFields],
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
    ) -> ApiResponse[SparseProvidersList]: ...

    @overload
    def list_providers_with_http_info(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Union[ApiResponse[ProvidersList], ApiResponse[SparseProvidersList]]: ...

    @validate_call
    def list_providers_with_http_info(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Union[ApiResponse[ProvidersList], ApiResponse[SparseProvidersList]]:
        """List providers

        Used to list and search providers.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name         | Type                | Sortable |
        | ------------ | ------------------- | -------- |
        | name         | String              | ✓        |
        | providerType | Enum                | ✓        |
        | tlds         | List <String> |          |

        API reference: https://realtimeregister.com/docs/api/providers/listProviders/

        :param filter: The conditions to select entities by, each made by a handle of
            ProviderFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_providers_serialize(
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
            '200': "ProvidersList",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseProvidersList" if _code.startswith("2") and _type is not None else _type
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



    def count_providers(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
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
        """How many records list_providers matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_providers(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_providers: the api's answer to a count holds no total")
        return total

    @overload
    def list_providers_pages(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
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
    ) -> Iterator[Page[ProvidersList, Registry]]: ...

    @overload
    def list_providers_pages(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryFields],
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
    ) -> Iterator[Page[SparseProvidersList, SparseRegistry]]: ...

    @overload
    def list_providers_pages(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Union[Iterator[Page[ProvidersList, Registry]], Iterator[Page[SparseProvidersList, SparseRegistry]]]: ...

    @validate_call
    def list_providers_pages(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Union[Iterator[Page[ProvidersList, Registry]], Iterator[Page[SparseProvidersList, SparseRegistry]]]:
        """Every page of list_providers, each fetched as the one before it is done.

        The same arguments as list_providers; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_providers reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_providers,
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
    def list_providers_all(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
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
    ) -> Iterator[Registry]: ...

    @overload
    def list_providers_all(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryFields],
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
    ) -> Iterator[SparseRegistry]: ...

    @overload
    def list_providers_all(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Iterator[Union[Registry, SparseRegistry]]: ...

    @validate_call
    def list_providers_all(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Iterator[Union[Registry, SparseRegistry]]:
        """Every record of list_providers: the records of list_providers_pages, one after the other."""
        for _page in self.list_providers_pages(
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
    def export_providers(
        self,
        fields: Sequence[RegistryFields],
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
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
    ) -> Iterator[SparseRegistry]:
        """Every record list_providers matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_providers requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseRegistry]:
            _response_data = self._export_providers_send(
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
                    _record = read_sparse(SparseRegistry, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_providers_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
        """Writes the export of list_providers into `sink` as the api sends it.

        The request of `export_providers`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_providers_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_providers_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_providers_serialize(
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
            '200': "ProvidersList",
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

    @overload
    def list_providers_cached(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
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
    ) -> ProvidersList: ...

    @overload
    def list_providers_cached(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryFields],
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
    ) -> SparseProvidersList: ...

    @overload
    def list_providers_cached(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Union[ProvidersList, SparseProvidersList]: ...

    @validate_call
    def list_providers_cached(
        self,
        *,
        filter: Optional[Sequence[ProviderCondition]] = None,
        order: Optional[Sequence[ProviderOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryFields]] = None,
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
    ) -> Union[ProvidersList, SparseProvidersList]:
        """list_providers, answered from the client's cache for 86400 seconds after the api answered it.

        The plain list_providers never touches the cache. The cache is the client's
        `cache=`, an in-memory map unless it was given one; what it stores is the
        answer as the api sent it, so changing a returned model never changes the cache.
        """  # noqa: E501
        from datetime import timedelta
        from realtimeregister.caching import cache_key
        _key = cache_key(self.api_client.configuration.host, self.api_client.customer, "list_providers", filter, order, offset, limit, fields, q, total)
        _cache = self.api_client.cache
        _hit = _cache.get(_key)
        if _hit is not None:
            try:
                # rebuilding a stored body is a read: a cached response carrying an enum
                # value this client has not heard of must behave like a fresh one
                with tolerance.tolerant_enums():
                    if fields is not None:
                        # a cached selection is read back as what it was: the Sparse model
                        import json as _json
                        return read_sparse(SparseProvidersList, _json.loads(_hit))
                    return ProvidersList.from_json(_hit)
            except (ValueError, TypeError):
                # an entry this client cannot read back (corrupt, or written by another
                # version) is a miss: the api is asked again and the entry replaced
                pass
        _result = self.list_providers(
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
        # through the client's own serializer, which spells a datetime as iso 8601:
        # to_json() is json.dumps over a dict still holding datetime objects, and raised
        # TypeError on the cache miss of every twin whose response carries a date
        import json as _json
        _cache.put(_key, _json.dumps(self.api_client.sanitize_for_serialization(_result, response=True)), timedelta(seconds=86400))
        return _result

    def _list_providers_serialize(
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
            from realtimeregister.models.provider_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "ProviderOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.registry_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "RegistryFields")))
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
            resource_path='/providers',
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
    def list_registry_accounts(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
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
    ) -> RegistryAccountsList: ...

    @overload
    def list_registry_accounts(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryAccountFields],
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
    ) -> SparseRegistryAccountsList: ...

    @overload
    def list_registry_accounts(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Union[RegistryAccountsList, SparseRegistryAccountsList]: ...

    @validate_call
    def list_registry_accounts(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Union[RegistryAccountsList, SparseRegistryAccountsList]:
        """List registry accounts

        Used to list and search registry accounts.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name                             | Type                | Sortable |
        | -------------------------------- | ------------------- | -------- |
        | registry                         | String              | ✓        |
        | name                             | String              | ✓        |
        | loginName                        | String              | ✓        |
        | sendWdrpNotifications            | Boolean             | ✓        |
        | sendErrpNotifications            | Boolean             | ✓        |
        | showRdapReseller                 | Boolean             | ✓        |
        | ianaId                           | Integer             | ✓        |
        | registrarIdentifier              | String              | ✓        |
        | registrarSignature               | String              | ✓        |
        | renamedHostDomain                | String              | ✓        |
        | validationCategory               | String              | ✓        |
        | registrantChangeApprovalRequired | Boolean             | ✓        |
        | registrantChangeTransferLock     | Boolean             | ✓        |
        | allowDesignatedAgent             | Enum                | ✓        |
        | owner                            | String              | ✓        |
        | tlds                             | List <String> |          |

        API reference: https://realtimeregister.com/docs/api/providers/listRegistryAccounts/

        :param filter: The conditions to select entities by, each made by a handle of
            RegistryAccountFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_registry_accounts_serialize(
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
            '200': "RegistryAccountsList",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseRegistryAccountsList" if _code.startswith("2") and _type is not None else _type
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
    def list_registry_accounts_with_http_info(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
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
    ) -> ApiResponse[RegistryAccountsList]: ...

    @overload
    def list_registry_accounts_with_http_info(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryAccountFields],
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
    ) -> ApiResponse[SparseRegistryAccountsList]: ...

    @overload
    def list_registry_accounts_with_http_info(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Union[ApiResponse[RegistryAccountsList], ApiResponse[SparseRegistryAccountsList]]: ...

    @validate_call
    def list_registry_accounts_with_http_info(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Union[ApiResponse[RegistryAccountsList], ApiResponse[SparseRegistryAccountsList]]:
        """List registry accounts

        Used to list and search registry accounts.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name                             | Type                | Sortable |
        | -------------------------------- | ------------------- | -------- |
        | registry                         | String              | ✓        |
        | name                             | String              | ✓        |
        | loginName                        | String              | ✓        |
        | sendWdrpNotifications            | Boolean             | ✓        |
        | sendErrpNotifications            | Boolean             | ✓        |
        | showRdapReseller                 | Boolean             | ✓        |
        | ianaId                           | Integer             | ✓        |
        | registrarIdentifier              | String              | ✓        |
        | registrarSignature               | String              | ✓        |
        | renamedHostDomain                | String              | ✓        |
        | validationCategory               | String              | ✓        |
        | registrantChangeApprovalRequired | Boolean             | ✓        |
        | registrantChangeTransferLock     | Boolean             | ✓        |
        | allowDesignatedAgent             | Enum                | ✓        |
        | owner                            | String              | ✓        |
        | tlds                             | List <String> |          |

        API reference: https://realtimeregister.com/docs/api/providers/listRegistryAccounts/

        :param filter: The conditions to select entities by, each made by a handle of
            RegistryAccountFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_registry_accounts_serialize(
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
            '200': "RegistryAccountsList",
            '400': "SrsError",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseRegistryAccountsList" if _code.startswith("2") and _type is not None else _type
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



    def count_registry_accounts(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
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
        """How many records list_registry_accounts matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_registry_accounts(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_registry_accounts: the api's answer to a count holds no total")
        return total

    @overload
    def list_registry_accounts_pages(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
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
    ) -> Iterator[Page[RegistryAccountsList, RegistryAccount]]: ...

    @overload
    def list_registry_accounts_pages(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryAccountFields],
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
    ) -> Iterator[Page[SparseRegistryAccountsList, SparseRegistryAccount]]: ...

    @overload
    def list_registry_accounts_pages(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Union[Iterator[Page[RegistryAccountsList, RegistryAccount]], Iterator[Page[SparseRegistryAccountsList, SparseRegistryAccount]]]: ...

    @validate_call
    def list_registry_accounts_pages(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Union[Iterator[Page[RegistryAccountsList, RegistryAccount]], Iterator[Page[SparseRegistryAccountsList, SparseRegistryAccount]]]:
        """Every page of list_registry_accounts, each fetched as the one before it is done.

        The same arguments as list_registry_accounts; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_registry_accounts reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_registry_accounts,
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
    def list_registry_accounts_all(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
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
    ) -> Iterator[RegistryAccount]: ...

    @overload
    def list_registry_accounts_all(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryAccountFields],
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
    ) -> Iterator[SparseRegistryAccount]: ...

    @overload
    def list_registry_accounts_all(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Iterator[Union[RegistryAccount, SparseRegistryAccount]]: ...

    @validate_call
    def list_registry_accounts_all(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Iterator[Union[RegistryAccount, SparseRegistryAccount]]:
        """Every record of list_registry_accounts: the records of list_registry_accounts_pages, one after the other."""
        for _page in self.list_registry_accounts_pages(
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
    def export_registry_accounts(
        self,
        fields: Sequence[RegistryAccountFields],
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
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
    ) -> Iterator[SparseRegistryAccount]:
        """Every record list_registry_accounts matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_registry_accounts requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseRegistryAccount]:
            _response_data = self._export_registry_accounts_send(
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
                    _record = read_sparse(SparseRegistryAccount, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_registry_accounts_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
        """Writes the export of list_registry_accounts into `sink` as the api sends it.

        The request of `export_registry_accounts`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_registry_accounts_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_registry_accounts_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_registry_accounts_serialize(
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
            '200': "RegistryAccountsList",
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

    @overload
    def list_registry_accounts_cached(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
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
    ) -> RegistryAccountsList: ...

    @overload
    def list_registry_accounts_cached(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[RegistryAccountFields],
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
    ) -> SparseRegistryAccountsList: ...

    @overload
    def list_registry_accounts_cached(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Union[RegistryAccountsList, SparseRegistryAccountsList]: ...

    @validate_call
    def list_registry_accounts_cached(
        self,
        *,
        filter: Optional[Sequence[RegistryAccountCondition]] = None,
        order: Optional[Sequence[RegistryAccountOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[RegistryAccountFields]] = None,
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
    ) -> Union[RegistryAccountsList, SparseRegistryAccountsList]:
        """list_registry_accounts, answered from the client's cache for 86400 seconds after the api answered it.

        The plain list_registry_accounts never touches the cache. The cache is the client's
        `cache=`, an in-memory map unless it was given one; what it stores is the
        answer as the api sent it, so changing a returned model never changes the cache.
        """  # noqa: E501
        from datetime import timedelta
        from realtimeregister.caching import cache_key
        _key = cache_key(self.api_client.configuration.host, self.api_client.customer, "list_registry_accounts", filter, order, offset, limit, fields, q, total)
        _cache = self.api_client.cache
        _hit = _cache.get(_key)
        if _hit is not None:
            try:
                # rebuilding a stored body is a read: a cached response carrying an enum
                # value this client has not heard of must behave like a fresh one
                with tolerance.tolerant_enums():
                    if fields is not None:
                        # a cached selection is read back as what it was: the Sparse model
                        import json as _json
                        return read_sparse(SparseRegistryAccountsList, _json.loads(_hit))
                    return RegistryAccountsList.from_json(_hit)
            except (ValueError, TypeError):
                # an entry this client cannot read back (corrupt, or written by another
                # version) is a miss: the api is asked again and the entry replaced
                pass
        _result = self.list_registry_accounts(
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
        # through the client's own serializer, which spells a datetime as iso 8601:
        # to_json() is json.dumps over a dict still holding datetime objects, and raised
        # TypeError on the cache miss of every twin whose response carries a date
        import json as _json
        _cache.put(_key, _json.dumps(self.api_client.sanitize_for_serialization(_result, response=True)), timedelta(seconds=86400))
        return _result

    def _list_registry_accounts_serialize(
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
            from realtimeregister.models.registry_account_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "RegistryAccountOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.registry_account_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "RegistryAccountFields")))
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
            resource_path='/registryAccounts',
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


