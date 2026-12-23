"""Realtime Register api client, for version 2.18.1 of the api."""


import warnings
from pydantic import validate_call, ConfigDict, Field, StrictFloat, StrictStr, StrictInt
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple, Union, overload
from typing_extensions import Annotated

from realtimeregister import tolerance
from pydantic import Field, StrictBool, StrictInt, StrictStr
from typing import Any, Dict, List, Optional
from typing_extensions import Annotated
from realtimeregister.models.conversion_currency import ConversionCurrency
from realtimeregister.models.credit_info import CreditInfo
from realtimeregister.models.customer import Customer
from realtimeregister.models.exchange_rate import ExchangeRate
from realtimeregister.models.financial_transaction import FinancialTransaction
from realtimeregister.models.financial_transactions_list import FinancialTransactionsList
from realtimeregister.models.price_list import PriceList
from realtimeregister.models.customer_fields import CustomerFields
from realtimeregister.models.sparse_customer import SparseCustomer
from realtimeregister.models.sparse_financial_transaction import SparseFinancialTransaction
from realtimeregister.models.financial_transaction_filter import FinancialTransactionFilter
from realtimeregister.models.financial_transaction_filter import FinancialTransactionCondition
from realtimeregister.models.financial_transaction_order import FinancialTransactionOrder
from realtimeregister.models.financial_transaction_fields import FinancialTransactionFields
from realtimeregister.models.sparse_financial_transactions_list import SparseFinancialTransactionsList
from realtimeregister.models.financial_transaction import FinancialTransaction
from realtimeregister.models.sparse_financial_transaction import SparseFinancialTransaction

from realtimeregister.api_client import ApiClient, RequestSerialized, trim_requested  # noqa: F401 - used by operations with query parameters
from realtimeregister.api_response import ApiResponse
from realtimeregister.exceptions import ApiError, ApiValueError  # noqa: F401 - used by the listings
from realtimeregister.filters import Filter, wire_list  # noqa: F401 - used by the listings
from realtimeregister.pagination import Page, Sink, _copy_export, paginate, read_sparse, stream_entities  # noqa: F401 - used by the listings
from realtimeregister.process_response import ProcessResponse, process_response  # noqa: F401 - used by the commands that start a process
from realtimeregister.models.quote_response import QuoteResponse  # noqa: F401 - used by the quote twins


class FinancialApi:
    """The financial operations of the api: `client.financial` on a RealtimeRegisterClient."""

    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client


    @validate_call
    def get_credit(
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
    ) -> CreditInfo:
        """Get credits

        Used to retrieve the available credits of the customer account

        API reference: https://realtimeregister.com/docs/api/financial/getCredit/

        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_credit_serialize(
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "CreditInfo",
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
    def get_credit_with_http_info(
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
    ) -> ApiResponse[CreditInfo]:
        """Get credits

        Used to retrieve the available credits of the customer account

        API reference: https://realtimeregister.com/docs/api/financial/getCredit/

        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_credit_serialize(
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "CreditInfo",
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



    def _get_credit_serialize(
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
            resource_path='/customers/{customer}/credit',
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
    def get_customer(
        self,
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
    ) -> Customer: ...

    @overload
    def get_customer(
        self,
        *,
        fields: Sequence[CustomerFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseCustomer: ...

    @overload
    def get_customer(
        self,
        *,
        fields: Optional[Sequence[CustomerFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Customer, SparseCustomer]: ...

    @validate_call
    def get_customer(
        self,
        *,
        fields: Optional[Sequence[CustomerFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Customer, SparseCustomer]:
        """Get customer

        Used to get the customer account

        API reference: https://realtimeregister.com/docs/api/financial/getCustomer/

        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_customer_serialize(
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Customer",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseCustomer" if _code.startswith("2") and _type is not None else _type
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
    def get_customer_with_http_info(
        self,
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
    ) -> ApiResponse[Customer]: ...

    @overload
    def get_customer_with_http_info(
        self,
        *,
        fields: Sequence[CustomerFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseCustomer]: ...

    @overload
    def get_customer_with_http_info(
        self,
        *,
        fields: Optional[Sequence[CustomerFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Customer], ApiResponse[SparseCustomer]]: ...

    @validate_call
    def get_customer_with_http_info(
        self,
        *,
        fields: Optional[Sequence[CustomerFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Customer], ApiResponse[SparseCustomer]]:
        """Get customer

        Used to get the customer account

        API reference: https://realtimeregister.com/docs/api/financial/getCustomer/

        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_customer_serialize(
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Customer",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseCustomer" if _code.startswith("2") and _type is not None else _type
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



    def _get_customer_serialize(
        self,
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
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.customer_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "CustomerFields")))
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
            resource_path='/customers/{customer}',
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
    def get_exchange_rates(
        self,
        currency: Annotated[ConversionCurrency, Field(description="The currency to convert to")],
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
    ) -> ExchangeRate:
        """Get exchange rates

        Used to get current exchange rates used when converting to the requested currency, only USD and EUR supported

        API reference: https://realtimeregister.com/docs/api/financial/getExchangeRates/

        :param currency: The currency to convert to (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_exchange_rates_serialize(
            currency=currency,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "ExchangeRate",
            '404': None,
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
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
    def get_exchange_rates_with_http_info(
        self,
        currency: Annotated[ConversionCurrency, Field(description="The currency to convert to")],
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
    ) -> ApiResponse[ExchangeRate]:
        """Get exchange rates

        Used to get current exchange rates used when converting to the requested currency, only USD and EUR supported

        API reference: https://realtimeregister.com/docs/api/financial/getExchangeRates/

        :param currency: The currency to convert to (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_exchange_rates_serialize(
            currency=currency,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "ExchangeRate",
            '404': None,
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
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



    def _get_exchange_rates_serialize(
        self,
        currency,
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
        if currency is not None:
            _path_params['currency'] = currency.value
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
            resource_path='/exchangerates/{currency}',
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
    def get_financial_transaction(
        self,
        id: Annotated[StrictInt, Field(description="The transaction ID")],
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
    ) -> FinancialTransaction: ...

    @overload
    def get_financial_transaction(
        self,
        id: Annotated[StrictInt, Field(description="The transaction ID")],
        *,
        fields: Sequence[FinancialTransactionFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseFinancialTransaction: ...

    @overload
    def get_financial_transaction(
        self,
        id: Annotated[StrictInt, Field(description="The transaction ID")],
        *,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[FinancialTransaction, SparseFinancialTransaction]: ...

    @validate_call
    def get_financial_transaction(
        self,
        id: Annotated[StrictInt, Field(description="The transaction ID")],
        *,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[FinancialTransaction, SparseFinancialTransaction]:
        """Get financial transaction

        Used to get a financial transaction

        API reference: https://realtimeregister.com/docs/api/financial/getFinancialTransaction/

        :param id: The transaction ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_financial_transaction_serialize(
            id=id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "FinancialTransaction",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseFinancialTransaction" if _code.startswith("2") and _type is not None else _type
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
    def get_financial_transaction_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The transaction ID")],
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
    ) -> ApiResponse[FinancialTransaction]: ...

    @overload
    def get_financial_transaction_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The transaction ID")],
        *,
        fields: Sequence[FinancialTransactionFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseFinancialTransaction]: ...

    @overload
    def get_financial_transaction_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The transaction ID")],
        *,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[FinancialTransaction], ApiResponse[SparseFinancialTransaction]]: ...

    @validate_call
    def get_financial_transaction_with_http_info(
        self,
        id: Annotated[StrictInt, Field(description="The transaction ID")],
        *,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[FinancialTransaction], ApiResponse[SparseFinancialTransaction]]:
        """Get financial transaction

        Used to get a financial transaction

        API reference: https://realtimeregister.com/docs/api/financial/getFinancialTransaction/

        :param id: The transaction ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_financial_transaction_serialize(
            id=id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "FinancialTransaction",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseFinancialTransaction" if _code.startswith("2") and _type is not None else _type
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



    def _get_financial_transaction_serialize(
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
            from realtimeregister.models.financial_transaction_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "FinancialTransactionFields")))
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
            resource_path='/billing/financialtransactions/{id}',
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
    def get_price_list(
        self,
        *,
        currency: Annotated[Optional[ConversionCurrency], Field(description="The currency to convert to. The conversion is done using exchange rates that are updated daily")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> PriceList:
        """Get pricelist

        Used to get a topical list of prices for all products that are applicable for the specified customer

        API reference: https://realtimeregister.com/docs/api/financial/getPriceList/

        :param currency: The currency to convert to. The conversion is done using exchange rates that are updated daily
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_price_list_serialize(
            currency=currency,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "PriceList",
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
            trimmed=trim_requested({ 'currency': currency }),
        ).data


    @validate_call
    def get_price_list_with_http_info(
        self,
        *,
        currency: Annotated[Optional[ConversionCurrency], Field(description="The currency to convert to. The conversion is done using exchange rates that are updated daily")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[PriceList]:
        """Get pricelist

        Used to get a topical list of prices for all products that are applicable for the specified customer

        API reference: https://realtimeregister.com/docs/api/financial/getPriceList/

        :param currency: The currency to convert to. The conversion is done using exchange rates that are updated daily
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_price_list_serialize(
            currency=currency,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "PriceList",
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
            trimmed=trim_requested({ 'currency': currency }),
        )



    @validate_call
    def get_price_list_cached(
        self,
        *,
        currency: Annotated[Optional[ConversionCurrency], Field(description="The currency to convert to. The conversion is done using exchange rates that are updated daily")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> PriceList:
        """get_price_list, answered from the client's cache for 86400 seconds after the api answered it.

        The plain get_price_list never touches the cache. The cache is the client's
        `cache=`, an in-memory map unless it was given one; what it stores is the
        answer as the api sent it, so changing a returned model never changes the cache.
        """  # noqa: E501
        from datetime import timedelta
        from realtimeregister.caching import cache_key
        _key = cache_key(self.api_client.configuration.host, self.api_client.customer, "get_price_list", currency)
        _cache = self.api_client.cache
        _hit = _cache.get(_key)
        if _hit is not None:
            try:
                # rebuilding a stored body is a read: a cached response carrying an enum
                # value this client has not heard of must behave like a fresh one
                with tolerance.tolerant_enums():
                    return PriceList.from_json(_hit)
            except (ValueError, TypeError):
                # an entry this client cannot read back (corrupt, or written by another
                # version) is a miss: the api is asked again and the entry replaced
                pass
        _result = self.get_price_list(
            currency=currency,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        # through the client's own serializer, which spells a datetime as iso 8601:
        # to_json() is json.dumps over a dict still holding datetime objects, and raised
        # TypeError on the cache miss of every twin whose response carries a date
        import json as _json
        _cache.put(_key, _json.dumps(self.api_client.sanitize_for_serialization(_result, response=True)), timedelta(seconds=86400))
        return _result

    def _get_price_list_serialize(
        self,
        currency,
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
        if currency is not None:
            
            _query_params.append(('currency', currency.value))
            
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
            resource_path='/customers/{customer}/pricelist',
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
    def list_exchange_rates(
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
    ) -> List[ExchangeRate]:
        """List exchange rates

        Used to list all available exchangerates

        API reference: https://realtimeregister.com/docs/api/financial/listExchangeRates/

        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._list_exchange_rates_serialize(
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "List[ExchangeRate]",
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
    def list_exchange_rates_with_http_info(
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
    ) -> ApiResponse[List[ExchangeRate]]:
        """List exchange rates

        Used to list all available exchangerates

        API reference: https://realtimeregister.com/docs/api/financial/listExchangeRates/

        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._list_exchange_rates_serialize(
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "List[ExchangeRate]",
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



    def _list_exchange_rates_serialize(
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
            resource_path='/exchangerates',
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
    def list_financial_transactions(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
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
    ) -> FinancialTransactionsList: ...

    @overload
    def list_financial_transactions(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[FinancialTransactionFields],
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
    ) -> SparseFinancialTransactionsList: ...

    @overload
    def list_financial_transactions(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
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
    ) -> Union[FinancialTransactionsList, SparseFinancialTransactionsList]: ...

    @validate_call
    def list_financial_transactions(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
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
    ) -> Union[FinancialTransactionsList, SparseFinancialTransactionsList]:
        """List financial transactions

        Used to list and search financial transactions.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name                 | Type                 | Sortable |
        | -------------------- | -------------------- | -------- |
        | id                   | Integer              | ✓        |
        | date                 | Timestamp            | ✓        |
        | amount               | Integer              | ✓        |
        | processId            | Integer              | ✓        |
        | processType          | String               | ✓        |
        | processAction        | String               | ✓        |
        | processIdentifier    | String               | ✓        |
        | billableAmount       | List <Integer> |          |
        | billableProduct      | String               |          |
        | billableAction       | String               |          |
        | billableProviderName | String               |          |
        | currency             | String               | ✓        |

        API reference: https://realtimeregister.com/docs/api/financial/listFinancialTransactions/

        :param filter: The conditions to select entities by, each made by a handle of
            FinancialTransactionFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_financial_transactions_serialize(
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
            '200': "FinancialTransactionsList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseFinancialTransactionsList" if _code.startswith("2") and _type is not None else _type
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
    def list_financial_transactions_with_http_info(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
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
    ) -> ApiResponse[FinancialTransactionsList]: ...

    @overload
    def list_financial_transactions_with_http_info(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[FinancialTransactionFields],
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
    ) -> ApiResponse[SparseFinancialTransactionsList]: ...

    @overload
    def list_financial_transactions_with_http_info(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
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
    ) -> Union[ApiResponse[FinancialTransactionsList], ApiResponse[SparseFinancialTransactionsList]]: ...

    @validate_call
    def list_financial_transactions_with_http_info(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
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
    ) -> Union[ApiResponse[FinancialTransactionsList], ApiResponse[SparseFinancialTransactionsList]]:
        """List financial transactions

        Used to list and search financial transactions.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name                 | Type                 | Sortable |
        | -------------------- | -------------------- | -------- |
        | id                   | Integer              | ✓        |
        | date                 | Timestamp            | ✓        |
        | amount               | Integer              | ✓        |
        | processId            | Integer              | ✓        |
        | processType          | String               | ✓        |
        | processAction        | String               | ✓        |
        | processIdentifier    | String               | ✓        |
        | billableAmount       | List <Integer> |          |
        | billableProduct      | String               |          |
        | billableAction       | String               |          |
        | billableProviderName | String               |          |
        | currency             | String               | ✓        |

        API reference: https://realtimeregister.com/docs/api/financial/listFinancialTransactions/

        :param filter: The conditions to select entities by, each made by a handle of
            FinancialTransactionFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_financial_transactions_serialize(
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
            '200': "FinancialTransactionsList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseFinancialTransactionsList" if _code.startswith("2") and _type is not None else _type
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



    def count_financial_transactions(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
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
        """How many records list_financial_transactions matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_financial_transactions(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_financial_transactions: the api's answer to a count holds no total")
        return total

    @overload
    def list_financial_transactions_pages(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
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
    ) -> Iterator[Page[FinancialTransactionsList, FinancialTransaction]]: ...

    @overload
    def list_financial_transactions_pages(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[FinancialTransactionFields],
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
    ) -> Iterator[Page[SparseFinancialTransactionsList, SparseFinancialTransaction]]: ...

    @overload
    def list_financial_transactions_pages(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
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
    ) -> Union[Iterator[Page[FinancialTransactionsList, FinancialTransaction]], Iterator[Page[SparseFinancialTransactionsList, SparseFinancialTransaction]]]: ...

    @validate_call
    def list_financial_transactions_pages(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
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
    ) -> Union[Iterator[Page[FinancialTransactionsList, FinancialTransaction]], Iterator[Page[SparseFinancialTransactionsList, SparseFinancialTransaction]]]:
        """Every page of list_financial_transactions, each fetched as the one before it is done.

        The same arguments as list_financial_transactions; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_financial_transactions reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_financial_transactions,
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
    def list_financial_transactions_all(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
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
    ) -> Iterator[FinancialTransaction]: ...

    @overload
    def list_financial_transactions_all(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[FinancialTransactionFields],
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
    ) -> Iterator[SparseFinancialTransaction]: ...

    @overload
    def list_financial_transactions_all(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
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
    ) -> Iterator[Union[FinancialTransaction, SparseFinancialTransaction]]: ...

    @validate_call
    def list_financial_transactions_all(
        self,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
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
    ) -> Iterator[Union[FinancialTransaction, SparseFinancialTransaction]]:
        """Every record of list_financial_transactions: the records of list_financial_transactions_pages, one after the other."""
        for _page in self.list_financial_transactions_pages(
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
    def export_financial_transactions(
        self,
        fields: Sequence[FinancialTransactionFields],
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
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
    ) -> Iterator[SparseFinancialTransaction]:
        """Every record list_financial_transactions matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_financial_transactions requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseFinancialTransaction]:
            _response_data = self._export_financial_transactions_send(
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
                    _record = read_sparse(SparseFinancialTransaction, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_financial_transactions_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[FinancialTransactionCondition]] = None,
        order: Optional[Sequence[FinancialTransactionOrder]] = None,
        fields: Optional[Sequence[FinancialTransactionFields]] = None,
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
        """Writes the export of list_financial_transactions into `sink` as the api sends it.

        The request of `export_financial_transactions`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_financial_transactions_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_financial_transactions_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_financial_transactions_serialize(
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
            '200': "FinancialTransactionsList",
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

    def _list_financial_transactions_serialize(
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
            from realtimeregister.models.financial_transaction_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "FinancialTransactionOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.financial_transaction_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "FinancialTransactionFields")))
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
            resource_path='/billing/financialtransactions',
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


