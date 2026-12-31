# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import security_history_list_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncItemsCursorPagination, AsyncItemsCursorPagination
from .._base_client import AsyncPaginator, make_request_options
from ..types.audit_entry import AuditEntry

__all__ = ["SecurityHistoryResource", "AsyncSecurityHistoryResource"]


class SecurityHistoryResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SecurityHistoryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return SecurityHistoryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SecurityHistoryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return SecurityHistoryResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        action: SequenceNotStr[str] | Omit = omit,
        actor_type: List[
            Literal["merchant_user", "api_key", "oauth_client", "customer", "dodo_team", "system", "connected_account"]
        ]
        | Omit = omit,
        actor_user_id: SequenceNotStr[str] | Omit = omit,
        category: SequenceNotStr[str] | Omit = omit,
        created_at_gte: Union[str, datetime] | Omit = omit,
        created_at_lte: Union[str, datetime] | Omit = omit,
        credential_id: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        device_id: SequenceNotStr[str] | Omit = omit,
        ip_address: str | Omit = omit,
        mode: Literal["live", "test"] | Omit = omit,
        page_size: int | Omit = omit,
        surface: List[
            Literal[
                "dashboard",
                "api",
                "mcp",
                "sentra",
                "customer_portal",
                "dodo_internal",
                "system",
                "connected_account_portal",
            ]
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorPagination[AuditEntry]:
        """
        Gives one page of the Security History of the business, newest first.

        Args:
          action: A maximum of 50 values, each with a maximum of 256 characters.

          actor_type: A maximum of 50 values.

          actor_user_id: A maximum of 50 values, each with a maximum of 256 characters.

          category: A maximum of 50 values, each with a maximum of 256 characters.

          created_at_gte: Only the entries at this time or later, in UTC. The default is 30 days before
              `created_at_lte`.

          created_at_lte: Only the entries at this time or before, in UTC. The default is the current
              time.

          credential_id: A maximum of 50 values, each with a maximum of 256 characters.

          cursor: The `next_cursor` value of the page before.

          device_id: A maximum of 50 values, each with a maximum of 256 characters.

          ip_address: A maximum of 256 characters.

          mode: Only the entries of this mode. With no value, the result has the entries of the
              two modes.

          page_size: From 1 to 100. The default is 50.

          surface: A maximum of 50 values.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/security-history",
            page=SyncItemsCursorPagination[AuditEntry],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "action": action,
                        "actor_type": actor_type,
                        "actor_user_id": actor_user_id,
                        "category": category,
                        "created_at_gte": created_at_gte,
                        "created_at_lte": created_at_lte,
                        "credential_id": credential_id,
                        "cursor": cursor,
                        "device_id": device_id,
                        "ip_address": ip_address,
                        "mode": mode,
                        "page_size": page_size,
                        "surface": surface,
                    },
                    security_history_list_params.SecurityHistoryListParams,
                ),
            ),
            model=AuditEntry,
        )


class AsyncSecurityHistoryResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSecurityHistoryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSecurityHistoryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSecurityHistoryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncSecurityHistoryResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        action: SequenceNotStr[str] | Omit = omit,
        actor_type: List[
            Literal["merchant_user", "api_key", "oauth_client", "customer", "dodo_team", "system", "connected_account"]
        ]
        | Omit = omit,
        actor_user_id: SequenceNotStr[str] | Omit = omit,
        category: SequenceNotStr[str] | Omit = omit,
        created_at_gte: Union[str, datetime] | Omit = omit,
        created_at_lte: Union[str, datetime] | Omit = omit,
        credential_id: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        device_id: SequenceNotStr[str] | Omit = omit,
        ip_address: str | Omit = omit,
        mode: Literal["live", "test"] | Omit = omit,
        page_size: int | Omit = omit,
        surface: List[
            Literal[
                "dashboard",
                "api",
                "mcp",
                "sentra",
                "customer_portal",
                "dodo_internal",
                "system",
                "connected_account_portal",
            ]
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AuditEntry, AsyncItemsCursorPagination[AuditEntry]]:
        """
        Gives one page of the Security History of the business, newest first.

        Args:
          action: A maximum of 50 values, each with a maximum of 256 characters.

          actor_type: A maximum of 50 values.

          actor_user_id: A maximum of 50 values, each with a maximum of 256 characters.

          category: A maximum of 50 values, each with a maximum of 256 characters.

          created_at_gte: Only the entries at this time or later, in UTC. The default is 30 days before
              `created_at_lte`.

          created_at_lte: Only the entries at this time or before, in UTC. The default is the current
              time.

          credential_id: A maximum of 50 values, each with a maximum of 256 characters.

          cursor: The `next_cursor` value of the page before.

          device_id: A maximum of 50 values, each with a maximum of 256 characters.

          ip_address: A maximum of 256 characters.

          mode: Only the entries of this mode. With no value, the result has the entries of the
              two modes.

          page_size: From 1 to 100. The default is 50.

          surface: A maximum of 50 values.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/security-history",
            page=AsyncItemsCursorPagination[AuditEntry],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "action": action,
                        "actor_type": actor_type,
                        "actor_user_id": actor_user_id,
                        "category": category,
                        "created_at_gte": created_at_gte,
                        "created_at_lte": created_at_lte,
                        "credential_id": credential_id,
                        "cursor": cursor,
                        "device_id": device_id,
                        "ip_address": ip_address,
                        "mode": mode,
                        "page_size": page_size,
                        "surface": surface,
                    },
                    security_history_list_params.SecurityHistoryListParams,
                ),
            ),
            model=AuditEntry,
        )


class SecurityHistoryResourceWithRawResponse:
    def __init__(self, security_history: SecurityHistoryResource) -> None:
        self._security_history = security_history

        self.list = to_raw_response_wrapper(
            security_history.list,
        )


class AsyncSecurityHistoryResourceWithRawResponse:
    def __init__(self, security_history: AsyncSecurityHistoryResource) -> None:
        self._security_history = security_history

        self.list = async_to_raw_response_wrapper(
            security_history.list,
        )


class SecurityHistoryResourceWithStreamingResponse:
    def __init__(self, security_history: SecurityHistoryResource) -> None:
        self._security_history = security_history

        self.list = to_streamed_response_wrapper(
            security_history.list,
        )


class AsyncSecurityHistoryResourceWithStreamingResponse:
    def __init__(self, security_history: AsyncSecurityHistoryResource) -> None:
        self._security_history = security_history

        self.list = async_to_streamed_response_wrapper(
            security_history.list,
        )
