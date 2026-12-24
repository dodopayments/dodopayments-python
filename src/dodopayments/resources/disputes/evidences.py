# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform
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
from ...types.disputes import evidence_list_params
from ...types.disputes.dispute_evidence import DisputeEvidence

__all__ = ["EvidencesResource", "AsyncEvidencesResource"]


class EvidencesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> EvidencesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return EvidencesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EvidencesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return EvidencesResourceWithStreamingResponse(self)

    def retrieve(
        self,
        evidence_id: str,
        *,
        dispute_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DisputeEvidence:
        """
        Get one evidence of a dispute.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dispute_id:
            raise ValueError(f"Expected a non-empty value for `dispute_id` but received {dispute_id!r}")
        if not evidence_id:
            raise ValueError(f"Expected a non-empty value for `evidence_id` but received {evidence_id!r}")
        return self._get(
            path_template(
                "/disputes/{dispute_id}/evidences/{evidence_id}", dispute_id=dispute_id, evidence_id=evidence_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DisputeEvidence,
        )

    def list(
        self,
        dispute_id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultPageNumberPagination[DisputeEvidence]:
        """
        List the evidences of a dispute, newest first.

        Args:
          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dispute_id:
            raise ValueError(f"Expected a non-empty value for `dispute_id` but received {dispute_id!r}")
        return self._get_api_list(
            path_template("/disputes/{dispute_id}/evidences", dispute_id=dispute_id),
            page=SyncDefaultPageNumberPagination[DisputeEvidence],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    evidence_list_params.EvidenceListParams,
                ),
            ),
            model=DisputeEvidence,
        )


class AsyncEvidencesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncEvidencesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncEvidencesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEvidencesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncEvidencesResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        evidence_id: str,
        *,
        dispute_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DisputeEvidence:
        """
        Get one evidence of a dispute.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dispute_id:
            raise ValueError(f"Expected a non-empty value for `dispute_id` but received {dispute_id!r}")
        if not evidence_id:
            raise ValueError(f"Expected a non-empty value for `evidence_id` but received {evidence_id!r}")
        return await self._get(
            path_template(
                "/disputes/{dispute_id}/evidences/{evidence_id}", dispute_id=dispute_id, evidence_id=evidence_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DisputeEvidence,
        )

    def list(
        self,
        dispute_id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[DisputeEvidence, AsyncDefaultPageNumberPagination[DisputeEvidence]]:
        """
        List the evidences of a dispute, newest first.

        Args:
          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dispute_id:
            raise ValueError(f"Expected a non-empty value for `dispute_id` but received {dispute_id!r}")
        return self._get_api_list(
            path_template("/disputes/{dispute_id}/evidences", dispute_id=dispute_id),
            page=AsyncDefaultPageNumberPagination[DisputeEvidence],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    evidence_list_params.EvidenceListParams,
                ),
            ),
            model=DisputeEvidence,
        )


class EvidencesResourceWithRawResponse:
    def __init__(self, evidences: EvidencesResource) -> None:
        self._evidences = evidences

        self.retrieve = to_raw_response_wrapper(
            evidences.retrieve,
        )
        self.list = to_raw_response_wrapper(
            evidences.list,
        )


class AsyncEvidencesResourceWithRawResponse:
    def __init__(self, evidences: AsyncEvidencesResource) -> None:
        self._evidences = evidences

        self.retrieve = async_to_raw_response_wrapper(
            evidences.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            evidences.list,
        )


class EvidencesResourceWithStreamingResponse:
    def __init__(self, evidences: EvidencesResource) -> None:
        self._evidences = evidences

        self.retrieve = to_streamed_response_wrapper(
            evidences.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            evidences.list,
        )


class AsyncEvidencesResourceWithStreamingResponse:
    def __init__(self, evidences: AsyncEvidencesResource) -> None:
        self._evidences = evidences

        self.retrieve = async_to_streamed_response_wrapper(
            evidences.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            evidences.list,
        )
