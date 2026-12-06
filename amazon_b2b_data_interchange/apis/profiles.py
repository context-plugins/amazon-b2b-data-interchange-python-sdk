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
from ..errors.create_profile_error import CreateProfileErrorBody, create_profile_error_mapper
from ..errors.delete_profile_error import DeleteProfileErrorBody, delete_profile_error_mapper
from ..errors.get_profile_error import GetProfileErrorBody, get_profile_error_mapper
from ..errors.list_profiles_error import ListProfilesErrorBody, list_profiles_error_mapper
from ..errors.update_profile_error import UpdateProfileErrorBody, update_profile_error_mapper
from ..models.enums.x_amz_target_aws_b2_b_data_interchange_profiles_api import (
    XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr,
)
from ..models.enums.x_amz_target_delete_profile import XAmzTargetDeleteProfileOrStr
from ..models.enums.x_amz_target_get_profile import XAmzTargetGetProfileOrStr
from ..models.enums.x_amz_target_list_profiles import XAmzTargetListProfilesOrStr
from ..models.enums.x_amz_target_update_profile import XAmzTargetUpdateProfileOrStr
from ..server.server import Server


class Profiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProfilesWithRawResponse(client, server, auth)

    def create_profile(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a customer profile. You can have up to five customer profiles, each representing a distinct private
        network. A profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_profile(x_amz_target, request_options=request_options))

    def delete_profile(
        self, x_amz_target: XAmzTargetDeleteProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified profile. A profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_profile(x_amz_target, request_options=request_options))

    def get_profile(
        self, x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the details for the profile specified by the profile ID. A profile is the mechanism used to create
        the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_profile(x_amz_target, request_options=request_options))

    def list_profiles(
        self, x_amz_target: XAmzTargetListProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the profiles associated with your Amazon Web Services account for your current or specified region. A
        profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_profiles(x_amz_target, request_options=request_options))

    def update_profile(
        self, x_amz_target: XAmzTargetUpdateProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified parameters for a profile. A profile is the mechanism used to create the concept of a
        private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_profile(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ProfilesWithRawResponse:
        return self._with_raw_response


class AsyncProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProfilesWithRawResponse(client, server, auth)

    async def create_profile(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a customer profile. You can have up to five customer profiles, each representing a distinct private
        network. A profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_profile(x_amz_target, request_options=request_options))

    async def delete_profile(
        self, x_amz_target: XAmzTargetDeleteProfileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified profile. A profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_profile(x_amz_target, request_options=request_options))

    async def get_profile(
        self, x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the details for the profile specified by the profile ID. A profile is the mechanism used to create
        the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_profile(x_amz_target, request_options=request_options))

    async def list_profiles(
        self, x_amz_target: XAmzTargetListProfilesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the profiles associated with your Amazon Web Services account for your current or specified region. A
        profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_profiles(x_amz_target, request_options=request_options))

    async def update_profile(
        self, x_amz_target: XAmzTargetUpdateProfileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified parameters for a profile. A profile is the mechanism used to create the concept of a
        private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_profile(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncProfilesWithRawResponse:
        return self._with_raw_response


class ProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_profile(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProfileErrorBody]:
        """Creates a customer profile. You can have up to five customer profiles, each representing a distinct private
        network. A profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProfile"),
            headers=[
                param[XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_profile_error_mapper,
            request_options=request_options,
        )

    def delete_profile(
        self, x_amz_target: XAmzTargetDeleteProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteProfileErrorBody]:
        """Deletes the specified profile. A profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProfile"),
            headers=[
                param[XAmzTargetDeleteProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_profile_error_mapper,
            request_options=request_options,
        )

    def get_profile(
        self, x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProfileErrorBody]:
        """Retrieves the details for the profile specified by the profile ID. A profile is the mechanism used to create
        the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetProfile"),
            headers=[
                param[XAmzTargetGetProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )

    def list_profiles(
        self, x_amz_target: XAmzTargetListProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListProfilesErrorBody]:
        """Lists the profiles associated with your Amazon Web Services account for your current or specified region. A
        profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProfiles"),
            headers=[
                param[XAmzTargetListProfilesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_profiles_error_mapper,
            request_options=request_options,
        )

    def update_profile(
        self, x_amz_target: XAmzTargetUpdateProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProfileErrorBody]:
        """Updates the specified parameters for a profile. A profile is the mechanism used to create the concept of a
        private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProfile"),
            headers=[
                param[XAmzTargetUpdateProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_profile_error_mapper,
            request_options=request_options,
        )


class AsyncProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_profile(
        self,
        x_amz_target: XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProfileErrorBody]:
        """Creates a customer profile. You can have up to five customer profiles, each representing a distinct private
        network. A profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProfile"),
            headers=[
                param[XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_profile(
        self, x_amz_target: XAmzTargetDeleteProfileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteProfileErrorBody]:
        """Deletes the specified profile. A profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProfile"),
            headers=[
                param[XAmzTargetDeleteProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_profile_error_mapper,
            request_options=request_options,
        )

    async def get_profile(
        self, x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProfileErrorBody]:
        """Retrieves the details for the profile specified by the profile ID. A profile is the mechanism used to create
        the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetProfile"),
            headers=[
                param[XAmzTargetGetProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )

    async def list_profiles(
        self, x_amz_target: XAmzTargetListProfilesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListProfilesErrorBody]:
        """Lists the profiles associated with your Amazon Web Services account for your current or specified region. A
        profile is the mechanism used to create the concept of a private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProfiles"),
            headers=[
                param[XAmzTargetListProfilesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_profiles_error_mapper,
            request_options=request_options,
        )

    async def update_profile(
        self, x_amz_target: XAmzTargetUpdateProfileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProfileErrorBody]:
        """Updates the specified parameters for a profile. A profile is the mechanism used to create the concept of a
        private network.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProfile"),
            headers=[
                param[XAmzTargetUpdateProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_profile_error_mapper,
            request_options=request_options,
        )
