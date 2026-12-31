# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime

import httpx

from ..types import (
    UpsellFunnelStatus,
    upsell_funnel_list_params,
    upsell_funnel_create_params,
    upsell_funnel_update_params,
    upsell_funnel_update_draft_params,
    upsell_funnel_retrieve_report_params,
    upsell_funnel_retrieve_product_options_params,
)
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
from ..types.upsell_funnel import UpsellFunnel
from ..types.upsell_report import UpsellReport
from ..types.upsell_funnel_status import UpsellFunnelStatus
from ..types.upsell_product_options import UpsellProductOptions
from ..types.upsell_funnel_list_item import UpsellFunnelListItem
from ..types.upsell_draft_offer_param import UpsellDraftOfferParam
from ..types.upsell_funnel_trigger_param import UpsellFunnelTriggerParam

__all__ = ["UpsellFunnelsResource", "AsyncUpsellFunnelsResource"]


class UpsellFunnelsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> UpsellFunnelsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return UpsellFunnelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UpsellFunnelsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return UpsellFunnelsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """
        Adds a funnel with the status `draft` and an empty draft.

        Args:
          name: The name that the merchant sees. Customers do not see it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/upsell-funnels",
            body=maybe_transform({"name": name}, upsell_funnel_create_params.UpsellFunnelCreateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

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
    ) -> UpsellFunnel:
        """
        Gives one funnel with its live version and its draft.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/upsell-funnels/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UpsellFunnel,
        )

    def update(
        self,
        id: str,
        *,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """Changes the name of the funnel.

        The versions do not change.

        Args:
          name: The name that the merchant sees. Customers do not see it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/upsell-funnels/{id}", id=id),
            body=maybe_transform({"name": name}, upsell_funnel_update_params.UpsellFunnelUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    def list(
        self,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        status: UpsellFunnelStatus | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultPageNumberPagination[UpsellFunnelListItem]:
        """
        Lists the funnels of the business, the newest first.

        Args:
          page_number: The default is 0, the first page.

          page_size: 1 to 100. The default is 10.

          status: With no status, the list has the funnels of each status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/upsell-funnels",
            page=SyncDefaultPageNumberPagination[UpsellFunnelListItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                        "status": status,
                    },
                    upsell_funnel_list_params.UpsellFunnelListParams,
                ),
            ),
            model=UpsellFunnelListItem,
        )

    def archive(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """Archives the funnel.

        A live funnel stops its offers. The funnel keeps its offers
        for a restore.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/upsell-funnels/{id}/archive", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    def publish(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """
        Makes the draft the live version of the funnel.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/upsell-funnels/{id}/publish", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    def restore(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """
        Puts an archived funnel back to `draft`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/upsell-funnels/{id}/restore", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    def retrieve_product_options(
        self,
        *,
        upgrade_from: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UpsellProductOptions:
        """
        Gives the products and the collections that live funnels hold, and the products
        that can be an upgrade of `upgrade_from`. A publish can still refuse a product.

        Args:
          upgrade_from: The trigger product of an upgrade offer. The response then has
              `upgrade_products`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/upsell-funnels/product-options",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"upgrade_from": upgrade_from},
                    upsell_funnel_retrieve_product_options_params.UpsellFunnelRetrieveProductOptionsParams,
                ),
            ),
            cast_to=UpsellProductOptions,
        )

    def retrieve_report(
        self,
        id: str,
        *,
        from_: Union[str, datetime] | Omit = omit,
        to: Union[str, datetime] | Omit = omit,
        version: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UpsellReport:
        """
        Gives the result of each offer of one version, and the paths of the customers.
        The counts can be some minutes late.

        Args:
          from_: The report counts the journeys that started at or after this time. The default
              is 30 days before `to`.

          to: The end of the date range. The default is now, and a later time counts as now.
              The range can have a maximum of 366 days.

          version: The number of a published version. The default is the live version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/upsell-funnels/{id}/report", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "from_": from_,
                        "to": to,
                        "version": version,
                    },
                    upsell_funnel_retrieve_report_params.UpsellFunnelRetrieveReportParams,
                ),
            ),
            cast_to=UpsellReport,
        )

    def unpublish(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """Stops the offers of a live funnel.

        The funnel goes back to `draft` and keeps its
        offers.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/upsell-funnels/{id}/unpublish", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    def update_draft(
        self,
        id: str,
        *,
        offers: Iterable[UpsellDraftOfferParam],
        triggers: Iterable[UpsellFunnelTriggerParam],
        first_offer: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """Replaces the draft of the funnel.

        The live version does not change until the
        next publish. The response has new offer IDs, which the next request can use as
        offer keys.

        Args:
          triggers: One or more products, or exactly one collection.

          first_offer: The key of the first offer. Necessary when the draft has offers.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._put(
            path_template("/upsell-funnels/{id}/draft", id=id),
            body=maybe_transform(
                {
                    "offers": offers,
                    "triggers": triggers,
                    "first_offer": first_offer,
                },
                upsell_funnel_update_draft_params.UpsellFunnelUpdateDraftParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )


class AsyncUpsellFunnelsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncUpsellFunnelsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncUpsellFunnelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUpsellFunnelsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncUpsellFunnelsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """
        Adds a funnel with the status `draft` and an empty draft.

        Args:
          name: The name that the merchant sees. Customers do not see it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/upsell-funnels",
            body=await async_maybe_transform({"name": name}, upsell_funnel_create_params.UpsellFunnelCreateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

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
    ) -> UpsellFunnel:
        """
        Gives one funnel with its live version and its draft.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/upsell-funnels/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UpsellFunnel,
        )

    async def update(
        self,
        id: str,
        *,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """Changes the name of the funnel.

        The versions do not change.

        Args:
          name: The name that the merchant sees. Customers do not see it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/upsell-funnels/{id}", id=id),
            body=await async_maybe_transform({"name": name}, upsell_funnel_update_params.UpsellFunnelUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    def list(
        self,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        status: UpsellFunnelStatus | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[UpsellFunnelListItem, AsyncDefaultPageNumberPagination[UpsellFunnelListItem]]:
        """
        Lists the funnels of the business, the newest first.

        Args:
          page_number: The default is 0, the first page.

          page_size: 1 to 100. The default is 10.

          status: With no status, the list has the funnels of each status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/upsell-funnels",
            page=AsyncDefaultPageNumberPagination[UpsellFunnelListItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                        "status": status,
                    },
                    upsell_funnel_list_params.UpsellFunnelListParams,
                ),
            ),
            model=UpsellFunnelListItem,
        )

    async def archive(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """Archives the funnel.

        A live funnel stops its offers. The funnel keeps its offers
        for a restore.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/upsell-funnels/{id}/archive", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    async def publish(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """
        Makes the draft the live version of the funnel.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/upsell-funnels/{id}/publish", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    async def restore(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """
        Puts an archived funnel back to `draft`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/upsell-funnels/{id}/restore", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    async def retrieve_product_options(
        self,
        *,
        upgrade_from: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UpsellProductOptions:
        """
        Gives the products and the collections that live funnels hold, and the products
        that can be an upgrade of `upgrade_from`. A publish can still refuse a product.

        Args:
          upgrade_from: The trigger product of an upgrade offer. The response then has
              `upgrade_products`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/upsell-funnels/product-options",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"upgrade_from": upgrade_from},
                    upsell_funnel_retrieve_product_options_params.UpsellFunnelRetrieveProductOptionsParams,
                ),
            ),
            cast_to=UpsellProductOptions,
        )

    async def retrieve_report(
        self,
        id: str,
        *,
        from_: Union[str, datetime] | Omit = omit,
        to: Union[str, datetime] | Omit = omit,
        version: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UpsellReport:
        """
        Gives the result of each offer of one version, and the paths of the customers.
        The counts can be some minutes late.

        Args:
          from_: The report counts the journeys that started at or after this time. The default
              is 30 days before `to`.

          to: The end of the date range. The default is now, and a later time counts as now.
              The range can have a maximum of 366 days.

          version: The number of a published version. The default is the live version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/upsell-funnels/{id}/report", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "from_": from_,
                        "to": to,
                        "version": version,
                    },
                    upsell_funnel_retrieve_report_params.UpsellFunnelRetrieveReportParams,
                ),
            ),
            cast_to=UpsellReport,
        )

    async def unpublish(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """Stops the offers of a live funnel.

        The funnel goes back to `draft` and keeps its
        offers.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/upsell-funnels/{id}/unpublish", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )

    async def update_draft(
        self,
        id: str,
        *,
        offers: Iterable[UpsellDraftOfferParam],
        triggers: Iterable[UpsellFunnelTriggerParam],
        first_offer: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> UpsellFunnel:
        """Replaces the draft of the funnel.

        The live version does not change until the
        next publish. The response has new offer IDs, which the next request can use as
        offer keys.

        Args:
          triggers: One or more products, or exactly one collection.

          first_offer: The key of the first offer. Necessary when the draft has offers.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._put(
            path_template("/upsell-funnels/{id}/draft", id=id),
            body=await async_maybe_transform(
                {
                    "offers": offers,
                    "triggers": triggers,
                    "first_offer": first_offer,
                },
                upsell_funnel_update_draft_params.UpsellFunnelUpdateDraftParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=UpsellFunnel,
        )


class UpsellFunnelsResourceWithRawResponse:
    def __init__(self, upsell_funnels: UpsellFunnelsResource) -> None:
        self._upsell_funnels = upsell_funnels

        self.create = to_raw_response_wrapper(
            upsell_funnels.create,
        )
        self.retrieve = to_raw_response_wrapper(
            upsell_funnels.retrieve,
        )
        self.update = to_raw_response_wrapper(
            upsell_funnels.update,
        )
        self.list = to_raw_response_wrapper(
            upsell_funnels.list,
        )
        self.archive = to_raw_response_wrapper(
            upsell_funnels.archive,
        )
        self.publish = to_raw_response_wrapper(
            upsell_funnels.publish,
        )
        self.restore = to_raw_response_wrapper(
            upsell_funnels.restore,
        )
        self.retrieve_product_options = to_raw_response_wrapper(
            upsell_funnels.retrieve_product_options,
        )
        self.retrieve_report = to_raw_response_wrapper(
            upsell_funnels.retrieve_report,
        )
        self.unpublish = to_raw_response_wrapper(
            upsell_funnels.unpublish,
        )
        self.update_draft = to_raw_response_wrapper(
            upsell_funnels.update_draft,
        )


class AsyncUpsellFunnelsResourceWithRawResponse:
    def __init__(self, upsell_funnels: AsyncUpsellFunnelsResource) -> None:
        self._upsell_funnels = upsell_funnels

        self.create = async_to_raw_response_wrapper(
            upsell_funnels.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            upsell_funnels.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            upsell_funnels.update,
        )
        self.list = async_to_raw_response_wrapper(
            upsell_funnels.list,
        )
        self.archive = async_to_raw_response_wrapper(
            upsell_funnels.archive,
        )
        self.publish = async_to_raw_response_wrapper(
            upsell_funnels.publish,
        )
        self.restore = async_to_raw_response_wrapper(
            upsell_funnels.restore,
        )
        self.retrieve_product_options = async_to_raw_response_wrapper(
            upsell_funnels.retrieve_product_options,
        )
        self.retrieve_report = async_to_raw_response_wrapper(
            upsell_funnels.retrieve_report,
        )
        self.unpublish = async_to_raw_response_wrapper(
            upsell_funnels.unpublish,
        )
        self.update_draft = async_to_raw_response_wrapper(
            upsell_funnels.update_draft,
        )


class UpsellFunnelsResourceWithStreamingResponse:
    def __init__(self, upsell_funnels: UpsellFunnelsResource) -> None:
        self._upsell_funnels = upsell_funnels

        self.create = to_streamed_response_wrapper(
            upsell_funnels.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            upsell_funnels.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            upsell_funnels.update,
        )
        self.list = to_streamed_response_wrapper(
            upsell_funnels.list,
        )
        self.archive = to_streamed_response_wrapper(
            upsell_funnels.archive,
        )
        self.publish = to_streamed_response_wrapper(
            upsell_funnels.publish,
        )
        self.restore = to_streamed_response_wrapper(
            upsell_funnels.restore,
        )
        self.retrieve_product_options = to_streamed_response_wrapper(
            upsell_funnels.retrieve_product_options,
        )
        self.retrieve_report = to_streamed_response_wrapper(
            upsell_funnels.retrieve_report,
        )
        self.unpublish = to_streamed_response_wrapper(
            upsell_funnels.unpublish,
        )
        self.update_draft = to_streamed_response_wrapper(
            upsell_funnels.update_draft,
        )


class AsyncUpsellFunnelsResourceWithStreamingResponse:
    def __init__(self, upsell_funnels: AsyncUpsellFunnelsResource) -> None:
        self._upsell_funnels = upsell_funnels

        self.create = async_to_streamed_response_wrapper(
            upsell_funnels.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            upsell_funnels.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            upsell_funnels.update,
        )
        self.list = async_to_streamed_response_wrapper(
            upsell_funnels.list,
        )
        self.archive = async_to_streamed_response_wrapper(
            upsell_funnels.archive,
        )
        self.publish = async_to_streamed_response_wrapper(
            upsell_funnels.publish,
        )
        self.restore = async_to_streamed_response_wrapper(
            upsell_funnels.restore,
        )
        self.retrieve_product_options = async_to_streamed_response_wrapper(
            upsell_funnels.retrieve_product_options,
        )
        self.retrieve_report = async_to_streamed_response_wrapper(
            upsell_funnels.retrieve_report,
        )
        self.unpublish = async_to_streamed_response_wrapper(
            upsell_funnels.unpublish,
        )
        self.update_draft = async_to_streamed_response_wrapper(
            upsell_funnels.update_draft,
        )
