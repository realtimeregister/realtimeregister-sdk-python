"""Realtime Register api client, for version 2.18.1 of the api."""


import warnings
from pydantic import validate_call, ConfigDict, Field, StrictFloat, StrictStr, StrictInt
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple, Union, overload
from typing_extensions import Annotated

from realtimeregister import tolerance
from pydantic import Field, StrictBool, StrictInt, StrictStr
from typing import Any, Dict, Optional
from typing_extensions import Annotated
from realtimeregister.models.notification import Notification
from realtimeregister.models.notification_poll import NotificationPoll
from realtimeregister.models.notifications_list import NotificationsList
from realtimeregister.models.notification_fields import NotificationFields
from realtimeregister.models.sparse_notification import SparseNotification
from realtimeregister.models.notification_filter import NotificationFilter
from realtimeregister.models.notification_filter import NotificationCondition
from realtimeregister.models.notification_order import NotificationOrder
from realtimeregister.models.sparse_notifications_list import SparseNotificationsList
from realtimeregister.models.notification import Notification
from realtimeregister.models.sparse_notification import SparseNotification

from realtimeregister.api_client import ApiClient, RequestSerialized, trim_requested  # noqa: F401 - used by operations with query parameters
from realtimeregister.api_response import ApiResponse
from realtimeregister.exceptions import ApiError, ApiValueError  # noqa: F401 - used by the listings
from realtimeregister.filters import Filter, wire_list  # noqa: F401 - used by the listings
from realtimeregister.pagination import Page, Sink, _copy_export, paginate, read_sparse, stream_entities  # noqa: F401 - used by the listings
from realtimeregister.process_response import ProcessResponse, process_response  # noqa: F401 - used by the commands that start a process
from realtimeregister.models.quote_response import QuoteResponse  # noqa: F401 - used by the quote twins


class NotificationsApi:
    """The notifications operations of the api: `client.notifications` on a RealtimeRegisterClient."""

    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client


    @validate_call
    def ack_notification(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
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
        """Acknowledge notification

        Used to ack a single notification

        API reference: https://realtimeregister.com/docs/api/notifications/ackNotification/

        :param id: The ID of the notification (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._ack_notification_serialize(
            id=id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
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
    def ack_notification_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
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
        """Acknowledge notification

        Used to ack a single notification

        API reference: https://realtimeregister.com/docs/api/notifications/ackNotification/

        :param id: The ID of the notification (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._ack_notification_serialize(
            id=id,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': None,
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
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



    def _ack_notification_serialize(
        self,
        id,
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
        if id is not None:
            _path_params['id'] = id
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
            resource_path='/customers/{customer}/notifications/{id}/ack',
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
    def get_notification(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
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
    ) -> Notification: ...

    @overload
    def get_notification(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
        *,
        fields: Sequence[NotificationFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseNotification: ...

    @overload
    def get_notification(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
        *,
        fields: Optional[Sequence[NotificationFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Notification, SparseNotification]: ...

    @validate_call
    def get_notification(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
        *,
        fields: Optional[Sequence[NotificationFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Notification, SparseNotification]:
        """Get notification

        Used to retrieve a single notification

        API reference: https://realtimeregister.com/docs/api/notifications/getNotification/

        :param id: The ID of the notification (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_notification_serialize(
            id=id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Notification",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseNotification" if _code.startswith("2") and _type is not None else _type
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
    def get_notification_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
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
    ) -> ApiResponse[Notification]: ...

    @overload
    def get_notification_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
        *,
        fields: Sequence[NotificationFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseNotification]: ...

    @overload
    def get_notification_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
        *,
        fields: Optional[Sequence[NotificationFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Notification], ApiResponse[SparseNotification]]: ...

    @validate_call
    def get_notification_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The ID of the notification")],
        *,
        fields: Optional[Sequence[NotificationFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Notification], ApiResponse[SparseNotification]]:
        """Get notification

        Used to retrieve a single notification

        API reference: https://realtimeregister.com/docs/api/notifications/getNotification/

        :param id: The ID of the notification (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_notification_serialize(
            id=id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Notification",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseNotification" if _code.startswith("2") and _type is not None else _type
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



    def _get_notification_serialize(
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
        # the customer is client-level configuration, not an argument: the parameter was
        # lifted out of the signature and the `{customer}` segment is filled in here, so
        # percent-encoding stays the generated serializer's job
        _path_params['customer'] = self.api_client.require_customer()
        if id is not None:
            _path_params['id'] = id
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.notification_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "NotificationFields")))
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
            resource_path='/customers/{customer}/notifications/{id}',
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
    def list_notifications(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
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
    ) -> NotificationsList: ...

    @overload
    def list_notifications(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[NotificationFields],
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
    ) -> SparseNotificationsList: ...

    @overload
    def list_notifications(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[NotificationFields]] = None,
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
    ) -> Union[NotificationsList, SparseNotificationsList]: ...

    @validate_call
    def list_notifications(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[NotificationFields]] = None,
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
    ) -> Union[NotificationsList, SparseNotificationsList]:
        """List notifications

        Used to list and search notifications.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name             | Type      | Sortable |
        | ---------------- | --------- | -------- |
        | eventType        | String    | ✓        |
        | notificationType | String    | ✓        |
        | id               | Integer   | ✓        |
        | process          | Integer   | ✓        |
        | fireDate         | Timestamp | ✓        |
        | readDate         | Timestamp | ✓        |
        | acknowledgeDate  | Timestamp | ✓        |
        | message          | String    | ✓        |
        | reason           | String    | ✓        |
        | isAsync          | Boolean   | ✓        |

        API reference: https://realtimeregister.com/docs/api/notifications/listNotifications/

        :param filter: The conditions to select entities by, each made by a handle of
            NotificationFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_notifications_serialize(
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
            '200': "NotificationsList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseNotificationsList" if _code.startswith("2") and _type is not None else _type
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
    def list_notifications_with_http_info(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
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
    ) -> ApiResponse[NotificationsList]: ...

    @overload
    def list_notifications_with_http_info(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[NotificationFields],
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
    ) -> ApiResponse[SparseNotificationsList]: ...

    @overload
    def list_notifications_with_http_info(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[NotificationFields]] = None,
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
    ) -> Union[ApiResponse[NotificationsList], ApiResponse[SparseNotificationsList]]: ...

    @validate_call
    def list_notifications_with_http_info(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[NotificationFields]] = None,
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
    ) -> Union[ApiResponse[NotificationsList], ApiResponse[SparseNotificationsList]]:
        """List notifications

        Used to list and search notifications.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name             | Type      | Sortable |
        | ---------------- | --------- | -------- |
        | eventType        | String    | ✓        |
        | notificationType | String    | ✓        |
        | id               | Integer   | ✓        |
        | process          | Integer   | ✓        |
        | fireDate         | Timestamp | ✓        |
        | readDate         | Timestamp | ✓        |
        | acknowledgeDate  | Timestamp | ✓        |
        | message          | String    | ✓        |
        | reason           | String    | ✓        |
        | isAsync          | Boolean   | ✓        |

        API reference: https://realtimeregister.com/docs/api/notifications/listNotifications/

        :param filter: The conditions to select entities by, each made by a handle of
            NotificationFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_notifications_serialize(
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
            '200': "NotificationsList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseNotificationsList" if _code.startswith("2") and _type is not None else _type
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



    def count_notifications(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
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
        """How many records list_notifications matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_notifications(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_notifications: the api's answer to a count holds no total")
        return total

    @overload
    def list_notifications_pages(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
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
    ) -> Iterator[Page[NotificationsList, Notification]]: ...

    @overload
    def list_notifications_pages(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[NotificationFields],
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
    ) -> Iterator[Page[SparseNotificationsList, SparseNotification]]: ...

    @overload
    def list_notifications_pages(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[NotificationFields]] = None,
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
    ) -> Union[Iterator[Page[NotificationsList, Notification]], Iterator[Page[SparseNotificationsList, SparseNotification]]]: ...

    @validate_call
    def list_notifications_pages(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[NotificationFields]] = None,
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
    ) -> Union[Iterator[Page[NotificationsList, Notification]], Iterator[Page[SparseNotificationsList, SparseNotification]]]:
        """Every page of list_notifications, each fetched as the one before it is done.

        The same arguments as list_notifications; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_notifications reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_notifications,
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
    def list_notifications_all(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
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
    ) -> Iterator[Notification]: ...

    @overload
    def list_notifications_all(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[NotificationFields],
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
    ) -> Iterator[SparseNotification]: ...

    @overload
    def list_notifications_all(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[NotificationFields]] = None,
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
    ) -> Iterator[Union[Notification, SparseNotification]]: ...

    @validate_call
    def list_notifications_all(
        self,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[NotificationFields]] = None,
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
    ) -> Iterator[Union[Notification, SparseNotification]]:
        """Every record of list_notifications: the records of list_notifications_pages, one after the other."""
        for _page in self.list_notifications_pages(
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
    def export_notifications(
        self,
        fields: Sequence[NotificationFields],
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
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
    ) -> Iterator[SparseNotification]:
        """Every record list_notifications matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_notifications requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseNotification]:
            _response_data = self._export_notifications_send(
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
                    _record = read_sparse(SparseNotification, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_notifications_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[NotificationCondition]] = None,
        order: Optional[Sequence[NotificationOrder]] = None,
        fields: Optional[Sequence[NotificationFields]] = None,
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
        """Writes the export of list_notifications into `sink` as the api sends it.

        The request of `export_notifications`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_notifications_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_notifications_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_notifications_serialize(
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
            '200': "NotificationsList",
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

    def _list_notifications_serialize(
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
            from realtimeregister.models.notification_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "NotificationOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.notification_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "NotificationFields")))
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
            resource_path='/customers/{customer}/notifications',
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
    def poll_notification(
        self,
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
    ) -> NotificationPoll:
        """Poll notifications

        Used to poll for notifications

        API reference: https://realtimeregister.com/docs/api/notifications/pollNotification/

        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._poll_notification_serialize(
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "NotificationPoll",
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
    def poll_notification_with_http_info(
        self,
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
    ) -> ApiResponse[NotificationPoll]:
        """Poll notifications

        Used to poll for notifications

        API reference: https://realtimeregister.com/docs/api/notifications/pollNotification/

        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._poll_notification_serialize(
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "NotificationPoll",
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



    def _poll_notification_serialize(
        self,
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
            resource_path='/customers/{customer}/notifications/poll',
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


