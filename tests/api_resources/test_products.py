# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from dodopayments import DodoPayments, AsyncDodoPayments
from dodopayments.types import (
    Product,
    ProductListResponse,
    ProductUpdateFilesResponse,
)
from dodopayments.pagination import SyncDefaultPageNumberPagination, AsyncDefaultPageNumberPagination

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestProducts:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: DodoPayments) -> None:
        product = client.products.create(
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
            },
            tax_category="digital_products",
        )
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: DodoPayments) -> None:
        product = client.products.create(
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
                "discount": 0,
                "discount_bps": 0,
                "pay_what_you_want": True,
                "purchasing_power_parity": True,
                "suggested_price": 0,
                "tax_inclusive": True,
            },
            tax_category="digital_products",
            addons=["string"],
            brand_id="brand_id",
            credit_entitlements=[
                {
                    "credit_entitlement_id": "credit_entitlement_id",
                    "credits_amount": "credits_amount",
                    "auto_top_up": {
                        "enabled": True,
                        "credits": "credits",
                        "max_refills_per_period": 0,
                        "threshold": "threshold",
                    },
                    "currency": "AED",
                    "expires_after_days": 0,
                    "expires_at_renewal": True,
                    "low_balance_threshold_percent": 0,
                    "max_rollover_count": 0,
                    "overage_behavior": "forgive_at_reset",
                    "overage_enabled": True,
                    "overage_limit": "overage_limit",
                    "price_per_unit": "price_per_unit",
                    "proration_behavior": "prorate",
                    "rollover_enabled": True,
                    "rollover_percentage": 0,
                    "rollover_timeframe_count": 0,
                    "rollover_timeframe_interval": "Day",
                    "trial_credits": "trial_credits",
                    "trial_credits_expire_after_trial": True,
                }
            ],
            description="description",
            digital_product_delivery={
                "external_url": "external_url",
                "instructions": "instructions",
            },
            entitlements=[{"entitlement_id": "entitlement_id"}],
            license_key_activation_message="license_key_activation_message",
            license_key_activations_limit=0,
            license_key_duration={
                "count": 0,
                "interval": "Day",
            },
            license_key_enabled=True,
            metadata={"foo": "string"},
            pricing_mode="by_currency",
            receipt_note="receipt_note",
        )
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: DodoPayments) -> None:
        response = client.products.with_raw_response.create(
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
            },
            tax_category="digital_products",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = response.parse()
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: DodoPayments) -> None:
        with client.products.with_streaming_response.create(
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
            },
            tax_category="digital_products",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = response.parse()
            assert_matches_type(Product, product, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: DodoPayments) -> None:
        product = client.products.retrieve(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        )
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    def test_method_retrieve_with_all_params(self, client: DodoPayments) -> None:
        product = client.products.retrieve(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            locale="locale",
        )
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: DodoPayments) -> None:
        response = client.products.with_raw_response.retrieve(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = response.parse()
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: DodoPayments) -> None:
        with client.products.with_streaming_response.retrieve(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = response.parse()
            assert_matches_type(Product, product, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.products.with_raw_response.retrieve(
                id="",
            )

    @parametrize
    def test_method_update(self, client: DodoPayments) -> None:
        product = client.products.update(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        )
        assert product is None

    @parametrize
    def test_method_update_with_all_params(self, client: DodoPayments) -> None:
        product = client.products.update(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            addons=["string"],
            brand_id="brand_id",
            credit_entitlements=[
                {
                    "credit_entitlement_id": "credit_entitlement_id",
                    "credits_amount": "credits_amount",
                    "auto_top_up": {
                        "enabled": True,
                        "credits": "credits",
                        "max_refills_per_period": 0,
                        "threshold": "threshold",
                    },
                    "currency": "AED",
                    "expires_after_days": 0,
                    "expires_at_renewal": True,
                    "low_balance_threshold_percent": 0,
                    "max_rollover_count": 0,
                    "overage_behavior": "forgive_at_reset",
                    "overage_enabled": True,
                    "overage_limit": "overage_limit",
                    "price_per_unit": "price_per_unit",
                    "proration_behavior": "prorate",
                    "rollover_enabled": True,
                    "rollover_percentage": 0,
                    "rollover_timeframe_count": 0,
                    "rollover_timeframe_interval": "Day",
                    "trial_credits": "trial_credits",
                    "trial_credits_expire_after_trial": True,
                }
            ],
            description="description",
            digital_product_delivery={
                "external_url": "external_url",
                "files": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "instructions": "instructions",
            },
            entitlements=[{"entitlement_id": "entitlement_id"}],
            image_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            license_key_activation_message="license_key_activation_message",
            license_key_activations_limit=0,
            license_key_duration={
                "count": 0,
                "interval": "Day",
            },
            license_key_enabled=True,
            metadata={"foo": "string"},
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
                "discount": 0,
                "discount_bps": 0,
                "pay_what_you_want": True,
                "purchasing_power_parity": True,
                "suggested_price": 0,
                "tax_inclusive": True,
            },
            pricing_mode="by_currency",
            receipt_note="receipt_note",
            tax_category="digital_products",
        )
        assert product is None

    @parametrize
    def test_raw_response_update(self, client: DodoPayments) -> None:
        response = client.products.with_raw_response.update(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = response.parse()
        assert product is None

    @parametrize
    def test_streaming_response_update(self, client: DodoPayments) -> None:
        with client.products.with_streaming_response.update(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = response.parse()
            assert product is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.products.with_raw_response.update(
                id="",
            )

    @parametrize
    def test_method_list(self, client: DodoPayments) -> None:
        product = client.products.list()
        assert_matches_type(SyncDefaultPageNumberPagination[ProductListResponse], product, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: DodoPayments) -> None:
        product = client.products.list(
            archived=True,
            brand_id="brand_id",
            locale="locale",
            page_number=0,
            page_size=0,
            recurring=True,
        )
        assert_matches_type(SyncDefaultPageNumberPagination[ProductListResponse], product, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: DodoPayments) -> None:
        response = client.products.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = response.parse()
        assert_matches_type(SyncDefaultPageNumberPagination[ProductListResponse], product, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: DodoPayments) -> None:
        with client.products.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = response.parse()
            assert_matches_type(SyncDefaultPageNumberPagination[ProductListResponse], product, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_archive(self, client: DodoPayments) -> None:
        product = client.products.archive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        )
        assert product is None

    @parametrize
    def test_raw_response_archive(self, client: DodoPayments) -> None:
        response = client.products.with_raw_response.archive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = response.parse()
        assert product is None

    @parametrize
    def test_streaming_response_archive(self, client: DodoPayments) -> None:
        with client.products.with_streaming_response.archive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = response.parse()
            assert product is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_archive(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.products.with_raw_response.archive(
                "",
            )

    @parametrize
    def test_method_unarchive(self, client: DodoPayments) -> None:
        product = client.products.unarchive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        )
        assert product is None

    @parametrize
    def test_raw_response_unarchive(self, client: DodoPayments) -> None:
        response = client.products.with_raw_response.unarchive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = response.parse()
        assert product is None

    @parametrize
    def test_streaming_response_unarchive(self, client: DodoPayments) -> None:
        with client.products.with_streaming_response.unarchive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = response.parse()
            assert product is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_unarchive(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.products.with_raw_response.unarchive(
                "",
            )

    @parametrize
    def test_method_update_files(self, client: DodoPayments) -> None:
        product = client.products.update_files(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            file_name="file_name",
        )
        assert_matches_type(ProductUpdateFilesResponse, product, path=["response"])

    @parametrize
    def test_raw_response_update_files(self, client: DodoPayments) -> None:
        response = client.products.with_raw_response.update_files(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            file_name="file_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = response.parse()
        assert_matches_type(ProductUpdateFilesResponse, product, path=["response"])

    @parametrize
    def test_streaming_response_update_files(self, client: DodoPayments) -> None:
        with client.products.with_streaming_response.update_files(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            file_name="file_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = response.parse()
            assert_matches_type(ProductUpdateFilesResponse, product, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_files(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.products.with_raw_response.update_files(
                id="",
                file_name="file_name",
            )


class TestAsyncProducts:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.create(
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
            },
            tax_category="digital_products",
        )
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.create(
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
                "discount": 0,
                "discount_bps": 0,
                "pay_what_you_want": True,
                "purchasing_power_parity": True,
                "suggested_price": 0,
                "tax_inclusive": True,
            },
            tax_category="digital_products",
            addons=["string"],
            brand_id="brand_id",
            credit_entitlements=[
                {
                    "credit_entitlement_id": "credit_entitlement_id",
                    "credits_amount": "credits_amount",
                    "auto_top_up": {
                        "enabled": True,
                        "credits": "credits",
                        "max_refills_per_period": 0,
                        "threshold": "threshold",
                    },
                    "currency": "AED",
                    "expires_after_days": 0,
                    "expires_at_renewal": True,
                    "low_balance_threshold_percent": 0,
                    "max_rollover_count": 0,
                    "overage_behavior": "forgive_at_reset",
                    "overage_enabled": True,
                    "overage_limit": "overage_limit",
                    "price_per_unit": "price_per_unit",
                    "proration_behavior": "prorate",
                    "rollover_enabled": True,
                    "rollover_percentage": 0,
                    "rollover_timeframe_count": 0,
                    "rollover_timeframe_interval": "Day",
                    "trial_credits": "trial_credits",
                    "trial_credits_expire_after_trial": True,
                }
            ],
            description="description",
            digital_product_delivery={
                "external_url": "external_url",
                "instructions": "instructions",
            },
            entitlements=[{"entitlement_id": "entitlement_id"}],
            license_key_activation_message="license_key_activation_message",
            license_key_activations_limit=0,
            license_key_duration={
                "count": 0,
                "interval": "Day",
            },
            license_key_enabled=True,
            metadata={"foo": "string"},
            pricing_mode="by_currency",
            receipt_note="receipt_note",
        )
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.products.with_raw_response.create(
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
            },
            tax_category="digital_products",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = await response.parse()
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.products.with_streaming_response.create(
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
            },
            tax_category="digital_products",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = await response.parse()
            assert_matches_type(Product, product, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.retrieve(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        )
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.retrieve(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            locale="locale",
        )
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.products.with_raw_response.retrieve(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = await response.parse()
        assert_matches_type(Product, product, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.products.with_streaming_response.retrieve(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = await response.parse()
            assert_matches_type(Product, product, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.products.with_raw_response.retrieve(
                id="",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.update(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        )
        assert product is None

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.update(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            addons=["string"],
            brand_id="brand_id",
            credit_entitlements=[
                {
                    "credit_entitlement_id": "credit_entitlement_id",
                    "credits_amount": "credits_amount",
                    "auto_top_up": {
                        "enabled": True,
                        "credits": "credits",
                        "max_refills_per_period": 0,
                        "threshold": "threshold",
                    },
                    "currency": "AED",
                    "expires_after_days": 0,
                    "expires_at_renewal": True,
                    "low_balance_threshold_percent": 0,
                    "max_rollover_count": 0,
                    "overage_behavior": "forgive_at_reset",
                    "overage_enabled": True,
                    "overage_limit": "overage_limit",
                    "price_per_unit": "price_per_unit",
                    "proration_behavior": "prorate",
                    "rollover_enabled": True,
                    "rollover_percentage": 0,
                    "rollover_timeframe_count": 0,
                    "rollover_timeframe_interval": "Day",
                    "trial_credits": "trial_credits",
                    "trial_credits_expire_after_trial": True,
                }
            ],
            description="description",
            digital_product_delivery={
                "external_url": "external_url",
                "files": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "instructions": "instructions",
            },
            entitlements=[{"entitlement_id": "entitlement_id"}],
            image_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            license_key_activation_message="license_key_activation_message",
            license_key_activations_limit=0,
            license_key_duration={
                "count": 0,
                "interval": "Day",
            },
            license_key_enabled=True,
            metadata={"foo": "string"},
            name="name",
            price={
                "currency": "AED",
                "price": 0,
                "type": "one_time_price",
                "discount": 0,
                "discount_bps": 0,
                "pay_what_you_want": True,
                "purchasing_power_parity": True,
                "suggested_price": 0,
                "tax_inclusive": True,
            },
            pricing_mode="by_currency",
            receipt_note="receipt_note",
            tax_category="digital_products",
        )
        assert product is None

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.products.with_raw_response.update(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = await response.parse()
        assert product is None

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.products.with_streaming_response.update(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = await response.parse()
            assert product is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.products.with_raw_response.update(
                id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.list()
        assert_matches_type(AsyncDefaultPageNumberPagination[ProductListResponse], product, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.list(
            archived=True,
            brand_id="brand_id",
            locale="locale",
            page_number=0,
            page_size=0,
            recurring=True,
        )
        assert_matches_type(AsyncDefaultPageNumberPagination[ProductListResponse], product, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.products.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = await response.parse()
        assert_matches_type(AsyncDefaultPageNumberPagination[ProductListResponse], product, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.products.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = await response.parse()
            assert_matches_type(AsyncDefaultPageNumberPagination[ProductListResponse], product, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_archive(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.archive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        )
        assert product is None

    @parametrize
    async def test_raw_response_archive(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.products.with_raw_response.archive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = await response.parse()
        assert product is None

    @parametrize
    async def test_streaming_response_archive(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.products.with_streaming_response.archive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = await response.parse()
            assert product is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_archive(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.products.with_raw_response.archive(
                "",
            )

    @parametrize
    async def test_method_unarchive(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.unarchive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        )
        assert product is None

    @parametrize
    async def test_raw_response_unarchive(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.products.with_raw_response.unarchive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = await response.parse()
        assert product is None

    @parametrize
    async def test_streaming_response_unarchive(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.products.with_streaming_response.unarchive(
            "pdt_R8AWMPiV8RyJElcCKvAID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = await response.parse()
            assert product is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_unarchive(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.products.with_raw_response.unarchive(
                "",
            )

    @parametrize
    async def test_method_update_files(self, async_client: AsyncDodoPayments) -> None:
        product = await async_client.products.update_files(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            file_name="file_name",
        )
        assert_matches_type(ProductUpdateFilesResponse, product, path=["response"])

    @parametrize
    async def test_raw_response_update_files(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.products.with_raw_response.update_files(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            file_name="file_name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        product = await response.parse()
        assert_matches_type(ProductUpdateFilesResponse, product, path=["response"])

    @parametrize
    async def test_streaming_response_update_files(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.products.with_streaming_response.update_files(
            id="pdt_R8AWMPiV8RyJElcCKvAID",
            file_name="file_name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            product = await response.parse()
            assert_matches_type(ProductUpdateFilesResponse, product, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_files(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.products.with_raw_response.update_files(
                id="",
                file_name="file_name",
            )
