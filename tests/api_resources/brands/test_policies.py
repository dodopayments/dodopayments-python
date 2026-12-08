# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from dodopayments import DodoPayments, AsyncDodoPayments
from dodopayments.types.brands import BrandPolicies

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPolicies:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: DodoPayments) -> None:
        policy = client.brands.policies.retrieve(
            "brnd_8dFiAW42v28JzhlVSocjq",
        )
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: DodoPayments) -> None:
        response = client.brands.policies.with_raw_response.retrieve(
            "brnd_8dFiAW42v28JzhlVSocjq",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        policy = response.parse()
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: DodoPayments) -> None:
        with client.brands.policies.with_streaming_response.retrieve(
            "brnd_8dFiAW42v28JzhlVSocjq",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            policy = response.parse()
            assert_matches_type(BrandPolicies, policy, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.brands.policies.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: DodoPayments) -> None:
        policy = client.brands.policies.update(
            id="brnd_8dFiAW42v28JzhlVSocjq",
            terms_of_service="terms_of_service",
        )
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: DodoPayments) -> None:
        policy = client.brands.policies.update(
            id="brnd_8dFiAW42v28JzhlVSocjq",
            terms_of_service="terms_of_service",
            privacy_policy="privacy_policy",
            refund_policy="refund_policy",
        )
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: DodoPayments) -> None:
        response = client.brands.policies.with_raw_response.update(
            id="brnd_8dFiAW42v28JzhlVSocjq",
            terms_of_service="terms_of_service",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        policy = response.parse()
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: DodoPayments) -> None:
        with client.brands.policies.with_streaming_response.update(
            id="brnd_8dFiAW42v28JzhlVSocjq",
            terms_of_service="terms_of_service",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            policy = response.parse()
            assert_matches_type(BrandPolicies, policy, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.brands.policies.with_raw_response.update(
                id="",
                terms_of_service="terms_of_service",
            )


class TestAsyncPolicies:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncDodoPayments) -> None:
        policy = await async_client.brands.policies.retrieve(
            "brnd_8dFiAW42v28JzhlVSocjq",
        )
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.brands.policies.with_raw_response.retrieve(
            "brnd_8dFiAW42v28JzhlVSocjq",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        policy = await response.parse()
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.brands.policies.with_streaming_response.retrieve(
            "brnd_8dFiAW42v28JzhlVSocjq",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            policy = await response.parse()
            assert_matches_type(BrandPolicies, policy, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.brands.policies.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncDodoPayments) -> None:
        policy = await async_client.brands.policies.update(
            id="brnd_8dFiAW42v28JzhlVSocjq",
            terms_of_service="terms_of_service",
        )
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        policy = await async_client.brands.policies.update(
            id="brnd_8dFiAW42v28JzhlVSocjq",
            terms_of_service="terms_of_service",
            privacy_policy="privacy_policy",
            refund_policy="refund_policy",
        )
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.brands.policies.with_raw_response.update(
            id="brnd_8dFiAW42v28JzhlVSocjq",
            terms_of_service="terms_of_service",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        policy = await response.parse()
        assert_matches_type(BrandPolicies, policy, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.brands.policies.with_streaming_response.update(
            id="brnd_8dFiAW42v28JzhlVSocjq",
            terms_of_service="terms_of_service",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            policy = await response.parse()
            assert_matches_type(BrandPolicies, policy, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.brands.policies.with_raw_response.update(
                id="",
                terms_of_service="terms_of_service",
            )
