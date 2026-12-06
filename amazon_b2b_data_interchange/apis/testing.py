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
from ..errors.create_starter_mapping_template_error import (
    CreateStarterMappingTemplateErrorBody,
    create_starter_mapping_template_error_mapper,
)
from ..errors.generate_mapping_error import GenerateMappingErrorBody, generate_mapping_error_mapper
from ..errors.test_conversion_error import TestConversionErrorBody, test_conversion_error_mapper
from ..errors.test_mapping_error import TestMappingErrorBody, test_mapping_error_mapper
from ..errors.test_parsing_error import TestParsingErrorBody, test_parsing_error_mapper
from ..models.enums.x_amz_target_aws_b2_b_data_interchange_testing_api import (
    XAmzTargetAwsB2BDataInterchangeTestingApiOrStr,
)
from ..models.enums.x_amz_target_generate_mapping import XAmzTargetGenerateMappingOrStr
from ..models.enums.x_amz_target_test_conversion import XAmzTargetTestConversionOrStr
from ..models.enums.x_amz_target_test_mapping import XAmzTargetTestMappingOrStr
from ..models.enums.x_amz_target_test_parsing import XAmzTargetTestParsingOrStr
from ..server.server import Server


class Testing:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TestingWithRawResponse(client, server, auth)

    def create_starter_mapping_template(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeTestingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Amazon Web Services B2B Data Interchange uses a mapping template in JSONata or XSLT format to transform a
        customer input file into a JSON or XML file that can be converted to EDI. If you provide a sample EDI file with
        the same structure as the EDI files that you wish to generate, then the service can generate a mapping template.
        The starter template contains placeholder values which you can replace with JSONata or XSLT expressions to take
        data from your input file and insert it into the JSON or XML file that is used to generate the EDI. If you do
        not provide a sample EDI file, then the service can generate a mapping template based on the EDI settings in the
        templateDetails parameter. Currently, we only support generating a template that can generate the input to
        produce an Outbound X12 EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_starter_mapping_template(x_amz_target, request_options=request_options)
        )

    def generate_mapping(
        self, x_amz_target: XAmzTargetGenerateMappingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Takes sample input and output documents and uses Amazon Bedrock to generate a mapping automatically.
        Depending on the accuracy and other factors, you can then edit the mapping for your needs. Before you can use
        the AI-assisted feature for Amazon Web Services B2B Data Interchange you must enable models in Amazon Bedrock.
        For details, see AI-assisted template mapping prerequisites in the Amazon Web Services B2B Data Interchange User
        guide. To generate a mapping, perform the following steps: Start with an X12 EDI document to use as the input.
        Call TestMapping using your EDI document. Use the output from the TestMapping operation as either input or
        output for your GenerateMapping call, along with your sample file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.generate_mapping(x_amz_target, request_options=request_options))

    def test_conversion(
        self, x_amz_target: XAmzTargetTestConversionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This operation mimics the latter half of a typical Outbound EDI request. It takes an input JSON/XML in the
        B2Bi shape as input, converts it to an X12 EDI string, and return that string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.test_conversion(x_amz_target, request_options=request_options))

    def test_mapping(
        self, x_amz_target: XAmzTargetTestMappingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Maps the input file according to the provided template file. The API call downloads the file contents from
        the Amazon S3 location, and passes the contents in as a string, to the inputFileContent parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.test_mapping(x_amz_target, request_options=request_options))

    def test_parsing(
        self, x_amz_target: XAmzTargetTestParsingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Parses the input EDI (electronic data interchange) file. The input file has a file size limit of 250 KB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.test_parsing(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TestingWithRawResponse:
        return self._with_raw_response


class AsyncTesting:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTestingWithRawResponse(client, server, auth)

    async def create_starter_mapping_template(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeTestingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Amazon Web Services B2B Data Interchange uses a mapping template in JSONata or XSLT format to transform a
        customer input file into a JSON or XML file that can be converted to EDI. If you provide a sample EDI file with
        the same structure as the EDI files that you wish to generate, then the service can generate a mapping template.
        The starter template contains placeholder values which you can replace with JSONata or XSLT expressions to take
        data from your input file and insert it into the JSON or XML file that is used to generate the EDI. If you do
        not provide a sample EDI file, then the service can generate a mapping template based on the EDI settings in the
        templateDetails parameter. Currently, we only support generating a template that can generate the input to
        produce an Outbound X12 EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_starter_mapping_template(x_amz_target, request_options=request_options)
        )

    async def generate_mapping(
        self, x_amz_target: XAmzTargetGenerateMappingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Takes sample input and output documents and uses Amazon Bedrock to generate a mapping automatically.
        Depending on the accuracy and other factors, you can then edit the mapping for your needs. Before you can use
        the AI-assisted feature for Amazon Web Services B2B Data Interchange you must enable models in Amazon Bedrock.
        For details, see AI-assisted template mapping prerequisites in the Amazon Web Services B2B Data Interchange User
        guide. To generate a mapping, perform the following steps: Start with an X12 EDI document to use as the input.
        Call TestMapping using your EDI document. Use the output from the TestMapping operation as either input or
        output for your GenerateMapping call, along with your sample file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.generate_mapping(x_amz_target, request_options=request_options))

    async def test_conversion(
        self, x_amz_target: XAmzTargetTestConversionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This operation mimics the latter half of a typical Outbound EDI request. It takes an input JSON/XML in the
        B2Bi shape as input, converts it to an X12 EDI string, and return that string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.test_conversion(x_amz_target, request_options=request_options))

    async def test_mapping(
        self, x_amz_target: XAmzTargetTestMappingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Maps the input file according to the provided template file. The API call downloads the file contents from
        the Amazon S3 location, and passes the contents in as a string, to the inputFileContent parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.test_mapping(x_amz_target, request_options=request_options))

    async def test_parsing(
        self, x_amz_target: XAmzTargetTestParsingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Parses the input EDI (electronic data interchange) file. The input file has a file size limit of 250 KB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.test_parsing(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTestingWithRawResponse:
        return self._with_raw_response


class TestingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_starter_mapping_template(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeTestingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStarterMappingTemplateErrorBody]:
        """Amazon Web Services B2B Data Interchange uses a mapping template in JSONata or XSLT format to transform a
        customer input file into a JSON or XML file that can be converted to EDI. If you provide a sample EDI file with
        the same structure as the EDI files that you wish to generate, then the service can generate a mapping template.
        The starter template contains placeholder values which you can replace with JSONata or XSLT expressions to take
        data from your input file and insert it into the JSON or XML file that is used to generate the EDI. If you do
        not provide a sample EDI file, then the service can generate a mapping template based on the EDI settings in the
        templateDetails parameter. Currently, we only support generating a template that can generate the input to
        produce an Outbound X12 EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateStarterMappingTemplate"),
            headers=[
                param[XAmzTargetAwsB2BDataInterchangeTestingApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_starter_mapping_template_error_mapper,
            request_options=request_options,
        )

    def generate_mapping(
        self, x_amz_target: XAmzTargetGenerateMappingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateMappingErrorBody]:
        """Takes sample input and output documents and uses Amazon Bedrock to generate a mapping automatically.
        Depending on the accuracy and other factors, you can then edit the mapping for your needs. Before you can use
        the AI-assisted feature for Amazon Web Services B2B Data Interchange you must enable models in Amazon Bedrock.
        For details, see AI-assisted template mapping prerequisites in the Amazon Web Services B2B Data Interchange User
        guide. To generate a mapping, perform the following steps: Start with an X12 EDI document to use as the input.
        Call TestMapping using your EDI document. Use the output from the TestMapping operation as either input or
        output for your GenerateMapping call, along with your sample file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateMapping"),
            headers=[
                param[XAmzTargetGenerateMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_mapping_error_mapper,
            request_options=request_options,
        )

    def test_conversion(
        self, x_amz_target: XAmzTargetTestConversionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestConversionErrorBody]:
        """This operation mimics the latter half of a typical Outbound EDI request. It takes an input JSON/XML in the
        B2Bi shape as input, converts it to an X12 EDI string, and return that string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestConversion"),
            headers=[
                param[XAmzTargetTestConversionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_conversion_error_mapper,
            request_options=request_options,
        )

    def test_mapping(
        self, x_amz_target: XAmzTargetTestMappingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestMappingErrorBody]:
        """Maps the input file according to the provided template file. The API call downloads the file contents from
        the Amazon S3 location, and passes the contents in as a string, to the inputFileContent parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestMapping"),
            headers=[
                param[XAmzTargetTestMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_mapping_error_mapper,
            request_options=request_options,
        )

    def test_parsing(
        self, x_amz_target: XAmzTargetTestParsingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestParsingErrorBody]:
        """Parses the input EDI (electronic data interchange) file. The input file has a file size limit of 250 KB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestParsing"),
            headers=[
                param[XAmzTargetTestParsingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_parsing_error_mapper,
            request_options=request_options,
        )


class AsyncTestingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_starter_mapping_template(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeTestingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStarterMappingTemplateErrorBody]:
        """Amazon Web Services B2B Data Interchange uses a mapping template in JSONata or XSLT format to transform a
        customer input file into a JSON or XML file that can be converted to EDI. If you provide a sample EDI file with
        the same structure as the EDI files that you wish to generate, then the service can generate a mapping template.
        The starter template contains placeholder values which you can replace with JSONata or XSLT expressions to take
        data from your input file and insert it into the JSON or XML file that is used to generate the EDI. If you do
        not provide a sample EDI file, then the service can generate a mapping template based on the EDI settings in the
        templateDetails parameter. Currently, we only support generating a template that can generate the input to
        produce an Outbound X12 EDI file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateStarterMappingTemplate"),
            headers=[
                param[XAmzTargetAwsB2BDataInterchangeTestingApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_starter_mapping_template_error_mapper,
            request_options=request_options,
        )

    async def generate_mapping(
        self, x_amz_target: XAmzTargetGenerateMappingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateMappingErrorBody]:
        """Takes sample input and output documents and uses Amazon Bedrock to generate a mapping automatically.
        Depending on the accuracy and other factors, you can then edit the mapping for your needs. Before you can use
        the AI-assisted feature for Amazon Web Services B2B Data Interchange you must enable models in Amazon Bedrock.
        For details, see AI-assisted template mapping prerequisites in the Amazon Web Services B2B Data Interchange User
        guide. To generate a mapping, perform the following steps: Start with an X12 EDI document to use as the input.
        Call TestMapping using your EDI document. Use the output from the TestMapping operation as either input or
        output for your GenerateMapping call, along with your sample file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateMapping"),
            headers=[
                param[XAmzTargetGenerateMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_mapping_error_mapper,
            request_options=request_options,
        )

    async def test_conversion(
        self, x_amz_target: XAmzTargetTestConversionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestConversionErrorBody]:
        """This operation mimics the latter half of a typical Outbound EDI request. It takes an input JSON/XML in the
        B2Bi shape as input, converts it to an X12 EDI string, and return that string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestConversion"),
            headers=[
                param[XAmzTargetTestConversionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_conversion_error_mapper,
            request_options=request_options,
        )

    async def test_mapping(
        self, x_amz_target: XAmzTargetTestMappingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestMappingErrorBody]:
        """Maps the input file according to the provided template file. The API call downloads the file contents from
        the Amazon S3 location, and passes the contents in as a string, to the inputFileContent parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestMapping"),
            headers=[
                param[XAmzTargetTestMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_mapping_error_mapper,
            request_options=request_options,
        )

    async def test_parsing(
        self, x_amz_target: XAmzTargetTestParsingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestParsingErrorBody]:
        """Parses the input EDI (electronic data interchange) file. The input file has a file size limit of 250 KB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestParsing"),
            headers=[
                param[XAmzTargetTestParsingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_parsing_error_mapper,
            request_options=request_options,
        )
