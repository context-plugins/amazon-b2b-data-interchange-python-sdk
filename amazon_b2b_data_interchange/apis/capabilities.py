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
from ..errors.create_capability_error import CreateCapabilityErrorBody, create_capability_error_mapper
from ..errors.delete_capability_error import DeleteCapabilityErrorBody, delete_capability_error_mapper
from ..errors.get_capability_error import GetCapabilityErrorBody, get_capability_error_mapper
from ..errors.list_capabilities_error import ListCapabilitiesErrorBody, list_capabilities_error_mapper
from ..errors.update_capability_error import UpdateCapabilityErrorBody, update_capability_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_capability import XAmzTargetDeleteCapabilityOrStr
from ..models.enums.x_amz_target_get_capability import XAmzTargetGetCapabilityOrStr
from ..models.enums.x_amz_target_list_capabilities import XAmzTargetListCapabilitiesOrStr
from ..models.enums.x_amz_target_update_capability import XAmzTargetUpdateCapabilityOrStr
from ..server.server import Server


class Capabilities:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CapabilitiesWithRawResponse(client, server, auth)

    def create_capability(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Instantiates a capability based on the specified parameters. A trading capability contains the information
        required to transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_capability(x_amz_target, request_options=request_options))

    def delete_capability(
        self, x_amz_target: XAmzTargetDeleteCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified capability. A trading capability contains the information required to transform
        incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_capability(x_amz_target, request_options=request_options))

    def get_capability(
        self, x_amz_target: XAmzTargetGetCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the details for the specified capability. A trading capability contains the information required to
        transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_capability(x_amz_target, request_options=request_options))

    def list_capabilities(
        self, x_amz_target: XAmzTargetListCapabilitiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the capabilities associated with your Amazon Web Services account for your current or specified region.
        A trading capability contains the information required to transform incoming EDI documents into JSON or XML
        outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_capabilities(x_amz_target, request_options=request_options))

    def update_capability(
        self, x_amz_target: XAmzTargetUpdateCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates some of the parameters for a capability, based on the specified parameters. A trading capability
        contains the information required to transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_capability(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CapabilitiesWithRawResponse:
        return self._with_raw_response


class AsyncCapabilities:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCapabilitiesWithRawResponse(client, server, auth)

    async def create_capability(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Instantiates a capability based on the specified parameters. A trading capability contains the information
        required to transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_capability(x_amz_target, request_options=request_options))

    async def delete_capability(
        self, x_amz_target: XAmzTargetDeleteCapabilityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified capability. A trading capability contains the information required to transform
        incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_capability(x_amz_target, request_options=request_options))

    async def get_capability(
        self, x_amz_target: XAmzTargetGetCapabilityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the details for the specified capability. A trading capability contains the information required to
        transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_capability(x_amz_target, request_options=request_options))

    async def list_capabilities(
        self, x_amz_target: XAmzTargetListCapabilitiesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the capabilities associated with your Amazon Web Services account for your current or specified region.
        A trading capability contains the information required to transform incoming EDI documents into JSON or XML
        outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_capabilities(x_amz_target, request_options=request_options))

    async def update_capability(
        self, x_amz_target: XAmzTargetUpdateCapabilityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates some of the parameters for a capability, based on the specified parameters. A trading capability
        contains the information required to transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_capability(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCapabilitiesWithRawResponse:
        return self._with_raw_response


class CapabilitiesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_capability(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCapabilityErrorBody]:
        """Instantiates a capability based on the specified parameters. A trading capability contains the information
        required to transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCapability"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_capability_error_mapper,
            request_options=request_options,
        )

    def delete_capability(
        self, x_amz_target: XAmzTargetDeleteCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCapabilityErrorBody]:
        """Deletes the specified capability. A trading capability contains the information required to transform
        incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCapability"),
            headers=[
                param[XAmzTargetDeleteCapabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_capability_error_mapper,
            request_options=request_options,
        )

    def get_capability(
        self, x_amz_target: XAmzTargetGetCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCapabilityErrorBody]:
        """Retrieves the details for the specified capability. A trading capability contains the information required to
        transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCapability"),
            headers=[
                param[XAmzTargetGetCapabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_capability_error_mapper,
            request_options=request_options,
        )

    def list_capabilities(
        self, x_amz_target: XAmzTargetListCapabilitiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListCapabilitiesErrorBody]:
        """Lists the capabilities associated with your Amazon Web Services account for your current or specified region.
        A trading capability contains the information required to transform incoming EDI documents into JSON or XML
        outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCapabilities"),
            headers=[
                param[XAmzTargetListCapabilitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_capabilities_error_mapper,
            request_options=request_options,
        )

    def update_capability(
        self, x_amz_target: XAmzTargetUpdateCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCapabilityErrorBody]:
        """Updates some of the parameters for a capability, based on the specified parameters. A trading capability
        contains the information required to transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCapability"),
            headers=[
                param[XAmzTargetUpdateCapabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_capability_error_mapper,
            request_options=request_options,
        )


class AsyncCapabilitiesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_capability(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCapabilityErrorBody]:
        """Instantiates a capability based on the specified parameters. A trading capability contains the information
        required to transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCapability"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_capability_error_mapper,
            request_options=request_options,
        )

    async def delete_capability(
        self, x_amz_target: XAmzTargetDeleteCapabilityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCapabilityErrorBody]:
        """Deletes the specified capability. A trading capability contains the information required to transform
        incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCapability"),
            headers=[
                param[XAmzTargetDeleteCapabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_capability_error_mapper,
            request_options=request_options,
        )

    async def get_capability(
        self, x_amz_target: XAmzTargetGetCapabilityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCapabilityErrorBody]:
        """Retrieves the details for the specified capability. A trading capability contains the information required to
        transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCapability"),
            headers=[
                param[XAmzTargetGetCapabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_capability_error_mapper,
            request_options=request_options,
        )

    async def list_capabilities(
        self, x_amz_target: XAmzTargetListCapabilitiesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListCapabilitiesErrorBody]:
        """Lists the capabilities associated with your Amazon Web Services account for your current or specified region.
        A trading capability contains the information required to transform incoming EDI documents into JSON or XML
        outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCapabilities"),
            headers=[
                param[XAmzTargetListCapabilitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_capabilities_error_mapper,
            request_options=request_options,
        )

    async def update_capability(
        self, x_amz_target: XAmzTargetUpdateCapabilityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCapabilityErrorBody]:
        """Updates some of the parameters for a capability, based on the specified parameters. A trading capability
        contains the information required to transform incoming EDI documents into JSON or XML outputs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCapability"),
            headers=[
                param[XAmzTargetUpdateCapabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_capability_error_mapper,
            request_options=request_options,
        )
