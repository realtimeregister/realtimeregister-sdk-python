"""Realtime Register api client, for version 2.18.1 of the api."""


import warnings
from pydantic import validate_call, ConfigDict, Field, StrictFloat, StrictStr, StrictInt
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple, Union, overload
from typing_extensions import Annotated

from realtimeregister import tolerance
from pydantic import Field, StrictBool, StrictBytes, StrictInt, StrictStr
from typing import Any, Dict, List, Optional, Union
from typing_extensions import Annotated
from realtimeregister.models.auth_key_response import AuthKeyResponse
from realtimeregister.models.certificate import Certificate
from realtimeregister.models.certificate_format import CertificateFormat
from realtimeregister.models.certificate_response import CertificateResponse
from realtimeregister.models.certificates_list import CertificatesList
from realtimeregister.models.csr_info_response import CsrInfoResponse
from realtimeregister.models.decode_csr_command import DecodeCsrCommand
from realtimeregister.models.generate_auth_key_command import GenerateAuthKeyCommand
from realtimeregister.models.import_certificate_command import ImportCertificateCommand
from realtimeregister.models.reissue_certificate_command import ReissueCertificateCommand
from realtimeregister.models.renew_certificate_command import RenewCertificateCommand
from realtimeregister.models.request_certificate_command import RequestCertificateCommand
from realtimeregister.models.revoke_certificate_command import RevokeCertificateCommand
from realtimeregister.models.schedule_validation_call_command import ScheduleValidationCallCommand
from realtimeregister.models.send_subscriber_agreement_command import SendSubscriberAgreementCommand
from realtimeregister.models.ssl_product import SslProduct
from realtimeregister.models.ssl_products_list import SslProductsList
from realtimeregister.models.certificate_fields import CertificateFields
from realtimeregister.models.sparse_certificate import SparseCertificate
from realtimeregister.models.sparse_ssl_product import SparseSslProduct
from realtimeregister.models.certificate_filter import CertificateFilter
from realtimeregister.models.certificate_filter import CertificateCondition
from realtimeregister.models.certificate_order import CertificateOrder
from realtimeregister.models.sparse_certificates_list import SparseCertificatesList
from realtimeregister.models.certificate import Certificate
from realtimeregister.models.sparse_certificate import SparseCertificate
from realtimeregister.models.ssl_product_filter import SslProductFilter
from realtimeregister.models.ssl_product_filter import SslProductCondition
from realtimeregister.models.ssl_product_order import SslProductOrder
from realtimeregister.models.ssl_product_fields import SslProductFields
from realtimeregister.models.sparse_ssl_products_list import SparseSslProductsList
from realtimeregister.models.ssl_product import SslProduct
from realtimeregister.models.sparse_ssl_product import SparseSslProduct

from realtimeregister.api_client import ApiClient, RequestSerialized, trim_requested  # noqa: F401 - used by operations with query parameters
from realtimeregister.api_response import ApiResponse
from realtimeregister.exceptions import ApiError, ApiValueError  # noqa: F401 - used by the listings
from realtimeregister.filters import Filter, wire_list  # noqa: F401 - used by the listings
from realtimeregister.pagination import Page, Sink, _copy_export, paginate, read_sparse, stream_entities  # noqa: F401 - used by the listings
from realtimeregister.process_response import ProcessResponse, process_response  # noqa: F401 - used by the commands that start a process
from realtimeregister.models.quote_response import QuoteResponse  # noqa: F401 - used by the quote twins


class SslApi:
    """The ssl operations of the api: `client.ssl` on a RealtimeRegisterClient."""

    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client


    @validate_call
    def decode_csr(
        self,
        command: DecodeCsrCommand,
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
    ) -> CsrInfoResponse:
        """Decode CSR

        Used to decode a Certificate Signing Request.

        API reference: https://realtimeregister.com/docs/api/ssl/decodeCsr/

        :param command: The DecodeCsrCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._decode_csr_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "CsrInfoResponse",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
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
    def decode_csr_with_http_info(
        self,
        command: DecodeCsrCommand,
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
    ) -> ApiResponse[CsrInfoResponse]:
        """Decode CSR

        Used to decode a Certificate Signing Request.

        API reference: https://realtimeregister.com/docs/api/ssl/decodeCsr/

        :param command: The DecodeCsrCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._decode_csr_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "CsrInfoResponse",
            '500': "InternalSRSDetails",
            '401': None,
            '403': None,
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



    def _decode_csr_serialize(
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
            resource_path='/ssl/decodecsr',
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
    def download_certificate(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        *,
        format: Annotated[Optional[CertificateFormat], Field(description="The format to download the certificate in")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> bytes:
        """Download

        Used to download a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/downloadCertificate/

        The result is the bytes: the api sends them base64 encoded and this client
        decodes them (the `_with_http_info` variant keeps the base64 as `raw_data`).

        :param certificate_id: The certificate ID (required)
        :param format: The format to download the certificate in
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._download_certificate_serialize(
            certificate_id=certificate_id,
            format=format,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "bytes",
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
            trimmed=trim_requested({ 'format': format }),
        ).data


    @validate_call
    def download_certificate_with_http_info(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        *,
        format: Annotated[Optional[CertificateFormat], Field(description="The format to download the certificate in")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[bytes]:
        """Download

        Used to download a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/downloadCertificate/

        The result is the bytes: the api sends them base64 encoded and this client
        decodes them (the `_with_http_info` variant keeps the base64 as `raw_data`).

        :param certificate_id: The certificate ID (required)
        :param format: The format to download the certificate in
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._download_certificate_serialize(
            certificate_id=certificate_id,
            format=format,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "bytes",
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
            trimmed=trim_requested({ 'format': format }),
        )



    def _download_certificate_serialize(
        self,
        certificate_id,
        format,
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
        if certificate_id is not None:
            _path_params['certificateId'] = certificate_id
        # process the query parameters
        if format is not None:
            
            _query_params.append(('format', format.value))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if 'Accept' not in _header_params:
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/octet-stream', 
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ApiKeyAuth'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/ssl/certificates/{certificateId}/download',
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
    def generate_auth_key(
        self,
        command: GenerateAuthKeyCommand,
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
    ) -> AuthKeyResponse:
        """Generate authKey

        Used to generate an authKey for immediate issuance certificates.

        API reference: https://realtimeregister.com/docs/api/ssl/generateAuthKey/

        :param command: The GenerateAuthKeyCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._generate_auth_key_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "AuthKeyResponse",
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
    def generate_auth_key_with_http_info(
        self,
        command: GenerateAuthKeyCommand,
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
    ) -> ApiResponse[AuthKeyResponse]:
        """Generate authKey

        Used to generate an authKey for immediate issuance certificates.

        API reference: https://realtimeregister.com/docs/api/ssl/generateAuthKey/

        :param command: The GenerateAuthKeyCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._generate_auth_key_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "AuthKeyResponse",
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



    def _generate_auth_key_serialize(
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
            resource_path='/ssl/authkey',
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
    def get_certificate(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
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
    ) -> Certificate: ...

    @overload
    def get_certificate(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        *,
        fields: Sequence[CertificateFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseCertificate: ...

    @overload
    def get_certificate(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        *,
        fields: Optional[Sequence[CertificateFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Certificate, SparseCertificate]: ...

    @validate_call
    def get_certificate(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        *,
        fields: Optional[Sequence[CertificateFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[Certificate, SparseCertificate]:
        """Get

        Used to get information about a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/getCertificate/

        :param certificate_id: The certificate ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_certificate_serialize(
            certificate_id=certificate_id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Certificate",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseCertificate" if _code.startswith("2") and _type is not None else _type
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
    def get_certificate_with_http_info(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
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
    ) -> ApiResponse[Certificate]: ...

    @overload
    def get_certificate_with_http_info(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        *,
        fields: Sequence[CertificateFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseCertificate]: ...

    @overload
    def get_certificate_with_http_info(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        *,
        fields: Optional[Sequence[CertificateFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Certificate], ApiResponse[SparseCertificate]]: ...

    @validate_call
    def get_certificate_with_http_info(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        *,
        fields: Optional[Sequence[CertificateFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[Certificate], ApiResponse[SparseCertificate]]:
        """Get

        Used to get information about a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/getCertificate/

        :param certificate_id: The certificate ID (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_certificate_serialize(
            certificate_id=certificate_id,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "Certificate",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseCertificate" if _code.startswith("2") and _type is not None else _type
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



    def _get_certificate_serialize(
        self,
        certificate_id,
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
        if certificate_id is not None:
            _path_params['certificateId'] = certificate_id
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.certificate_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "CertificateFields")))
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
            resource_path='/ssl/certificates/{certificateId}',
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
    def get_ssl_product(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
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
    ) -> SslProduct: ...

    @overload
    def get_ssl_product(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
        *,
        fields: Sequence[SslProductFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseSslProduct: ...

    @overload
    def get_ssl_product(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
        *,
        fields: Optional[Sequence[SslProductFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[SslProduct, SparseSslProduct]: ...

    @validate_call
    def get_ssl_product(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
        *,
        fields: Optional[Sequence[SslProductFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[SslProduct, SparseSslProduct]:
        """Get SSL Product

        Used to get information about a SSL product

        API reference: https://realtimeregister.com/docs/api/ssl/getSslProduct/

        :param product: SSL product identifier (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_ssl_product_serialize(
            product=product,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "SslProduct",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseSslProduct" if _code.startswith("2") and _type is not None else _type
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
    def get_ssl_product_with_http_info(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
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
    ) -> ApiResponse[SslProduct]: ...

    @overload
    def get_ssl_product_with_http_info(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
        *,
        fields: Sequence[SslProductFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[SparseSslProduct]: ...

    @overload
    def get_ssl_product_with_http_info(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
        *,
        fields: Optional[Sequence[SslProductFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[SslProduct], ApiResponse[SparseSslProduct]]: ...

    @validate_call
    def get_ssl_product_with_http_info(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
        *,
        fields: Optional[Sequence[SslProductFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[ApiResponse[SslProduct], ApiResponse[SparseSslProduct]]:
        """Get SSL Product

        Used to get information about a SSL product

        API reference: https://realtimeregister.com/docs/api/ssl/getSslProduct/

        :param product: SSL product identifier (required)
        :param fields: Select fields to include in the response, comma separated list of field names. Requesting only the needed fields improves response time, especially when omitting relation fields. Identifying field(s) are always included. When this parameter is used, fields marked as required in the response schema are only present if they are selected
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._get_ssl_product_serialize(
            product=product,
            fields=fields,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "SslProduct",
            '404': None,
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseSslProduct" if _code.startswith("2") and _type is not None else _type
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
    def get_ssl_product_cached(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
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
    ) -> SslProduct: ...

    @overload
    def get_ssl_product_cached(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
        *,
        fields: Sequence[SslProductFields],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> SparseSslProduct: ...

    @overload
    def get_ssl_product_cached(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
        *,
        fields: Optional[Sequence[SslProductFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[SslProduct, SparseSslProduct]: ...

    @validate_call
    def get_ssl_product_cached(
        self,
        product: Annotated[StrictStr, Field(description="SSL product identifier")],
        *,
        fields: Optional[Sequence[SslProductFields]] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> Union[SslProduct, SparseSslProduct]:
        """get_ssl_product, answered from the client's cache for 86400 seconds after the api answered it.

        The plain get_ssl_product never touches the cache. The cache is the client's
        `cache=`, an in-memory map unless it was given one; what it stores is the
        answer as the api sent it, so changing a returned model never changes the cache.
        """  # noqa: E501
        from datetime import timedelta
        from realtimeregister.caching import cache_key
        _key = cache_key(self.api_client.configuration.host, self.api_client.customer, "get_ssl_product", product, fields)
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
                        return read_sparse(SparseSslProduct, _json.loads(_hit))
                    return SslProduct.from_json(_hit)
            except (ValueError, TypeError):
                # an entry this client cannot read back (corrupt, or written by another
                # version) is a miss: the api is asked again and the entry replaced
                pass
        _result = self.get_ssl_product(
            product=product,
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

    def _get_ssl_product_serialize(
        self,
        product,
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
        if product is not None:
            _path_params['product'] = product
        # process the query parameters
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.ssl_product_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "SslProductFields")))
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
            resource_path='/ssl/products/{product}',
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
    def import_certificate(
        self,
        command: ImportCertificateCommand,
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
        """Import SSL certificate

        Existing SSL certificates can be imported when migrating to Realtime Register. This can help maintain a complete
        overview of your certificates.

        API reference: https://realtimeregister.com/docs/api/ssl/importCertificate/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param command: The ImportCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._import_certificate_serialize(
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
    def import_certificate_with_http_info(
        self,
        command: ImportCertificateCommand,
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
        """Import SSL certificate

        Existing SSL certificates can be imported when migrating to Realtime Register. This can help maintain a complete
        overview of your certificates.

        API reference: https://realtimeregister.com/docs/api/ssl/importCertificate/

        :param command: The ImportCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._import_certificate_serialize(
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



    def _import_certificate_serialize(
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
            resource_path='/ssl/import',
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
    def list_certificates(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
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
    ) -> CertificatesList: ...

    @overload
    def list_certificates(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[CertificateFields],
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
    ) -> SparseCertificatesList: ...

    @overload
    def list_certificates(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[CertificateFields]] = None,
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
    ) -> Union[CertificatesList, SparseCertificatesList]: ...

    @validate_call
    def list_certificates(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[CertificateFields]] = None,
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
    ) -> Union[CertificatesList, SparseCertificatesList]:
        """List certificates

        Used to list and search certificates.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name                | Type                | Sortable |
        | ------------------- | ------------------- | -------- |
        | id                  | Integer             | ✓        |
        | domainName          | String              | ✓        |
        | validationType      | Enum                | ✓        |
        | certificateType     | Enum                | ✓        |
        | product             | String              | ✓        |
        | organization        | String              | ✓        |
        | department          | String              | ✓        |
        | providerId          | String              | ✓        |
        | postalCode          | String              | ✓        |
        | city                | String              | ✓        |
        | state               | String              | ✓        |
        | country             | String              | ✓        |
        | startDate           | Timestamp           | ✓        |
        | expiryDate          | Timestamp           | ✓        |
        | subscriptionEndDate | Timestamp           | ✓        |
        | contact             | String              | ✓        |
        | coc                 | String              | ✓        |
        | status              | Enum                | ✓        |
        | publicKeyAlgorithm  | Enum                | ✓        |
        | publicKeySize       | Integer             | ✓        |
        | fingerprint         | String              | ✓        |
        | process             | Integer             | ✓        |
        | addressLine         | List <String> |          |
        | san                 | List <String> |          |

        API reference: https://realtimeregister.com/docs/api/ssl/listCertificates/

        :param filter: The conditions to select entities by, each made by a handle of
            CertificateFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_certificates_serialize(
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
            '200': "CertificatesList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseCertificatesList" if _code.startswith("2") and _type is not None else _type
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
    def list_certificates_with_http_info(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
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
    ) -> ApiResponse[CertificatesList]: ...

    @overload
    def list_certificates_with_http_info(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[CertificateFields],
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
    ) -> ApiResponse[SparseCertificatesList]: ...

    @overload
    def list_certificates_with_http_info(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[CertificateFields]] = None,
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
    ) -> Union[ApiResponse[CertificatesList], ApiResponse[SparseCertificatesList]]: ...

    @validate_call
    def list_certificates_with_http_info(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[CertificateFields]] = None,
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
    ) -> Union[ApiResponse[CertificatesList], ApiResponse[SparseCertificatesList]]:
        """List certificates

        Used to list and search certificates.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name                | Type                | Sortable |
        | ------------------- | ------------------- | -------- |
        | id                  | Integer             | ✓        |
        | domainName          | String              | ✓        |
        | validationType      | Enum                | ✓        |
        | certificateType     | Enum                | ✓        |
        | product             | String              | ✓        |
        | organization        | String              | ✓        |
        | department          | String              | ✓        |
        | providerId          | String              | ✓        |
        | postalCode          | String              | ✓        |
        | city                | String              | ✓        |
        | state               | String              | ✓        |
        | country             | String              | ✓        |
        | startDate           | Timestamp           | ✓        |
        | expiryDate          | Timestamp           | ✓        |
        | subscriptionEndDate | Timestamp           | ✓        |
        | contact             | String              | ✓        |
        | coc                 | String              | ✓        |
        | status              | Enum                | ✓        |
        | publicKeyAlgorithm  | Enum                | ✓        |
        | publicKeySize       | Integer             | ✓        |
        | fingerprint         | String              | ✓        |
        | process             | Integer             | ✓        |
        | addressLine         | List <String> |          |
        | san                 | List <String> |          |

        API reference: https://realtimeregister.com/docs/api/ssl/listCertificates/

        :param filter: The conditions to select entities by, each made by a handle of
            CertificateFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_certificates_serialize(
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
            '200': "CertificatesList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseCertificatesList" if _code.startswith("2") and _type is not None else _type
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



    def count_certificates(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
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
        """How many records list_certificates matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_certificates(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_certificates: the api's answer to a count holds no total")
        return total

    @overload
    def list_certificates_pages(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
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
    ) -> Iterator[Page[CertificatesList, Certificate]]: ...

    @overload
    def list_certificates_pages(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[CertificateFields],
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
    ) -> Iterator[Page[SparseCertificatesList, SparseCertificate]]: ...

    @overload
    def list_certificates_pages(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[CertificateFields]] = None,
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
    ) -> Union[Iterator[Page[CertificatesList, Certificate]], Iterator[Page[SparseCertificatesList, SparseCertificate]]]: ...

    @validate_call
    def list_certificates_pages(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[CertificateFields]] = None,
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
    ) -> Union[Iterator[Page[CertificatesList, Certificate]], Iterator[Page[SparseCertificatesList, SparseCertificate]]]:
        """Every page of list_certificates, each fetched as the one before it is done.

        The same arguments as list_certificates; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_certificates reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_certificates,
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
    def list_certificates_all(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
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
    ) -> Iterator[Certificate]: ...

    @overload
    def list_certificates_all(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[CertificateFields],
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
    ) -> Iterator[SparseCertificate]: ...

    @overload
    def list_certificates_all(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[CertificateFields]] = None,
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
    ) -> Iterator[Union[Certificate, SparseCertificate]]: ...

    @validate_call
    def list_certificates_all(
        self,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[CertificateFields]] = None,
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
    ) -> Iterator[Union[Certificate, SparseCertificate]]:
        """Every record of list_certificates: the records of list_certificates_pages, one after the other."""
        for _page in self.list_certificates_pages(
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
    def export_certificates(
        self,
        fields: Sequence[CertificateFields],
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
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
    ) -> Iterator[SparseCertificate]:
        """Every record list_certificates matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_certificates requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseCertificate]:
            _response_data = self._export_certificates_send(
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
                    _record = read_sparse(SparseCertificate, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_certificates_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[CertificateCondition]] = None,
        order: Optional[Sequence[CertificateOrder]] = None,
        fields: Optional[Sequence[CertificateFields]] = None,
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
        """Writes the export of list_certificates into `sink` as the api sends it.

        The request of `export_certificates`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_certificates_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_certificates_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_certificates_serialize(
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
            '200': "CertificatesList",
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

    def _list_certificates_serialize(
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
            from realtimeregister.models.certificate_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "CertificateOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.certificate_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "CertificateFields")))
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
            resource_path='/ssl/certificates',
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
    def list_dcv_email_addresses(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        product: Annotated[Optional[StrictStr], Field(description="The product to get the email addresses for, this determines the certificate authority that is asked")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> List[str]:
        """List DCV email addresses

        Used to get a list of the email addresses that can be used for email based domain control validation

        API reference: https://realtimeregister.com/docs/api/ssl/listDcvEmailAddresses/

        :param domain_name: The domain name (required)
        :param product: The product to get the email addresses for, this determines the certificate authority that is asked
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._list_dcv_email_addresses_serialize(
            domain_name=domain_name,
            product=product,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "List[str]",
            '404': None,
            '503': "ProviderUnavailable",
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
            trimmed=trim_requested({ 'product': product }),
        ).data


    @validate_call
    def list_dcv_email_addresses_with_http_info(
        self,
        domain_name: Annotated[str, Field(min_length=3, strict=True, max_length=255, description="The domain name")],
        *,
        product: Annotated[Optional[StrictStr], Field(description="The product to get the email addresses for, this determines the certificate authority that is asked")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
    ) -> ApiResponse[List[str]]:
        """List DCV email addresses

        Used to get a list of the email addresses that can be used for email based domain control validation

        API reference: https://realtimeregister.com/docs/api/ssl/listDcvEmailAddresses/

        :param domain_name: The domain name (required)
        :param product: The product to get the email addresses for, this determines the certificate authority that is asked
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._list_dcv_email_addresses_serialize(
            domain_name=domain_name,
            product=product,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "List[str]",
            '404': None,
            '503': "ProviderUnavailable",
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
            trimmed=trim_requested({ 'product': product }),
        )



    def _list_dcv_email_addresses_serialize(
        self,
        domain_name,
        product,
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
        if product is not None:
            
            _query_params.append(('product', product))
            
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
            resource_path='/ssl/dcvemailaddresslist/{domainName}',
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
    def list_ssl_products(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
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
    ) -> SslProductsList: ...

    @overload
    def list_ssl_products(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[SslProductFields],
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
    ) -> SparseSslProductsList: ...

    @overload
    def list_ssl_products(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Union[SslProductsList, SparseSslProductsList]: ...

    @validate_call
    def list_ssl_products(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Union[SslProductsList, SparseSslProductsList]:
        """List SSL Products

        Used to list ssl products.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name            | Type                 | Sortable |
        | --------------- | -------------------- | -------- |
        | product         | String               | ✓        |
        | brand           | String               | ✓        |
        | name            | String               | ✓        |
        | validationType  | Enum                 | ✓        |
        | certificateType | Enum                 | ✓        |
        | features        | List <Enum>    |          |
        | periods         | List <Integer> |          |
        | renewFrom       | List <String>  |          |
        | warranty        | Integer              | ✓        |
        | issueTime       | String               | ✓        |
        | includedDomains | Integer              | ✓        |
        | maxDomains      | Integer              | ✓        |

        API reference: https://realtimeregister.com/docs/api/ssl/listSslProducts/

        :param filter: The conditions to select entities by, each made by a handle of
            SslProductFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_ssl_products_serialize(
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
            '200': "SslProductsList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseSslProductsList" if _code.startswith("2") and _type is not None else _type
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
    def list_ssl_products_with_http_info(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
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
    ) -> ApiResponse[SslProductsList]: ...

    @overload
    def list_ssl_products_with_http_info(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[SslProductFields],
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
    ) -> ApiResponse[SparseSslProductsList]: ...

    @overload
    def list_ssl_products_with_http_info(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Union[ApiResponse[SslProductsList], ApiResponse[SparseSslProductsList]]: ...

    @validate_call
    def list_ssl_products_with_http_info(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Union[ApiResponse[SslProductsList], ApiResponse[SparseSslProductsList]]:
        """List SSL Products

        Used to list ssl products.

        The request parameters are expected in the generic listing request format, available filter and order fields are
        listed below.

        | Name            | Type                 | Sortable |
        | --------------- | -------------------- | -------- |
        | product         | String               | ✓        |
        | brand           | String               | ✓        |
        | name            | String               | ✓        |
        | validationType  | Enum                 | ✓        |
        | certificateType | Enum                 | ✓        |
        | features        | List <Enum>    |          |
        | periods         | List <Integer> |          |
        | renewFrom       | List <String>  |          |
        | warranty        | Integer              | ✓        |
        | issueTime       | String               | ✓        |
        | includedDomains | Integer              | ✓        |
        | maxDomains      | Integer              | ✓        |

        API reference: https://realtimeregister.com/docs/api/ssl/listSslProducts/

        :param filter: The conditions to select entities by, each made by a handle of
            SslProductFilter, whose `field(name)` takes any other field. Every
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

        _param = self._list_ssl_products_serialize(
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
            '200': "SslProductsList",
            '403': None,
            '500': "InternalSRSDetails",
            '401': None,
            '400': "SrsError",
        }
        if fields is not None:
            # a selection answers with the Sparse model, so that is what the body is read as
            _response_types_map = {
                _code: "SparseSslProductsList" if _code.startswith("2") and _type is not None else _type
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



    def count_ssl_products(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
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
        """How many records list_ssl_products matches, without reading any.

        `filter` and `q` select them as they do on the listing. It asks with `limit=0`,
        which the api answers with the count alone.
        """  # noqa: E501
        listing = self.list_ssl_products(
            filter=filter,
            q=q,
            limit=0,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        total = listing.pagination.total
        if total is None:
            raise ApiError(status=200, reason="list_ssl_products: the api's answer to a count holds no total")
        return total

    @overload
    def list_ssl_products_pages(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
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
    ) -> Iterator[Page[SslProductsList, SslProduct]]: ...

    @overload
    def list_ssl_products_pages(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[SslProductFields],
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
    ) -> Iterator[Page[SparseSslProductsList, SparseSslProduct]]: ...

    @overload
    def list_ssl_products_pages(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Union[Iterator[Page[SslProductsList, SslProduct]], Iterator[Page[SparseSslProductsList, SparseSslProduct]]]: ...

    @validate_call
    def list_ssl_products_pages(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Union[Iterator[Page[SslProductsList, SslProduct]], Iterator[Page[SparseSslProductsList, SparseSslProduct]]]:
        """Every page of list_ssl_products, each fetched as the one before it is done.

        The same arguments as list_ssl_products; `offset` is where to start, `limit` the page
        size. Each Page holds one answer - the Sparse one when `fields` is given - and
        iterates its records. Pages are separate requests, so records that change while
        you walk can come twice or not at all; export_ssl_products reads them in one.
        """  # noqa: E501
        return paginate(
            self.list_ssl_products,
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
    def list_ssl_products_all(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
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
    ) -> Iterator[SslProduct]: ...

    @overload
    def list_ssl_products_all(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[SslProductFields],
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
    ) -> Iterator[SparseSslProduct]: ...

    @overload
    def list_ssl_products_all(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Iterator[Union[SslProduct, SparseSslProduct]]: ...

    @validate_call
    def list_ssl_products_all(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Iterator[Union[SslProduct, SparseSslProduct]]:
        """Every record of list_ssl_products: the records of list_ssl_products_pages, one after the other."""
        for _page in self.list_ssl_products_pages(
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
    def export_ssl_products(
        self,
        fields: Sequence[SslProductFields],
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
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
    ) -> Iterator[SparseSslProduct]:
        """Every record list_ssl_products matches, in one request, each read as it arrives.

        `fields` names what a record carries besides its identifying fields; `filter`,
        `order` and `q` select and sort as on the listing. One request, so nothing shifts
        between pages while you read, and the body is never held whole. Each record is
        the Sparse model, every property optional: what was not selected reads None.
        """  # noqa: E501
        if not fields:
            raise ApiValueError("export_ssl_products requires a `fields` selection: an export carries the identifying fields and the ones it names, nothing else, so nothing was sent")

        # refused above at the call; the request goes out when the first record is asked for
        def _records() -> Iterator[SparseSslProduct]:
            _response_data = self._export_ssl_products_send(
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
                    _record = read_sparse(SparseSslProduct, _entity)
                yield _record
        return _records()

    # a sink is checked for its `write` (Sink is runtime_checkable), not validated as a model
    @validate_call(config=ConfigDict(arbitrary_types_allowed=True))
    def export_ssl_products_to(
        self,
        sink: Sink,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
        """Writes the export of list_ssl_products into `sink` as the api sends it.

        The request of `export_ssl_products`, but the body is copied to `sink` as it
        arrives instead of read into models: nothing is held whole, and the file keeps
        exactly what the api sent. `sink` is anything with a binary `write` (an open file,
        `io.BytesIO`, a socket's `makefile("wb")`). Without `fields` a record carries its identifying fields
        only. Returns the number of bytes written.
        """  # noqa: E501
        _response_data = self._export_ssl_products_send(
            filter=filter,
            order=order,
            fields=fields,
            q=q,
            _request_timeout=_request_timeout,
            _headers=_headers,
        )
        return _copy_export(_response_data.response, sink, _chunk_size)

    def _export_ssl_products_send(
        self,
        filter,
        order,
        fields,
        q,
        _request_timeout,
        _headers,
    ) -> Any:
        """Sends the listing's request with `export=true` and hands back the unread answer."""
        _method, _url, _header_params, _body, _post_params = self._list_ssl_products_serialize(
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
            '200': "SslProductsList",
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

    @overload
    def list_ssl_products_cached(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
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
    ) -> SslProductsList: ...

    @overload
    def list_ssl_products_cached(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Sequence[SslProductFields],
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
    ) -> SparseSslProductsList: ...

    @overload
    def list_ssl_products_cached(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Union[SslProductsList, SparseSslProductsList]: ...

    @validate_call
    def list_ssl_products_cached(
        self,
        *,
        filter: Optional[Sequence[SslProductCondition]] = None,
        order: Optional[Sequence[SslProductOrder]] = None,
        offset: Annotated[Optional[Annotated[int, Field(strict=True, ge=0)]], Field(description="The offset to start at")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=250, strict=True, ge=0)]], Field(description="The number of entities to request, defaults to 10. A count only query can be done with a limit of 0.")] = None,
        fields: Optional[Sequence[SslProductFields]] = None,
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
    ) -> Union[SslProductsList, SparseSslProductsList]:
        """list_ssl_products, answered from the client's cache for 86400 seconds after the api answered it.

        The plain list_ssl_products never touches the cache. The cache is the client's
        `cache=`, an in-memory map unless it was given one; what it stores is the
        answer as the api sent it, so changing a returned model never changes the cache.
        """  # noqa: E501
        from datetime import timedelta
        from realtimeregister.caching import cache_key
        _key = cache_key(self.api_client.configuration.host, self.api_client.customer, "list_ssl_products", filter, order, offset, limit, fields, q, total)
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
                        return read_sparse(SparseSslProductsList, _json.loads(_hit))
                    return SslProductsList.from_json(_hit)
            except (ValueError, TypeError):
                # an entry this client cannot read back (corrupt, or written by another
                # version) is a miss: the api is asked again and the entry replaced
                pass
        _result = self.list_ssl_products(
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

    def _list_ssl_products_serialize(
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
            from realtimeregister.models.ssl_product_order import WIRE_VALUES as _order_values
            _query_params.append(('order', wire_list(order, _order_values, "SslProductOrder")))
        if offset is not None:
            
            _query_params.append(('offset', offset))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        # the api's names comma separated; no names is no selection
        if fields:
            from realtimeregister.models.ssl_product_fields import WIRE_NAMES as _field_names
            _query_params.append(('fields', wire_list(fields, _field_names, "SslProductFields")))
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
            resource_path='/ssl/products',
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
    def reissue_certificate(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        command: ReissueCertificateCommand,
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
    ) -> ProcessResponse[CertificateResponse]:
        """Reissue

        Used to reissue a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/reissueCertificate/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param certificate_id: The certificate ID (required)
        :param command: The ReissueCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[CertificateResponse]
        """ # noqa: E501

        _param = self._reissue_certificate_serialize(
            certificate_id=certificate_id,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CertificateResponse",
            '202': "CertificateResponse",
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
    def reissue_certificate_with_http_info(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        command: ReissueCertificateCommand,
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
    ) -> ApiResponse[CertificateResponse]:
        """Reissue

        Used to reissue a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/reissueCertificate/

        :param certificate_id: The certificate ID (required)
        :param command: The ReissueCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._reissue_certificate_serialize(
            certificate_id=certificate_id,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CertificateResponse",
            '202': "CertificateResponse",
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
    def reissue_certificate_as_quote(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        command: ReissueCertificateCommand,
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
        """What reissue_certificate would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._reissue_certificate_serialize(
            certificate_id=certificate_id,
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

    def _reissue_certificate_serialize(
        self,
        certificate_id,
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
        if certificate_id is not None:
            _path_params['certificateId'] = certificate_id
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
            resource_path='/ssl/certificates/{certificateId}/reissue',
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
    def renew_certificate(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        command: RenewCertificateCommand,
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
    ) -> ProcessResponse[CertificateResponse]:
        """Renew

        Used to renew a certificate that is about to expire

        API reference: https://realtimeregister.com/docs/api/ssl/renewCertificate/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param certificate_id: The certificate ID (required)
        :param command: The RenewCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[CertificateResponse]
        """ # noqa: E501

        _param = self._renew_certificate_serialize(
            certificate_id=certificate_id,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CertificateResponse",
            '202': "CertificateResponse",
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
    def renew_certificate_with_http_info(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        command: RenewCertificateCommand,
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
    ) -> ApiResponse[CertificateResponse]:
        """Renew

        Used to renew a certificate that is about to expire

        API reference: https://realtimeregister.com/docs/api/ssl/renewCertificate/

        :param certificate_id: The certificate ID (required)
        :param command: The RenewCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._renew_certificate_serialize(
            certificate_id=certificate_id,
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CertificateResponse",
            '202': "CertificateResponse",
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
    def renew_certificate_as_quote(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        command: RenewCertificateCommand,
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
        """What renew_certificate would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._renew_certificate_serialize(
            certificate_id=certificate_id,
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

    def _renew_certificate_serialize(
        self,
        certificate_id,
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
        if certificate_id is not None:
            _path_params['certificateId'] = certificate_id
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
            resource_path='/ssl/certificates/{certificateId}/renew',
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
    def request_certificate(
        self,
        command: RequestCertificateCommand,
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
    ) -> ProcessResponse[CertificateResponse]:
        """Request

        Used to request a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/requestCertificate/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param command: The RequestCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[CertificateResponse]
        """ # noqa: E501

        _param = self._request_certificate_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CertificateResponse",
            '202': "CertificateResponse",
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
    def request_certificate_with_http_info(
        self,
        command: RequestCertificateCommand,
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
    ) -> ApiResponse[CertificateResponse]:
        """Request

        Used to request a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/requestCertificate/

        :param command: The RequestCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._request_certificate_serialize(
            command=command,
            _headers=_headers,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '201': "CertificateResponse",
            '202': "CertificateResponse",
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
    def request_certificate_as_quote(
        self,
        command: RequestCertificateCommand,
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
        """What request_certificate would cost, without running it.

        The same request with the api's `quote=true`: the same arguments and body, and
        the api answers with the price instead of acting on it.
        """  # noqa: E501
        _param = self._request_certificate_serialize(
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

    def _request_certificate_serialize(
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
            resource_path='/ssl/certificates',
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
    def revoke_certificate(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        command: RevokeCertificateCommand,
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
        """Revoke

        Used to revoke a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/revokeCertificate/

        Starts a process, so this returns a ProcessResponse: the body as `result`, the
        process id as `process_id` (what the notifications and get_process refer to;
        None when the api sent none), and `is_async` - True when the api answered 202:
        it accepted the command and a notification follows. A failure raises an
        ApiError carrying the same `process_id`.

        :param certificate_id: The certificate ID (required)
        :param command: The RevokeCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        :return: ProcessResponse[None]
        """ # noqa: E501

        _param = self._revoke_certificate_serialize(
            certificate_id=certificate_id,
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
    def revoke_certificate_with_http_info(
        self,
        certificate_id: Annotated[StrictInt, Field(description="The certificate ID")],
        command: RevokeCertificateCommand,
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
        """Revoke

        Used to revoke a certificate

        API reference: https://realtimeregister.com/docs/api/ssl/revokeCertificate/

        :param certificate_id: The certificate ID (required)
        :param command: The RevokeCertificateCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._revoke_certificate_serialize(
            certificate_id=certificate_id,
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



    def _revoke_certificate_serialize(
        self,
        certificate_id,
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
        if certificate_id is not None:
            _path_params['certificateId'] = certificate_id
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
            method='DELETE',
            resource_path='/ssl/certificates/{certificateId}',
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
    def schedule_validation_call(
        self,
        process_id: Annotated[StrictInt, Field(description="The process ID")],
        command: ScheduleValidationCallCommand,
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
        """Schedule validation call

        Used to schedule a validation call. This call is only available for Sectigo products.

        API reference: https://realtimeregister.com/docs/api/ssl/scheduleValidationCall/

        :param process_id: The process ID (required)
        :param command: The ScheduleValidationCallCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._schedule_validation_call_serialize(
            process_id=process_id,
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
        ).data


    @validate_call
    def schedule_validation_call_with_http_info(
        self,
        process_id: Annotated[StrictInt, Field(description="The process ID")],
        command: ScheduleValidationCallCommand,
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
        """Schedule validation call

        Used to schedule a validation call. This call is only available for Sectigo products.

        API reference: https://realtimeregister.com/docs/api/ssl/scheduleValidationCall/

        :param process_id: The process ID (required)
        :param command: The ScheduleValidationCallCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._schedule_validation_call_serialize(
            process_id=process_id,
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



    def _schedule_validation_call_serialize(
        self,
        process_id,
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
        if process_id is not None:
            _path_params['processId'] = process_id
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
            resource_path='/processes/{processId}/schedule-validation-call',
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
    def send_subscriber_agreement(
        self,
        process_id: Annotated[StrictInt, Field(description="The process ID")],
        command: SendSubscriberAgreementCommand,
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
        """Send subscriber agreement

        Used to send a subscriber agreement for a certificate. This call is only available for Sectigo products.

        API reference: https://realtimeregister.com/docs/api/ssl/sendSubscriberAgreement/

        :param process_id: The process ID (required)
        :param command: The SendSubscriberAgreementCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._send_subscriber_agreement_serialize(
            process_id=process_id,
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
        ).data


    @validate_call
    def send_subscriber_agreement_with_http_info(
        self,
        process_id: Annotated[StrictInt, Field(description="The process ID")],
        command: SendSubscriberAgreementCommand,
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
        """Send subscriber agreement

        Used to send a subscriber agreement for a certificate. This call is only available for Sectigo products.

        API reference: https://realtimeregister.com/docs/api/ssl/sendSubscriberAgreement/

        :param process_id: The process ID (required)
        :param command: The SendSubscriberAgreementCommand to send. (required)
        :param _request_timeout: The deadline of this call in seconds, or a (connect, read)
            pair, in place of the client's `Timeouts`.
        :param _headers: Headers to add to this request.
        """ # noqa: E501

        _param = self._send_subscriber_agreement_serialize(
            process_id=process_id,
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



    def _send_subscriber_agreement_serialize(
        self,
        process_id,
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
        if process_id is not None:
            _path_params['processId'] = process_id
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
            resource_path='/processes/{processId}/send-subscriber-agreement',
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


