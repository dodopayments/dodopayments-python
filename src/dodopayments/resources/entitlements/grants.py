# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncDefaultPageNumberPagination, AsyncDefaultPageNumberPagination
from ..._base_client import AsyncPaginator, make_request_options
from ...types.entitlements import (
    grant_list_params,
    grant_create_params,
    grant_update_params,
    grant_list_all_params,
    grant_fulfill_license_key_params,
)
from ...types.entitlements.entitlement_grant import EntitlementGrant

__all__ = ["GrantsResource", "AsyncGrantsResource"]


class GrantsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> GrantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return GrantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GrantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return GrantsResourceWithStreamingResponse(self)

    def create(
        self,
        id: str,
        *,
        customer_id: str,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EntitlementGrant:
        """POST /entitlements/{id}/grants (public API).

        Gives a digital files or feature
        flag entitlement to a customer with no payment, for example to a customer that
        you imported.

        Args:
          customer_id: The customer that gets the entitlement.

          subscription_id: A subscription of the customer whose current product has the entitlement. The
              grant then follows the subscription: Dodo revokes it on hold and restores it on
              resume. Omit it for a grant that stays until you revoke it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/entitlements/{id}/grants", id=id),
            body=maybe_transform(
                {
                    "customer_id": customer_id,
                    "subscription_id": subscription_id,
                },
                grant_create_params.GrantCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EntitlementGrant,
        )

    def update(
        self,
        grant_id: str,
        *,
        id: str,
        license_key: Optional[grant_update_params.LicenseKey] | Omit = omit,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EntitlementGrant:
        """PATCH /entitlements/{id}/grants/{grant_id} (public API).

        Only a license key
        grant that has a key accepts it.

        Args:
          license_key: The fields of the license key of the grant.

          subscription_id: Links the grant and its license key to a subscription of the same customer. The
              subscription then turns the key off and on, and Dodo makes no second key for it.
              You cannot send `null`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        return self._patch(
            path_template("/entitlements/{id}/grants/{grant_id}", id=id, grant_id=grant_id),
            body=maybe_transform(
                {
                    "license_key": license_key,
                    "subscription_id": subscription_id,
                },
                grant_update_params.GrantUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EntitlementGrant,
        )

    def list(
        self,
        id: str,
        *,
        customer_id: str | Omit = omit,
        external_license_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        status: Literal["Pending", "Delivered", "Failed", "Revoked"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultPageNumberPagination[EntitlementGrant]:
        """
        GET /entitlements/{id}/grants (public API)

        Args:
          customer_id: Filter by customer ID

          external_license_id: Filter by the ID of the license key on the platform that you used before Dodo

          page_number: Page number (default 0)

          page_size: Page size (default 10, max 100)

          status: Filter by grant status

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get_api_list(
            path_template("/entitlements/{id}/grants", id=id),
            page=SyncDefaultPageNumberPagination[EntitlementGrant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "customer_id": customer_id,
                        "external_license_id": external_license_id,
                        "page_number": page_number,
                        "page_size": page_size,
                        "status": status,
                    },
                    grant_list_params.GrantListParams,
                ),
            ),
            model=EntitlementGrant,
        )

    def fulfill_license_key(
        self,
        grant_id: str,
        *,
        key: str,
        activations_limit: Optional[int] | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EntitlementGrant:
        """
        For entitlements whose license-key config uses `manual` fulfillment, grants are
        created in the `pending` state without a key. Call this endpoint to deliver the
        key: the grant moves to `delivered`, the customer is emailed the key, and the
        `license_key.created` and `entitlement_grant.delivered` webhook events are sent.

        Args:
          key: The license key value to deliver to the customer.

          activations_limit: Per-key activation limit. Defaults to the entitlement's license-key
              configuration.

          expires_at: When the key expires. Defaults to the duration in the entitlement's license-key
              configuration.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        return self._post(
            path_template("/grants/{grant_id}/license-key", grant_id=grant_id),
            body=maybe_transform(
                {
                    "key": key,
                    "activations_limit": activations_limit,
                    "expires_at": expires_at,
                },
                grant_fulfill_license_key_params.GrantFulfillLicenseKeyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EntitlementGrant,
        )

    def list_all(
        self,
        *,
        external_license_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultPageNumberPagination[EntitlementGrant]:
        """
        GET /entitlements/grants (public API)

        Args:
          external_license_id: Filter by the ID of the license key on the platform that you used before Dodo.
              The ID is unique in your business, thus the list has zero or one grant.

          page_number: Page number (default 0)

          page_size: Page size (default 10, max 100)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/entitlements/grants",
            page=SyncDefaultPageNumberPagination[EntitlementGrant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "external_license_id": external_license_id,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    grant_list_all_params.GrantListAllParams,
                ),
            ),
            model=EntitlementGrant,
        )

    def revoke(
        self,
        grant_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EntitlementGrant:
        """Revoke a single grant.

        Idempotent: re-revoking an already-revoked grant returns
        the grant in its current state.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        return self._delete(
            path_template("/entitlements/{id}/grants/{grant_id}", id=id, grant_id=grant_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EntitlementGrant,
        )


class AsyncGrantsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncGrantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncGrantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGrantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncGrantsResourceWithStreamingResponse(self)

    async def create(
        self,
        id: str,
        *,
        customer_id: str,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EntitlementGrant:
        """POST /entitlements/{id}/grants (public API).

        Gives a digital files or feature
        flag entitlement to a customer with no payment, for example to a customer that
        you imported.

        Args:
          customer_id: The customer that gets the entitlement.

          subscription_id: A subscription of the customer whose current product has the entitlement. The
              grant then follows the subscription: Dodo revokes it on hold and restores it on
              resume. Omit it for a grant that stays until you revoke it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/entitlements/{id}/grants", id=id),
            body=await async_maybe_transform(
                {
                    "customer_id": customer_id,
                    "subscription_id": subscription_id,
                },
                grant_create_params.GrantCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EntitlementGrant,
        )

    async def update(
        self,
        grant_id: str,
        *,
        id: str,
        license_key: Optional[grant_update_params.LicenseKey] | Omit = omit,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EntitlementGrant:
        """PATCH /entitlements/{id}/grants/{grant_id} (public API).

        Only a license key
        grant that has a key accepts it.

        Args:
          license_key: The fields of the license key of the grant.

          subscription_id: Links the grant and its license key to a subscription of the same customer. The
              subscription then turns the key off and on, and Dodo makes no second key for it.
              You cannot send `null`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        return await self._patch(
            path_template("/entitlements/{id}/grants/{grant_id}", id=id, grant_id=grant_id),
            body=await async_maybe_transform(
                {
                    "license_key": license_key,
                    "subscription_id": subscription_id,
                },
                grant_update_params.GrantUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EntitlementGrant,
        )

    def list(
        self,
        id: str,
        *,
        customer_id: str | Omit = omit,
        external_license_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        status: Literal["Pending", "Delivered", "Failed", "Revoked"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[EntitlementGrant, AsyncDefaultPageNumberPagination[EntitlementGrant]]:
        """
        GET /entitlements/{id}/grants (public API)

        Args:
          customer_id: Filter by customer ID

          external_license_id: Filter by the ID of the license key on the platform that you used before Dodo

          page_number: Page number (default 0)

          page_size: Page size (default 10, max 100)

          status: Filter by grant status

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get_api_list(
            path_template("/entitlements/{id}/grants", id=id),
            page=AsyncDefaultPageNumberPagination[EntitlementGrant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "customer_id": customer_id,
                        "external_license_id": external_license_id,
                        "page_number": page_number,
                        "page_size": page_size,
                        "status": status,
                    },
                    grant_list_params.GrantListParams,
                ),
            ),
            model=EntitlementGrant,
        )

    async def fulfill_license_key(
        self,
        grant_id: str,
        *,
        key: str,
        activations_limit: Optional[int] | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EntitlementGrant:
        """
        For entitlements whose license-key config uses `manual` fulfillment, grants are
        created in the `pending` state without a key. Call this endpoint to deliver the
        key: the grant moves to `delivered`, the customer is emailed the key, and the
        `license_key.created` and `entitlement_grant.delivered` webhook events are sent.

        Args:
          key: The license key value to deliver to the customer.

          activations_limit: Per-key activation limit. Defaults to the entitlement's license-key
              configuration.

          expires_at: When the key expires. Defaults to the duration in the entitlement's license-key
              configuration.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        return await self._post(
            path_template("/grants/{grant_id}/license-key", grant_id=grant_id),
            body=await async_maybe_transform(
                {
                    "key": key,
                    "activations_limit": activations_limit,
                    "expires_at": expires_at,
                },
                grant_fulfill_license_key_params.GrantFulfillLicenseKeyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EntitlementGrant,
        )

    def list_all(
        self,
        *,
        external_license_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[EntitlementGrant, AsyncDefaultPageNumberPagination[EntitlementGrant]]:
        """
        GET /entitlements/grants (public API)

        Args:
          external_license_id: Filter by the ID of the license key on the platform that you used before Dodo.
              The ID is unique in your business, thus the list has zero or one grant.

          page_number: Page number (default 0)

          page_size: Page size (default 10, max 100)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/entitlements/grants",
            page=AsyncDefaultPageNumberPagination[EntitlementGrant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "external_license_id": external_license_id,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    grant_list_all_params.GrantListAllParams,
                ),
            ),
            model=EntitlementGrant,
        )

    async def revoke(
        self,
        grant_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EntitlementGrant:
        """Revoke a single grant.

        Idempotent: re-revoking an already-revoked grant returns
        the grant in its current state.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        return await self._delete(
            path_template("/entitlements/{id}/grants/{grant_id}", id=id, grant_id=grant_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EntitlementGrant,
        )


class GrantsResourceWithRawResponse:
    def __init__(self, grants: GrantsResource) -> None:
        self._grants = grants

        self.create = to_raw_response_wrapper(
            grants.create,
        )
        self.update = to_raw_response_wrapper(
            grants.update,
        )
        self.list = to_raw_response_wrapper(
            grants.list,
        )
        self.fulfill_license_key = to_raw_response_wrapper(
            grants.fulfill_license_key,
        )
        self.list_all = to_raw_response_wrapper(
            grants.list_all,
        )
        self.revoke = to_raw_response_wrapper(
            grants.revoke,
        )


class AsyncGrantsResourceWithRawResponse:
    def __init__(self, grants: AsyncGrantsResource) -> None:
        self._grants = grants

        self.create = async_to_raw_response_wrapper(
            grants.create,
        )
        self.update = async_to_raw_response_wrapper(
            grants.update,
        )
        self.list = async_to_raw_response_wrapper(
            grants.list,
        )
        self.fulfill_license_key = async_to_raw_response_wrapper(
            grants.fulfill_license_key,
        )
        self.list_all = async_to_raw_response_wrapper(
            grants.list_all,
        )
        self.revoke = async_to_raw_response_wrapper(
            grants.revoke,
        )


class GrantsResourceWithStreamingResponse:
    def __init__(self, grants: GrantsResource) -> None:
        self._grants = grants

        self.create = to_streamed_response_wrapper(
            grants.create,
        )
        self.update = to_streamed_response_wrapper(
            grants.update,
        )
        self.list = to_streamed_response_wrapper(
            grants.list,
        )
        self.fulfill_license_key = to_streamed_response_wrapper(
            grants.fulfill_license_key,
        )
        self.list_all = to_streamed_response_wrapper(
            grants.list_all,
        )
        self.revoke = to_streamed_response_wrapper(
            grants.revoke,
        )


class AsyncGrantsResourceWithStreamingResponse:
    def __init__(self, grants: AsyncGrantsResource) -> None:
        self._grants = grants

        self.create = async_to_streamed_response_wrapper(
            grants.create,
        )
        self.update = async_to_streamed_response_wrapper(
            grants.update,
        )
        self.list = async_to_streamed_response_wrapper(
            grants.list,
        )
        self.fulfill_license_key = async_to_streamed_response_wrapper(
            grants.fulfill_license_key,
        )
        self.list_all = async_to_streamed_response_wrapper(
            grants.list_all,
        )
        self.revoke = async_to_streamed_response_wrapper(
            grants.revoke,
        )
