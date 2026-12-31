# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from dodopayments import DodoPayments, AsyncDodoPayments
from dodopayments.types import (
    UpsellFunnel,
    UpsellReport,
    UpsellFunnelListItem,
    UpsellProductOptions,
)
from dodopayments._utils import parse_datetime
from dodopayments.pagination import SyncDefaultPageNumberPagination, AsyncDefaultPageNumberPagination

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestUpsellFunnels:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.create(
            name="name",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.create(
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.create(
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.retrieve(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.upsell_funnels.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.update(
            id="id",
            name="name",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.update(
            id="id",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.update(
            id="id",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.upsell_funnels.with_raw_response.update(
                id="",
                name="name",
            )

    @parametrize
    def test_method_list(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.list()
        assert_matches_type(SyncDefaultPageNumberPagination[UpsellFunnelListItem], upsell_funnel, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.list(
            page_number=0,
            page_size=0,
            status="draft",
        )
        assert_matches_type(SyncDefaultPageNumberPagination[UpsellFunnelListItem], upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(SyncDefaultPageNumberPagination[UpsellFunnelListItem], upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(SyncDefaultPageNumberPagination[UpsellFunnelListItem], upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_archive(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.archive(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_archive(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.archive(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_archive(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.archive(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_archive(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.upsell_funnels.with_raw_response.archive(
                "",
            )

    @parametrize
    def test_method_publish(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.publish(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_publish(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.publish(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_publish(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.publish(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_publish(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.upsell_funnels.with_raw_response.publish(
                "",
            )

    @parametrize
    def test_method_restore(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.restore(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_restore(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.restore(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_restore(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.restore(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_restore(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.upsell_funnels.with_raw_response.restore(
                "",
            )

    @parametrize
    def test_method_retrieve_product_options(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.retrieve_product_options()
        assert_matches_type(UpsellProductOptions, upsell_funnel, path=["response"])

    @parametrize
    def test_method_retrieve_product_options_with_all_params(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.retrieve_product_options(
            upgrade_from="upgrade_from",
        )
        assert_matches_type(UpsellProductOptions, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_retrieve_product_options(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.retrieve_product_options()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellProductOptions, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_product_options(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.retrieve_product_options() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellProductOptions, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve_report(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.retrieve_report(
            id="id",
        )
        assert_matches_type(UpsellReport, upsell_funnel, path=["response"])

    @parametrize
    def test_method_retrieve_report_with_all_params(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.retrieve_report(
            id="id",
            from_=parse_datetime("2019-12-27T18:11:19.117Z"),
            to=parse_datetime("2019-12-27T18:11:19.117Z"),
            version=0,
        )
        assert_matches_type(UpsellReport, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_retrieve_report(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.retrieve_report(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellReport, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_report(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.retrieve_report(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellReport, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_report(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.upsell_funnels.with_raw_response.retrieve_report(
                id="",
            )

    @parametrize
    def test_method_unpublish(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.unpublish(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_unpublish(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.unpublish(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_unpublish(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.unpublish(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_unpublish(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.upsell_funnels.with_raw_response.unpublish(
                "",
            )

    @parametrize
    def test_method_update_draft(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.update_draft(
            id="id",
            offers=[
                {
                    "key": "key",
                    "kind": "purchase",
                    "product_id": "product_id",
                }
            ],
            triggers=[
                {
                    "ref_id": "ref_id",
                    "scope": "product",
                }
            ],
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_method_update_draft_with_all_params(self, client: DodoPayments) -> None:
        upsell_funnel = client.upsell_funnels.update_draft(
            id="id",
            offers=[
                {
                    "key": "key",
                    "kind": "purchase",
                    "product_id": "product_id",
                    "accepted": "accepted",
                    "addons": [
                        {
                            "addon_id": "addon_id",
                            "default_quantity": 0,
                            "max_quantity": 0,
                        }
                    ],
                    "condition": {
                        "kind": "one_click_available",
                        "params": {},
                    },
                    "declined": "declined",
                    "discount_id": "discount_id",
                    "headline": "headline",
                    "timer_seconds": 0,
                }
            ],
            triggers=[
                {
                    "ref_id": "ref_id",
                    "scope": "product",
                }
            ],
            first_offer="first_offer",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_raw_response_update_draft(self, client: DodoPayments) -> None:
        response = client.upsell_funnels.with_raw_response.update_draft(
            id="id",
            offers=[
                {
                    "key": "key",
                    "kind": "purchase",
                    "product_id": "product_id",
                }
            ],
            triggers=[
                {
                    "ref_id": "ref_id",
                    "scope": "product",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    def test_streaming_response_update_draft(self, client: DodoPayments) -> None:
        with client.upsell_funnels.with_streaming_response.update_draft(
            id="id",
            offers=[
                {
                    "key": "key",
                    "kind": "purchase",
                    "product_id": "product_id",
                }
            ],
            triggers=[
                {
                    "ref_id": "ref_id",
                    "scope": "product",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_draft(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.upsell_funnels.with_raw_response.update_draft(
                id="",
                offers=[
                    {
                        "key": "key",
                        "kind": "purchase",
                        "product_id": "product_id",
                    }
                ],
                triggers=[
                    {
                        "ref_id": "ref_id",
                        "scope": "product",
                    }
                ],
            )


class TestAsyncUpsellFunnels:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.create(
            name="name",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.create(
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.create(
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.retrieve(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.upsell_funnels.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.update(
            id="id",
            name="name",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.update(
            id="id",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.update(
            id="id",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.upsell_funnels.with_raw_response.update(
                id="",
                name="name",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.list()
        assert_matches_type(AsyncDefaultPageNumberPagination[UpsellFunnelListItem], upsell_funnel, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.list(
            page_number=0,
            page_size=0,
            status="draft",
        )
        assert_matches_type(AsyncDefaultPageNumberPagination[UpsellFunnelListItem], upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(AsyncDefaultPageNumberPagination[UpsellFunnelListItem], upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(
                AsyncDefaultPageNumberPagination[UpsellFunnelListItem], upsell_funnel, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_archive(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.archive(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_archive(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.archive(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_archive(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.archive(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_archive(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.upsell_funnels.with_raw_response.archive(
                "",
            )

    @parametrize
    async def test_method_publish(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.publish(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_publish(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.publish(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_publish(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.publish(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_publish(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.upsell_funnels.with_raw_response.publish(
                "",
            )

    @parametrize
    async def test_method_restore(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.restore(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_restore(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.restore(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_restore(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.restore(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_restore(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.upsell_funnels.with_raw_response.restore(
                "",
            )

    @parametrize
    async def test_method_retrieve_product_options(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.retrieve_product_options()
        assert_matches_type(UpsellProductOptions, upsell_funnel, path=["response"])

    @parametrize
    async def test_method_retrieve_product_options_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.retrieve_product_options(
            upgrade_from="upgrade_from",
        )
        assert_matches_type(UpsellProductOptions, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_product_options(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.retrieve_product_options()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellProductOptions, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_product_options(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.retrieve_product_options() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellProductOptions, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve_report(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.retrieve_report(
            id="id",
        )
        assert_matches_type(UpsellReport, upsell_funnel, path=["response"])

    @parametrize
    async def test_method_retrieve_report_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.retrieve_report(
            id="id",
            from_=parse_datetime("2019-12-27T18:11:19.117Z"),
            to=parse_datetime("2019-12-27T18:11:19.117Z"),
            version=0,
        )
        assert_matches_type(UpsellReport, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_report(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.retrieve_report(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellReport, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_report(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.retrieve_report(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellReport, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_report(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.upsell_funnels.with_raw_response.retrieve_report(
                id="",
            )

    @parametrize
    async def test_method_unpublish(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.unpublish(
            "id",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_unpublish(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.unpublish(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_unpublish(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.unpublish(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_unpublish(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.upsell_funnels.with_raw_response.unpublish(
                "",
            )

    @parametrize
    async def test_method_update_draft(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.update_draft(
            id="id",
            offers=[
                {
                    "key": "key",
                    "kind": "purchase",
                    "product_id": "product_id",
                }
            ],
            triggers=[
                {
                    "ref_id": "ref_id",
                    "scope": "product",
                }
            ],
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_method_update_draft_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        upsell_funnel = await async_client.upsell_funnels.update_draft(
            id="id",
            offers=[
                {
                    "key": "key",
                    "kind": "purchase",
                    "product_id": "product_id",
                    "accepted": "accepted",
                    "addons": [
                        {
                            "addon_id": "addon_id",
                            "default_quantity": 0,
                            "max_quantity": 0,
                        }
                    ],
                    "condition": {
                        "kind": "one_click_available",
                        "params": {},
                    },
                    "declined": "declined",
                    "discount_id": "discount_id",
                    "headline": "headline",
                    "timer_seconds": 0,
                }
            ],
            triggers=[
                {
                    "ref_id": "ref_id",
                    "scope": "product",
                }
            ],
            first_offer="first_offer",
        )
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_raw_response_update_draft(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.upsell_funnels.with_raw_response.update_draft(
            id="id",
            offers=[
                {
                    "key": "key",
                    "kind": "purchase",
                    "product_id": "product_id",
                }
            ],
            triggers=[
                {
                    "ref_id": "ref_id",
                    "scope": "product",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upsell_funnel = await response.parse()
        assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

    @parametrize
    async def test_streaming_response_update_draft(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.upsell_funnels.with_streaming_response.update_draft(
            id="id",
            offers=[
                {
                    "key": "key",
                    "kind": "purchase",
                    "product_id": "product_id",
                }
            ],
            triggers=[
                {
                    "ref_id": "ref_id",
                    "scope": "product",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upsell_funnel = await response.parse()
            assert_matches_type(UpsellFunnel, upsell_funnel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_draft(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.upsell_funnels.with_raw_response.update_draft(
                id="",
                offers=[
                    {
                        "key": "key",
                        "kind": "purchase",
                        "product_id": "product_id",
                    }
                ],
                triggers=[
                    {
                        "ref_id": "ref_id",
                        "scope": "product",
                    }
                ],
            )
