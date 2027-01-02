# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from dodopayments import DodoPayments, AsyncDodoPayments
from dodopayments.pagination import SyncDefaultPageNumberPagination, AsyncDefaultPageNumberPagination
from dodopayments.types.discounts import (
    DiscountCustomer,
    CustomerAttachResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCustomers:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: DodoPayments) -> None:
        customer = client.discounts.customers.list(
            discount_id="discount_id",
        )
        assert_matches_type(SyncDefaultPageNumberPagination[DiscountCustomer], customer, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: DodoPayments) -> None:
        customer = client.discounts.customers.list(
            discount_id="discount_id",
            page_number=0,
            page_size=0,
        )
        assert_matches_type(SyncDefaultPageNumberPagination[DiscountCustomer], customer, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: DodoPayments) -> None:
        response = client.discounts.customers.with_raw_response.list(
            discount_id="discount_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        customer = response.parse()
        assert_matches_type(SyncDefaultPageNumberPagination[DiscountCustomer], customer, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: DodoPayments) -> None:
        with client.discounts.customers.with_streaming_response.list(
            discount_id="discount_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            customer = response.parse()
            assert_matches_type(SyncDefaultPageNumberPagination[DiscountCustomer], customer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `discount_id` but received ''"):
            client.discounts.customers.with_raw_response.list(
                discount_id="",
            )

    @parametrize
    def test_method_attach(self, client: DodoPayments) -> None:
        customer = client.discounts.customers.attach(
            discount_id="discount_id",
            customer_ids=["string"],
        )
        assert_matches_type(CustomerAttachResponse, customer, path=["response"])

    @parametrize
    def test_raw_response_attach(self, client: DodoPayments) -> None:
        response = client.discounts.customers.with_raw_response.attach(
            discount_id="discount_id",
            customer_ids=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        customer = response.parse()
        assert_matches_type(CustomerAttachResponse, customer, path=["response"])

    @parametrize
    def test_streaming_response_attach(self, client: DodoPayments) -> None:
        with client.discounts.customers.with_streaming_response.attach(
            discount_id="discount_id",
            customer_ids=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            customer = response.parse()
            assert_matches_type(CustomerAttachResponse, customer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_attach(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `discount_id` but received ''"):
            client.discounts.customers.with_raw_response.attach(
                discount_id="",
                customer_ids=["string"],
            )

    @parametrize
    def test_method_detach(self, client: DodoPayments) -> None:
        customer = client.discounts.customers.detach(
            customer_id="customer_id",
            discount_id="discount_id",
        )
        assert customer is None

    @parametrize
    def test_raw_response_detach(self, client: DodoPayments) -> None:
        response = client.discounts.customers.with_raw_response.detach(
            customer_id="customer_id",
            discount_id="discount_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        customer = response.parse()
        assert customer is None

    @parametrize
    def test_streaming_response_detach(self, client: DodoPayments) -> None:
        with client.discounts.customers.with_streaming_response.detach(
            customer_id="customer_id",
            discount_id="discount_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            customer = response.parse()
            assert customer is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_detach(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `discount_id` but received ''"):
            client.discounts.customers.with_raw_response.detach(
                customer_id="customer_id",
                discount_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `customer_id` but received ''"):
            client.discounts.customers.with_raw_response.detach(
                customer_id="",
                discount_id="discount_id",
            )


class TestAsyncCustomers:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncDodoPayments) -> None:
        customer = await async_client.discounts.customers.list(
            discount_id="discount_id",
        )
        assert_matches_type(AsyncDefaultPageNumberPagination[DiscountCustomer], customer, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        customer = await async_client.discounts.customers.list(
            discount_id="discount_id",
            page_number=0,
            page_size=0,
        )
        assert_matches_type(AsyncDefaultPageNumberPagination[DiscountCustomer], customer, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.discounts.customers.with_raw_response.list(
            discount_id="discount_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        customer = await response.parse()
        assert_matches_type(AsyncDefaultPageNumberPagination[DiscountCustomer], customer, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.discounts.customers.with_streaming_response.list(
            discount_id="discount_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            customer = await response.parse()
            assert_matches_type(AsyncDefaultPageNumberPagination[DiscountCustomer], customer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `discount_id` but received ''"):
            await async_client.discounts.customers.with_raw_response.list(
                discount_id="",
            )

    @parametrize
    async def test_method_attach(self, async_client: AsyncDodoPayments) -> None:
        customer = await async_client.discounts.customers.attach(
            discount_id="discount_id",
            customer_ids=["string"],
        )
        assert_matches_type(CustomerAttachResponse, customer, path=["response"])

    @parametrize
    async def test_raw_response_attach(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.discounts.customers.with_raw_response.attach(
            discount_id="discount_id",
            customer_ids=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        customer = await response.parse()
        assert_matches_type(CustomerAttachResponse, customer, path=["response"])

    @parametrize
    async def test_streaming_response_attach(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.discounts.customers.with_streaming_response.attach(
            discount_id="discount_id",
            customer_ids=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            customer = await response.parse()
            assert_matches_type(CustomerAttachResponse, customer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_attach(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `discount_id` but received ''"):
            await async_client.discounts.customers.with_raw_response.attach(
                discount_id="",
                customer_ids=["string"],
            )

    @parametrize
    async def test_method_detach(self, async_client: AsyncDodoPayments) -> None:
        customer = await async_client.discounts.customers.detach(
            customer_id="customer_id",
            discount_id="discount_id",
        )
        assert customer is None

    @parametrize
    async def test_raw_response_detach(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.discounts.customers.with_raw_response.detach(
            customer_id="customer_id",
            discount_id="discount_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        customer = await response.parse()
        assert customer is None

    @parametrize
    async def test_streaming_response_detach(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.discounts.customers.with_streaming_response.detach(
            customer_id="customer_id",
            discount_id="discount_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            customer = await response.parse()
            assert customer is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_detach(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `discount_id` but received ''"):
            await async_client.discounts.customers.with_raw_response.detach(
                customer_id="customer_id",
                discount_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `customer_id` but received ''"):
            await async_client.discounts.customers.with_raw_response.detach(
                customer_id="",
                discount_id="discount_id",
            )
