# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Union, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import license_key_list_params, license_key_create_params, license_key_update_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncDefaultPageNumberPagination, AsyncDefaultPageNumberPagination
from .._base_client import AsyncPaginator, make_request_options
from ..types.license_key import LicenseKey

__all__ = ["LicenseKeysResource", "AsyncLicenseKeysResource"]


class LicenseKeysResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> LicenseKeysResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return LicenseKeysResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> LicenseKeysResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return LicenseKeysResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        customer_id: str,
        key: str,
        product_id: str,
        activations_limit: Optional[int] | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        external_license_id: Optional[str] | Omit = omit,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> LicenseKey:
        """
        Args:
          customer_id: The customer this license key belongs to.

          key: The license key string to import.

          product_id: The product this license key is for.

          activations_limit: Maximum number of activations allowed. Null means unlimited.

          expires_at: Expiration timestamp. Null means the key never expires.

          external_license_id: The ID of the license key on the platform that you used before Dodo. It must be
              unique in your business. The product must have a license key entitlement.

          subscription_id: Links the key to a subscription of the same customer. The key then gets the
              status of the subscription, and Dodo makes no second key for it. You cannot send
              `expires_at` together with this field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/license_keys",
            body=maybe_transform(
                {
                    "customer_id": customer_id,
                    "key": key,
                    "product_id": product_id,
                    "activations_limit": activations_limit,
                    "expires_at": expires_at,
                    "external_license_id": external_license_id,
                    "subscription_id": subscription_id,
                },
                license_key_create_params.LicenseKeyCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=LicenseKey,
        )

    @typing_extensions.deprecated("deprecated")
    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LicenseKey:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/license_keys/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LicenseKey,
        )

    @typing_extensions.deprecated("deprecated")
    def update(
        self,
        id: str,
        *,
        activations_limit: Optional[int] | Omit = omit,
        disabled: Optional[bool] | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> LicenseKey:
        """Args:
          activations_limit: The updated activation limit for the license key.

        Use `null` to remove the
              limit, or omit this field to leave it unchanged.

          disabled: Indicates whether the license key should be disabled. A value of `true` disables
              the key, while `false` enables it. Omit this field to leave it unchanged.

          expires_at: The updated expiration timestamp for the license key in UTC. Use `null` to
              remove the expiration date, or omit this field to leave it unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/license_keys/{id}", id=id),
            body=maybe_transform(
                {
                    "activations_limit": activations_limit,
                    "disabled": disabled,
                    "expires_at": expires_at,
                },
                license_key_update_params.LicenseKeyUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=LicenseKey,
        )

    @typing_extensions.deprecated("deprecated")
    def list(
        self,
        *,
        created_at_gte: Union[str, datetime] | Omit = omit,
        created_at_lte: Union[str, datetime] | Omit = omit,
        customer_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        product_id: str | Omit = omit,
        source: Literal["auto", "import", "manual"] | Omit = omit,
        status: Literal["active", "expired", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultPageNumberPagination[LicenseKey]:
        """
        Args:
          created_at_gte: Filter license keys created on or after this timestamp

          created_at_lte: Filter license keys created on or before this timestamp

          customer_id: Filter by customer ID

          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          product_id: Filter by product ID

          source: Filter by license key source

          status: Filter by license key status

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/license_keys",
            page=SyncDefaultPageNumberPagination[LicenseKey],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "created_at_gte": created_at_gte,
                        "created_at_lte": created_at_lte,
                        "customer_id": customer_id,
                        "page_number": page_number,
                        "page_size": page_size,
                        "product_id": product_id,
                        "source": source,
                        "status": status,
                    },
                    license_key_list_params.LicenseKeyListParams,
                ),
            ),
            model=LicenseKey,
        )


class AsyncLicenseKeysResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncLicenseKeysResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncLicenseKeysResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncLicenseKeysResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncLicenseKeysResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        customer_id: str,
        key: str,
        product_id: str,
        activations_limit: Optional[int] | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        external_license_id: Optional[str] | Omit = omit,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> LicenseKey:
        """
        Args:
          customer_id: The customer this license key belongs to.

          key: The license key string to import.

          product_id: The product this license key is for.

          activations_limit: Maximum number of activations allowed. Null means unlimited.

          expires_at: Expiration timestamp. Null means the key never expires.

          external_license_id: The ID of the license key on the platform that you used before Dodo. It must be
              unique in your business. The product must have a license key entitlement.

          subscription_id: Links the key to a subscription of the same customer. The key then gets the
              status of the subscription, and Dodo makes no second key for it. You cannot send
              `expires_at` together with this field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/license_keys",
            body=await async_maybe_transform(
                {
                    "customer_id": customer_id,
                    "key": key,
                    "product_id": product_id,
                    "activations_limit": activations_limit,
                    "expires_at": expires_at,
                    "external_license_id": external_license_id,
                    "subscription_id": subscription_id,
                },
                license_key_create_params.LicenseKeyCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=LicenseKey,
        )

    @typing_extensions.deprecated("deprecated")
    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LicenseKey:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/license_keys/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LicenseKey,
        )

    @typing_extensions.deprecated("deprecated")
    async def update(
        self,
        id: str,
        *,
        activations_limit: Optional[int] | Omit = omit,
        disabled: Optional[bool] | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> LicenseKey:
        """Args:
          activations_limit: The updated activation limit for the license key.

        Use `null` to remove the
              limit, or omit this field to leave it unchanged.

          disabled: Indicates whether the license key should be disabled. A value of `true` disables
              the key, while `false` enables it. Omit this field to leave it unchanged.

          expires_at: The updated expiration timestamp for the license key in UTC. Use `null` to
              remove the expiration date, or omit this field to leave it unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/license_keys/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "activations_limit": activations_limit,
                    "disabled": disabled,
                    "expires_at": expires_at,
                },
                license_key_update_params.LicenseKeyUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=LicenseKey,
        )

    @typing_extensions.deprecated("deprecated")
    def list(
        self,
        *,
        created_at_gte: Union[str, datetime] | Omit = omit,
        created_at_lte: Union[str, datetime] | Omit = omit,
        customer_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        product_id: str | Omit = omit,
        source: Literal["auto", "import", "manual"] | Omit = omit,
        status: Literal["active", "expired", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[LicenseKey, AsyncDefaultPageNumberPagination[LicenseKey]]:
        """
        Args:
          created_at_gte: Filter license keys created on or after this timestamp

          created_at_lte: Filter license keys created on or before this timestamp

          customer_id: Filter by customer ID

          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          product_id: Filter by product ID

          source: Filter by license key source

          status: Filter by license key status

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/license_keys",
            page=AsyncDefaultPageNumberPagination[LicenseKey],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "created_at_gte": created_at_gte,
                        "created_at_lte": created_at_lte,
                        "customer_id": customer_id,
                        "page_number": page_number,
                        "page_size": page_size,
                        "product_id": product_id,
                        "source": source,
                        "status": status,
                    },
                    license_key_list_params.LicenseKeyListParams,
                ),
            ),
            model=LicenseKey,
        )


class LicenseKeysResourceWithRawResponse:
    def __init__(self, license_keys: LicenseKeysResource) -> None:
        self._license_keys = license_keys

        self.create = to_raw_response_wrapper(
            license_keys.create,
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                license_keys.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                license_keys.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                license_keys.list,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncLicenseKeysResourceWithRawResponse:
    def __init__(self, license_keys: AsyncLicenseKeysResource) -> None:
        self._license_keys = license_keys

        self.create = async_to_raw_response_wrapper(
            license_keys.create,
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                license_keys.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                license_keys.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                license_keys.list,  # pyright: ignore[reportDeprecated],
            )
        )


class LicenseKeysResourceWithStreamingResponse:
    def __init__(self, license_keys: LicenseKeysResource) -> None:
        self._license_keys = license_keys

        self.create = to_streamed_response_wrapper(
            license_keys.create,
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                license_keys.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                license_keys.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                license_keys.list,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncLicenseKeysResourceWithStreamingResponse:
    def __init__(self, license_keys: AsyncLicenseKeysResource) -> None:
        self._license_keys = license_keys

        self.create = async_to_streamed_response_wrapper(
            license_keys.create,
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                license_keys.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                license_keys.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                license_keys.list,  # pyright: ignore[reportDeprecated],
            )
        )
