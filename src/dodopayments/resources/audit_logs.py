# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import audit_log_list_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform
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

__all__ = ["AuditLogsResource", "AsyncAuditLogsResource"]


class AuditLogsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AuditLogsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AuditLogsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AuditLogsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AuditLogsResourceWithStreamingResponse(self)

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
    ) -> AuditEntry:
        """
        Gives one entry of the Audit Log, with its bodies and its headers.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/audit-logs/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AuditEntry,
        )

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
        customer_email: str | Omit = omit,
        http_method: SequenceNotStr[str] | Omit = omit,
        ip_address: str | Omit = omit,
        page_size: int | Omit = omit,
        search: str | Omit = omit,
        status: List[Literal["pending", "succeeded", "failed", "interrupted"]] | Omit = omit,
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
        Gives one page of the Audit Log of the business in the mode of the API key,
        newest first.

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

          customer_email: Only the entries of the customer with this email. A maximum of 256 characters.

          http_method: For example `POST`. A maximum of 50 values, each with a maximum of 256
              characters.

          ip_address: A maximum of 256 characters.

          page_size: From 1 to 100. The default is 50.

          search: An object ID or a request ID, with a maximum of 256 characters.

          status: A maximum of 50 values.

          surface: A maximum of 50 values.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/audit-logs",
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
                        "customer_email": customer_email,
                        "http_method": http_method,
                        "ip_address": ip_address,
                        "page_size": page_size,
                        "search": search,
                        "status": status,
                        "surface": surface,
                    },
                    audit_log_list_params.AuditLogListParams,
                ),
            ),
            model=AuditEntry,
        )


class AsyncAuditLogsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAuditLogsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAuditLogsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAuditLogsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncAuditLogsResourceWithStreamingResponse(self)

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
    ) -> AuditEntry:
        """
        Gives one entry of the Audit Log, with its bodies and its headers.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/audit-logs/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AuditEntry,
        )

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
        customer_email: str | Omit = omit,
        http_method: SequenceNotStr[str] | Omit = omit,
        ip_address: str | Omit = omit,
        page_size: int | Omit = omit,
        search: str | Omit = omit,
        status: List[Literal["pending", "succeeded", "failed", "interrupted"]] | Omit = omit,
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
        Gives one page of the Audit Log of the business in the mode of the API key,
        newest first.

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

          customer_email: Only the entries of the customer with this email. A maximum of 256 characters.

          http_method: For example `POST`. A maximum of 50 values, each with a maximum of 256
              characters.

          ip_address: A maximum of 256 characters.

          page_size: From 1 to 100. The default is 50.

          search: An object ID or a request ID, with a maximum of 256 characters.

          status: A maximum of 50 values.

          surface: A maximum of 50 values.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/audit-logs",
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
                        "customer_email": customer_email,
                        "http_method": http_method,
                        "ip_address": ip_address,
                        "page_size": page_size,
                        "search": search,
                        "status": status,
                        "surface": surface,
                    },
                    audit_log_list_params.AuditLogListParams,
                ),
            ),
            model=AuditEntry,
        )


class AuditLogsResourceWithRawResponse:
    def __init__(self, audit_logs: AuditLogsResource) -> None:
        self._audit_logs = audit_logs

        self.retrieve = to_raw_response_wrapper(
            audit_logs.retrieve,
        )
        self.list = to_raw_response_wrapper(
            audit_logs.list,
        )


class AsyncAuditLogsResourceWithRawResponse:
    def __init__(self, audit_logs: AsyncAuditLogsResource) -> None:
        self._audit_logs = audit_logs

        self.retrieve = async_to_raw_response_wrapper(
            audit_logs.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            audit_logs.list,
        )


class AuditLogsResourceWithStreamingResponse:
    def __init__(self, audit_logs: AuditLogsResource) -> None:
        self._audit_logs = audit_logs

        self.retrieve = to_streamed_response_wrapper(
            audit_logs.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            audit_logs.list,
        )


class AsyncAuditLogsResourceWithStreamingResponse:
    def __init__(self, audit_logs: AsyncAuditLogsResource) -> None:
        self._audit_logs = audit_logs

        self.retrieve = async_to_streamed_response_wrapper(
            audit_logs.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            audit_logs.list,
        )
