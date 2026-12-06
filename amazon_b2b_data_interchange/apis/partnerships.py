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
from ..errors.create_partnership_error import CreatePartnershipErrorBody, create_partnership_error_mapper
from ..errors.delete_partnership_error import DeletePartnershipErrorBody, delete_partnership_error_mapper
from ..errors.get_partnership_error import GetPartnershipErrorBody, get_partnership_error_mapper
from ..errors.list_partnerships_error import ListPartnershipsErrorBody, list_partnerships_error_mapper
from ..errors.update_partnership_error import UpdatePartnershipErrorBody, update_partnership_error_mapper
from ..models.enums.x_amz_target_aws_b2_b_data_interchange_partnerships_api import (
    XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr,
)
from ..models.enums.x_amz_target_delete_partnership import XAmzTargetDeletePartnershipOrStr
from ..models.enums.x_amz_target_get_partnership import XAmzTargetGetPartnershipOrStr
from ..models.enums.x_amz_target_list_partnerships import XAmzTargetListPartnershipsOrStr
from ..models.enums.x_amz_target_update_partnership import XAmzTargetUpdatePartnershipOrStr
from ..server.server import Server


class Partnerships:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PartnershipsWithRawResponse(client, server, auth)

    def create_partnership(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a partnership between a customer and a trading partner, based on the supplied parameters. A
        partnership represents the connection between you and your trading partner. It ties together a profile and one
        or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_partnership(x_amz_target, request_options=request_options))

    def delete_partnership(
        self, x_amz_target: XAmzTargetDeletePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified partnership. A partnership represents the connection between you and your trading
        partner. It ties together a profile and one or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_partnership(x_amz_target, request_options=request_options))

    def get_partnership(
        self, x_amz_target: XAmzTargetGetPartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the details for a partnership, based on the partner and profile IDs specified. A partnership
        represents the connection between you and your trading partner. It ties together a profile and one or more
        trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_partnership(x_amz_target, request_options=request_options))

    def list_partnerships(
        self, x_amz_target: XAmzTargetListPartnershipsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the partnerships associated with your Amazon Web Services account for your current or specified region.
        A partnership represents the connection between you and your trading partner. It ties together a profile and one
        or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_partnerships(x_amz_target, request_options=request_options))

    def update_partnership(
        self, x_amz_target: XAmzTargetUpdatePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates some of the parameters for a partnership between a customer and trading partner. A partnership
        represents the connection between you and your trading partner. It ties together a profile and one or more
        trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_partnership(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PartnershipsWithRawResponse:
        return self._with_raw_response


class AsyncPartnerships:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPartnershipsWithRawResponse(client, server, auth)

    async def create_partnership(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a partnership between a customer and a trading partner, based on the supplied parameters. A
        partnership represents the connection between you and your trading partner. It ties together a profile and one
        or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_partnership(x_amz_target, request_options=request_options))

    async def delete_partnership(
        self,
        x_amz_target: XAmzTargetDeletePartnershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified partnership. A partnership represents the connection between you and your trading
        partner. It ties together a profile and one or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_partnership(x_amz_target, request_options=request_options))

    async def get_partnership(
        self, x_amz_target: XAmzTargetGetPartnershipOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the details for a partnership, based on the partner and profile IDs specified. A partnership
        represents the connection between you and your trading partner. It ties together a profile and one or more
        trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_partnership(x_amz_target, request_options=request_options))

    async def list_partnerships(
        self, x_amz_target: XAmzTargetListPartnershipsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the partnerships associated with your Amazon Web Services account for your current or specified region.
        A partnership represents the connection between you and your trading partner. It ties together a profile and one
        or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_partnerships(x_amz_target, request_options=request_options))

    async def update_partnership(
        self,
        x_amz_target: XAmzTargetUpdatePartnershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates some of the parameters for a partnership between a customer and trading partner. A partnership
        represents the connection between you and your trading partner. It ties together a profile and one or more
        trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_partnership(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPartnershipsWithRawResponse:
        return self._with_raw_response


class PartnershipsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_partnership(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePartnershipErrorBody]:
        """Creates a partnership between a customer and a trading partner, based on the supplied parameters. A
        partnership represents the connection between you and your trading partner. It ties together a profile and one
        or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePartnership"),
            headers=[
                param[XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_partnership_error_mapper,
            request_options=request_options,
        )

    def delete_partnership(
        self, x_amz_target: XAmzTargetDeletePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePartnershipErrorBody]:
        """Deletes the specified partnership. A partnership represents the connection between you and your trading
        partner. It ties together a profile and one or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePartnership"),
            headers=[
                param[XAmzTargetDeletePartnershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_partnership_error_mapper,
            request_options=request_options,
        )

    def get_partnership(
        self, x_amz_target: XAmzTargetGetPartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPartnershipErrorBody]:
        """Retrieves the details for a partnership, based on the partner and profile IDs specified. A partnership
        represents the connection between you and your trading partner. It ties together a profile and one or more
        trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPartnership"),
            headers=[
                param[XAmzTargetGetPartnershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_partnership_error_mapper,
            request_options=request_options,
        )

    def list_partnerships(
        self, x_amz_target: XAmzTargetListPartnershipsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPartnershipsErrorBody]:
        """Lists the partnerships associated with your Amazon Web Services account for your current or specified region.
        A partnership represents the connection between you and your trading partner. It ties together a profile and one
        or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPartnerships"),
            headers=[
                param[XAmzTargetListPartnershipsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_partnerships_error_mapper,
            request_options=request_options,
        )

    def update_partnership(
        self, x_amz_target: XAmzTargetUpdatePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdatePartnershipErrorBody]:
        """Updates some of the parameters for a partnership between a customer and trading partner. A partnership
        represents the connection between you and your trading partner. It ties together a profile and one or more
        trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePartnership"),
            headers=[
                param[XAmzTargetUpdatePartnershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_partnership_error_mapper,
            request_options=request_options,
        )


class AsyncPartnershipsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_partnership(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePartnershipErrorBody]:
        """Creates a partnership between a customer and a trading partner, based on the supplied parameters. A
        partnership represents the connection between you and your trading partner. It ties together a profile and one
        or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePartnership"),
            headers=[
                param[XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_partnership_error_mapper,
            request_options=request_options,
        )

    async def delete_partnership(
        self,
        x_amz_target: XAmzTargetDeletePartnershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePartnershipErrorBody]:
        """Deletes the specified partnership. A partnership represents the connection between you and your trading
        partner. It ties together a profile and one or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePartnership"),
            headers=[
                param[XAmzTargetDeletePartnershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_partnership_error_mapper,
            request_options=request_options,
        )

    async def get_partnership(
        self, x_amz_target: XAmzTargetGetPartnershipOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPartnershipErrorBody]:
        """Retrieves the details for a partnership, based on the partner and profile IDs specified. A partnership
        represents the connection between you and your trading partner. It ties together a profile and one or more
        trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPartnership"),
            headers=[
                param[XAmzTargetGetPartnershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_partnership_error_mapper,
            request_options=request_options,
        )

    async def list_partnerships(
        self, x_amz_target: XAmzTargetListPartnershipsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPartnershipsErrorBody]:
        """Lists the partnerships associated with your Amazon Web Services account for your current or specified region.
        A partnership represents the connection between you and your trading partner. It ties together a profile and one
        or more trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPartnerships"),
            headers=[
                param[XAmzTargetListPartnershipsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_partnerships_error_mapper,
            request_options=request_options,
        )

    async def update_partnership(
        self,
        x_amz_target: XAmzTargetUpdatePartnershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePartnershipErrorBody]:
        """Updates some of the parameters for a partnership between a customer and trading partner. A partnership
        represents the connection between you and your trading partner. It ties together a profile and one or more
        trading capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePartnership"),
            headers=[
                param[XAmzTargetUpdatePartnershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_partnership_error_mapper,
            request_options=request_options,
        )
