# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from dodopayments import DodoPayments, AsyncDodoPayments
from dodopayments.pagination import SyncDefaultPageNumberPagination, AsyncDefaultPageNumberPagination
from dodopayments.types.disputes import DisputeEvidence

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestEvidences:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: DodoPayments) -> None:
        evidence = client.disputes.evidences.retrieve(
            evidence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            dispute_id="dispute_id",
        )
        assert_matches_type(DisputeEvidence, evidence, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: DodoPayments) -> None:
        response = client.disputes.evidences.with_raw_response.retrieve(
            evidence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            dispute_id="dispute_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evidence = response.parse()
        assert_matches_type(DisputeEvidence, evidence, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: DodoPayments) -> None:
        with client.disputes.evidences.with_streaming_response.retrieve(
            evidence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            dispute_id="dispute_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evidence = response.parse()
            assert_matches_type(DisputeEvidence, evidence, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dispute_id` but received ''"):
            client.disputes.evidences.with_raw_response.retrieve(
                evidence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                dispute_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `evidence_id` but received ''"):
            client.disputes.evidences.with_raw_response.retrieve(
                evidence_id="",
                dispute_id="dispute_id",
            )

    @parametrize
    def test_method_list(self, client: DodoPayments) -> None:
        evidence = client.disputes.evidences.list(
            dispute_id="dispute_id",
        )
        assert_matches_type(SyncDefaultPageNumberPagination[DisputeEvidence], evidence, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: DodoPayments) -> None:
        evidence = client.disputes.evidences.list(
            dispute_id="dispute_id",
            page_number=0,
            page_size=0,
        )
        assert_matches_type(SyncDefaultPageNumberPagination[DisputeEvidence], evidence, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: DodoPayments) -> None:
        response = client.disputes.evidences.with_raw_response.list(
            dispute_id="dispute_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evidence = response.parse()
        assert_matches_type(SyncDefaultPageNumberPagination[DisputeEvidence], evidence, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: DodoPayments) -> None:
        with client.disputes.evidences.with_streaming_response.list(
            dispute_id="dispute_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evidence = response.parse()
            assert_matches_type(SyncDefaultPageNumberPagination[DisputeEvidence], evidence, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dispute_id` but received ''"):
            client.disputes.evidences.with_raw_response.list(
                dispute_id="",
            )


class TestAsyncEvidences:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncDodoPayments) -> None:
        evidence = await async_client.disputes.evidences.retrieve(
            evidence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            dispute_id="dispute_id",
        )
        assert_matches_type(DisputeEvidence, evidence, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.disputes.evidences.with_raw_response.retrieve(
            evidence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            dispute_id="dispute_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evidence = await response.parse()
        assert_matches_type(DisputeEvidence, evidence, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.disputes.evidences.with_streaming_response.retrieve(
            evidence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            dispute_id="dispute_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evidence = await response.parse()
            assert_matches_type(DisputeEvidence, evidence, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dispute_id` but received ''"):
            await async_client.disputes.evidences.with_raw_response.retrieve(
                evidence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                dispute_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `evidence_id` but received ''"):
            await async_client.disputes.evidences.with_raw_response.retrieve(
                evidence_id="",
                dispute_id="dispute_id",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncDodoPayments) -> None:
        evidence = await async_client.disputes.evidences.list(
            dispute_id="dispute_id",
        )
        assert_matches_type(AsyncDefaultPageNumberPagination[DisputeEvidence], evidence, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        evidence = await async_client.disputes.evidences.list(
            dispute_id="dispute_id",
            page_number=0,
            page_size=0,
        )
        assert_matches_type(AsyncDefaultPageNumberPagination[DisputeEvidence], evidence, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.disputes.evidences.with_raw_response.list(
            dispute_id="dispute_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evidence = await response.parse()
        assert_matches_type(AsyncDefaultPageNumberPagination[DisputeEvidence], evidence, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.disputes.evidences.with_streaming_response.list(
            dispute_id="dispute_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evidence = await response.parse()
            assert_matches_type(AsyncDefaultPageNumberPagination[DisputeEvidence], evidence, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dispute_id` but received ''"):
            await async_client.disputes.evidences.with_raw_response.list(
                dispute_id="",
            )
