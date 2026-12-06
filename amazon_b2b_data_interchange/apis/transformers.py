from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_transformer_error import CreateTransformerErrorBody, create_transformer_error_mapper
from ..errors.delete_transformer_error import DeleteTransformerErrorBody, delete_transformer_error_mapper
from ..errors.get_transformer_error import GetTransformerErrorBody, get_transformer_error_mapper
from ..errors.get_transformer_job_error import GetTransformerJobErrorBody, get_transformer_job_error_mapper
from ..errors.list_transformers_error import ListTransformersErrorBody, list_transformers_error_mapper
from ..errors.start_transformer_job_error import StartTransformerJobErrorBody, start_transformer_job_error_mapper
from ..errors.update_transformer_error import UpdateTransformerErrorBody, update_transformer_error_mapper
from ..models.enums.x_amz_target_aws_b2_b_data_interchange_transformers_api import (
    XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr,
)
from ..models.enums.x_amz_target_delete_transformer import XAmzTargetDeleteTransformerOrStr
from ..models.enums.x_amz_target_get_transformer import XAmzTargetGetTransformerOrStr
from ..models.enums.x_amz_target_get_transformer_job import XAmzTargetGetTransformerJobOrStr
from ..models.enums.x_amz_target_list_transformers import XAmzTargetListTransformersOrStr
from ..models.enums.x_amz_target_start_transformer_job import XAmzTargetStartTransformerJobOrStr
from ..models.enums.x_amz_target_update_transformer import XAmzTargetUpdateTransformerOrStr
from ..server.server import Server


class Transformers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransformersWithRawResponse(client, server, auth)

    def create_transformer(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transformer. Amazon Web Services B2B Data Interchange currently supports two scenarios: Inbound
        EDI: the Amazon Web Services customer receives an EDI file from their trading partner. Amazon Web Services B2B
        Data Interchange converts this EDI file into a JSON or XML file with a service-defined structure. A mapping
        template provided by the customer, in JSONata or XSLT format, is optionally applied to this file to produce a
        JSON or XML file with the structure the customer requires. Outbound EDI: the Amazon Web Services customer has a
        JSON or XML file containing data that they wish to use in an EDI file. A mapping template, provided by the
        customer (in either JSONata or XSLT format) is applied to this file to generate a JSON or XML file in the
        service-defined structure. This file is then converted to an EDI file. The following fields are provided for
        backwards compatibility only: fileFormat, mappingTemplate, ediType, and sampleDocument. Use the mapping data
        type in place of mappingTemplate and fileFormat Use the sampleDocuments data type in place of sampleDocument Use
        either the inputConversion or outputConversion in place of ediType

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_transformer(x_amz_target, request_options=request_options))

    def delete_transformer(
        self, x_amz_target: XAmzTargetDeleteTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified transformer. A transformer can take an EDI file as input and transform it into a
        JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input
        and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_transformer(x_amz_target, request_options=request_options))

    def get_transformer(
        self, x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the details for the transformer specified by the transformer ID. A transformer can take an EDI file
        as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or
        XML-formatted document as input and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_transformer(x_amz_target, request_options=request_options))

    def get_transformer_job(
        self, x_amz_target: XAmzTargetGetTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the details of the transformer run, based on the Transformer job ID. If 30 days have elapsed since
        your transformer job was started, the system deletes it. So, if you run GetTransformerJob and supply a
        transformerId and transformerJobId for a job that was started more than 30 days previously, you receive a 404
        response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_transformer_job(x_amz_target, request_options=request_options))

    def list_transformers(
        self, x_amz_target: XAmzTargetListTransformersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the available transformers. A transformer can take an EDI file as input and transform it into a JSON-or
        XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and
        transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_transformers(x_amz_target, request_options=request_options))

    def start_transformer_job(
        self, x_amz_target: XAmzTargetStartTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Runs a job, using a transformer, to parse input EDI (electronic data interchange) file into the output
        structures used by Amazon Web Services B2B Data Interchange. If you only want to transform EDI (electronic data
        interchange) documents, you don't need to create profiles, partnerships or capabilities. Just create and
        configure a transformer, and then run the StartTransformerJob API to process your files. The system stores
        transformer jobs for 30 days. During that period, you can run GetTransformerJob and supply its transformerId and
        transformerJobId to return details of the job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_transformer_job(x_amz_target, request_options=request_options))

    def update_transformer(
        self, x_amz_target: XAmzTargetUpdateTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified parameters for a transformer. A transformer can take an EDI file as input and transform
        it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document
        as input and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_transformer(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TransformersWithRawResponse:
        return self._with_raw_response


class AsyncTransformers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransformersWithRawResponse(client, server, auth)

    async def create_transformer(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transformer. Amazon Web Services B2B Data Interchange currently supports two scenarios: Inbound
        EDI: the Amazon Web Services customer receives an EDI file from their trading partner. Amazon Web Services B2B
        Data Interchange converts this EDI file into a JSON or XML file with a service-defined structure. A mapping
        template provided by the customer, in JSONata or XSLT format, is optionally applied to this file to produce a
        JSON or XML file with the structure the customer requires. Outbound EDI: the Amazon Web Services customer has a
        JSON or XML file containing data that they wish to use in an EDI file. A mapping template, provided by the
        customer (in either JSONata or XSLT format) is applied to this file to generate a JSON or XML file in the
        service-defined structure. This file is then converted to an EDI file. The following fields are provided for
        backwards compatibility only: fileFormat, mappingTemplate, ediType, and sampleDocument. Use the mapping data
        type in place of mappingTemplate and fileFormat Use the sampleDocuments data type in place of sampleDocument Use
        either the inputConversion or outputConversion in place of ediType

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_transformer(x_amz_target, request_options=request_options))

    async def delete_transformer(
        self,
        x_amz_target: XAmzTargetDeleteTransformerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transformer. A transformer can take an EDI file as input and transform it into a
        JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input
        and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_transformer(x_amz_target, request_options=request_options))

    async def get_transformer(
        self, x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the details for the transformer specified by the transformer ID. A transformer can take an EDI file
        as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or
        XML-formatted document as input and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_transformer(x_amz_target, request_options=request_options))

    async def get_transformer_job(
        self,
        x_amz_target: XAmzTargetGetTransformerJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of the transformer run, based on the Transformer job ID. If 30 days have elapsed since
        your transformer job was started, the system deletes it. So, if you run GetTransformerJob and supply a
        transformerId and transformerJobId for a job that was started more than 30 days previously, you receive a 404
        response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_transformer_job(x_amz_target, request_options=request_options))

    async def list_transformers(
        self, x_amz_target: XAmzTargetListTransformersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the available transformers. A transformer can take an EDI file as input and transform it into a JSON-or
        XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and
        transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_transformers(x_amz_target, request_options=request_options))

    async def start_transformer_job(
        self,
        x_amz_target: XAmzTargetStartTransformerJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Runs a job, using a transformer, to parse input EDI (electronic data interchange) file into the output
        structures used by Amazon Web Services B2B Data Interchange. If you only want to transform EDI (electronic data
        interchange) documents, you don't need to create profiles, partnerships or capabilities. Just create and
        configure a transformer, and then run the StartTransformerJob API to process your files. The system stores
        transformer jobs for 30 days. During that period, you can run GetTransformerJob and supply its transformerId and
        transformerJobId to return details of the job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_transformer_job(x_amz_target, request_options=request_options)
        )

    async def update_transformer(
        self,
        x_amz_target: XAmzTargetUpdateTransformerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the specified parameters for a transformer. A transformer can take an EDI file as input and transform
        it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document
        as input and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_transformer(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTransformersWithRawResponse:
        return self._with_raw_response


class TransformersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transformer(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTransformerErrorBody]:
        """Creates a transformer. Amazon Web Services B2B Data Interchange currently supports two scenarios: Inbound
        EDI: the Amazon Web Services customer receives an EDI file from their trading partner. Amazon Web Services B2B
        Data Interchange converts this EDI file into a JSON or XML file with a service-defined structure. A mapping
        template provided by the customer, in JSONata or XSLT format, is optionally applied to this file to produce a
        JSON or XML file with the structure the customer requires. Outbound EDI: the Amazon Web Services customer has a
        JSON or XML file containing data that they wish to use in an EDI file. A mapping template, provided by the
        customer (in either JSONata or XSLT format) is applied to this file to generate a JSON or XML file in the
        service-defined structure. This file is then converted to an EDI file. The following fields are provided for
        backwards compatibility only: fileFormat, mappingTemplate, ediType, and sampleDocument. Use the mapping data
        type in place of mappingTemplate and fileFormat Use the sampleDocuments data type in place of sampleDocument Use
        either the inputConversion or outputConversion in place of ediType

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTransformer"),
            headers=[
                param[XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_transformer_error_mapper,
            request_options=request_options,
        )

    def delete_transformer(
        self, x_amz_target: XAmzTargetDeleteTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTransformerErrorBody]:
        """Deletes the specified transformer. A transformer can take an EDI file as input and transform it into a
        JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input
        and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTransformer"),
            headers=[
                param[XAmzTargetDeleteTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_transformer_error_mapper,
            request_options=request_options,
        )

    def get_transformer(
        self, x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTransformerErrorBody]:
        """Retrieves the details for the transformer specified by the transformer ID. A transformer can take an EDI file
        as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or
        XML-formatted document as input and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTransformer"),
            headers=[
                param[XAmzTargetGetTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_transformer_error_mapper,
            request_options=request_options,
        )

    def get_transformer_job(
        self, x_amz_target: XAmzTargetGetTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTransformerJobErrorBody]:
        """Returns the details of the transformer run, based on the Transformer job ID. If 30 days have elapsed since
        your transformer job was started, the system deletes it. So, if you run GetTransformerJob and supply a
        transformerId and transformerJobId for a job that was started more than 30 days previously, you receive a 404
        response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTransformerJob"),
            headers=[
                param[XAmzTargetGetTransformerJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_transformer_job_error_mapper,
            request_options=request_options,
        )

    def list_transformers(
        self, x_amz_target: XAmzTargetListTransformersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTransformersErrorBody]:
        """Lists the available transformers. A transformer can take an EDI file as input and transform it into a JSON-or
        XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and
        transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTransformers"),
            headers=[
                param[XAmzTargetListTransformersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_transformers_error_mapper,
            request_options=request_options,
        )

    def start_transformer_job(
        self, x_amz_target: XAmzTargetStartTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartTransformerJobErrorBody]:
        """Runs a job, using a transformer, to parse input EDI (electronic data interchange) file into the output
        structures used by Amazon Web Services B2B Data Interchange. If you only want to transform EDI (electronic data
        interchange) documents, you don't need to create profiles, partnerships or capabilities. Just create and
        configure a transformer, and then run the StartTransformerJob API to process your files. The system stores
        transformer jobs for 30 days. During that period, you can run GetTransformerJob and supply its transformerId and
        transformerJobId to return details of the job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartTransformerJob"),
            headers=[
                param[XAmzTargetStartTransformerJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_transformer_job_error_mapper,
            request_options=request_options,
        )

    def update_transformer(
        self, x_amz_target: XAmzTargetUpdateTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTransformerErrorBody]:
        """Updates the specified parameters for a transformer. A transformer can take an EDI file as input and transform
        it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document
        as input and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTransformer"),
            headers=[
                param[XAmzTargetUpdateTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_transformer_error_mapper,
            request_options=request_options,
        )


class AsyncTransformersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_transformer(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTransformerErrorBody]:
        """Creates a transformer. Amazon Web Services B2B Data Interchange currently supports two scenarios: Inbound
        EDI: the Amazon Web Services customer receives an EDI file from their trading partner. Amazon Web Services B2B
        Data Interchange converts this EDI file into a JSON or XML file with a service-defined structure. A mapping
        template provided by the customer, in JSONata or XSLT format, is optionally applied to this file to produce a
        JSON or XML file with the structure the customer requires. Outbound EDI: the Amazon Web Services customer has a
        JSON or XML file containing data that they wish to use in an EDI file. A mapping template, provided by the
        customer (in either JSONata or XSLT format) is applied to this file to generate a JSON or XML file in the
        service-defined structure. This file is then converted to an EDI file. The following fields are provided for
        backwards compatibility only: fileFormat, mappingTemplate, ediType, and sampleDocument. Use the mapping data
        type in place of mappingTemplate and fileFormat Use the sampleDocuments data type in place of sampleDocument Use
        either the inputConversion or outputConversion in place of ediType

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTransformer"),
            headers=[
                param[XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_transformer_error_mapper,
            request_options=request_options,
        )

    async def delete_transformer(
        self,
        x_amz_target: XAmzTargetDeleteTransformerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTransformerErrorBody]:
        """Deletes the specified transformer. A transformer can take an EDI file as input and transform it into a
        JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input
        and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTransformer"),
            headers=[
                param[XAmzTargetDeleteTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_transformer_error_mapper,
            request_options=request_options,
        )

    async def get_transformer(
        self, x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTransformerErrorBody]:
        """Retrieves the details for the transformer specified by the transformer ID. A transformer can take an EDI file
        as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or
        XML-formatted document as input and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTransformer"),
            headers=[
                param[XAmzTargetGetTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_transformer_error_mapper,
            request_options=request_options,
        )

    async def get_transformer_job(
        self,
        x_amz_target: XAmzTargetGetTransformerJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTransformerJobErrorBody]:
        """Returns the details of the transformer run, based on the Transformer job ID. If 30 days have elapsed since
        your transformer job was started, the system deletes it. So, if you run GetTransformerJob and supply a
        transformerId and transformerJobId for a job that was started more than 30 days previously, you receive a 404
        response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTransformerJob"),
            headers=[
                param[XAmzTargetGetTransformerJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_transformer_job_error_mapper,
            request_options=request_options,
        )

    async def list_transformers(
        self, x_amz_target: XAmzTargetListTransformersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTransformersErrorBody]:
        """Lists the available transformers. A transformer can take an EDI file as input and transform it into a JSON-or
        XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and
        transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTransformers"),
            headers=[
                param[XAmzTargetListTransformersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_transformers_error_mapper,
            request_options=request_options,
        )

    async def start_transformer_job(
        self,
        x_amz_target: XAmzTargetStartTransformerJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartTransformerJobErrorBody]:
        """Runs a job, using a transformer, to parse input EDI (electronic data interchange) file into the output
        structures used by Amazon Web Services B2B Data Interchange. If you only want to transform EDI (electronic data
        interchange) documents, you don't need to create profiles, partnerships or capabilities. Just create and
        configure a transformer, and then run the StartTransformerJob API to process your files. The system stores
        transformer jobs for 30 days. During that period, you can run GetTransformerJob and supply its transformerId and
        transformerJobId to return details of the job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartTransformerJob"),
            headers=[
                param[XAmzTargetStartTransformerJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_transformer_job_error_mapper,
            request_options=request_options,
        )

    async def update_transformer(
        self,
        x_amz_target: XAmzTargetUpdateTransformerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTransformerErrorBody]:
        """Updates the specified parameters for a transformer. A transformer can take an EDI file as input and transform
        it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document
        as input and transform it into an EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTransformer"),
            headers=[
                param[XAmzTargetUpdateTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_transformer_error_mapper,
            request_options=request_options,
        )
