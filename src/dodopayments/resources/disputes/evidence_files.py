# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import path_template
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.disputes.evidence_file_upload import EvidenceFileUpload

__all__ = ["EvidenceFilesResource", "AsyncEvidenceFilesResource"]


class EvidenceFilesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> EvidenceFilesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return EvidenceFilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EvidenceFilesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return EvidenceFilesResourceWithStreamingResponse(self)

    def create(
        self,
        dispute_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EvidenceFileUpload:
        """Create an upload URL for one evidence file of the dispute.

        Upload the file to
        this URL. Then send its `file_id` in the challenge request.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not dispute_id:
            raise ValueError(f"Expected a non-empty value for `dispute_id` but received {dispute_id!r}")
        return self._post(
            path_template("/disputes/{dispute_id}/evidence-files", dispute_id=dispute_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EvidenceFileUpload,
        )


class AsyncEvidenceFilesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncEvidenceFilesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncEvidenceFilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEvidenceFilesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncEvidenceFilesResourceWithStreamingResponse(self)

    async def create(
        self,
        dispute_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EvidenceFileUpload:
        """Create an upload URL for one evidence file of the dispute.

        Upload the file to
        this URL. Then send its `file_id` in the challenge request.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not dispute_id:
            raise ValueError(f"Expected a non-empty value for `dispute_id` but received {dispute_id!r}")
        return await self._post(
            path_template("/disputes/{dispute_id}/evidence-files", dispute_id=dispute_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EvidenceFileUpload,
        )


class EvidenceFilesResourceWithRawResponse:
    def __init__(self, evidence_files: EvidenceFilesResource) -> None:
        self._evidence_files = evidence_files

        self.create = to_raw_response_wrapper(
            evidence_files.create,
        )


class AsyncEvidenceFilesResourceWithRawResponse:
    def __init__(self, evidence_files: AsyncEvidenceFilesResource) -> None:
        self._evidence_files = evidence_files

        self.create = async_to_raw_response_wrapper(
            evidence_files.create,
        )


class EvidenceFilesResourceWithStreamingResponse:
    def __init__(self, evidence_files: EvidenceFilesResource) -> None:
        self._evidence_files = evidence_files

        self.create = to_streamed_response_wrapper(
            evidence_files.create,
        )


class AsyncEvidenceFilesResourceWithStreamingResponse:
    def __init__(self, evidence_files: AsyncEvidenceFilesResource) -> None:
        self._evidence_files = evidence_files

        self.create = async_to_streamed_response_wrapper(
            evidence_files.create,
        )
