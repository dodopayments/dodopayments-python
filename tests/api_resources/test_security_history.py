# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from dodopayments import DodoPayments, AsyncDodoPayments
from dodopayments.types import AuditEntry
from dodopayments._utils import parse_datetime
from dodopayments.pagination import SyncItemsCursorPagination, AsyncItemsCursorPagination

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSecurityHistory:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: DodoPayments) -> None:
        security_history = client.security_history.list()
        assert_matches_type(SyncItemsCursorPagination[AuditEntry], security_history, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: DodoPayments) -> None:
        security_history = client.security_history.list(
            action=["string"],
            actor_type=["merchant_user"],
            actor_user_id=["string"],
            category=["string"],
            created_at_gte=parse_datetime("2019-12-27T18:11:19.117Z"),
            created_at_lte=parse_datetime("2019-12-27T18:11:19.117Z"),
            credential_id=["string"],
            cursor="cursor",
            device_id=["string"],
            ip_address="ip_address",
            mode="live",
            page_size=0,
            surface=["dashboard"],
        )
        assert_matches_type(SyncItemsCursorPagination[AuditEntry], security_history, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: DodoPayments) -> None:
        response = client.security_history.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        security_history = response.parse()
        assert_matches_type(SyncItemsCursorPagination[AuditEntry], security_history, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: DodoPayments) -> None:
        with client.security_history.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            security_history = response.parse()
            assert_matches_type(SyncItemsCursorPagination[AuditEntry], security_history, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSecurityHistory:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncDodoPayments) -> None:
        security_history = await async_client.security_history.list()
        assert_matches_type(AsyncItemsCursorPagination[AuditEntry], security_history, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        security_history = await async_client.security_history.list(
            action=["string"],
            actor_type=["merchant_user"],
            actor_user_id=["string"],
            category=["string"],
            created_at_gte=parse_datetime("2019-12-27T18:11:19.117Z"),
            created_at_lte=parse_datetime("2019-12-27T18:11:19.117Z"),
            credential_id=["string"],
            cursor="cursor",
            device_id=["string"],
            ip_address="ip_address",
            mode="live",
            page_size=0,
            surface=["dashboard"],
        )
        assert_matches_type(AsyncItemsCursorPagination[AuditEntry], security_history, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.security_history.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        security_history = await response.parse()
        assert_matches_type(AsyncItemsCursorPagination[AuditEntry], security_history, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.security_history.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            security_history = await response.parse()
            assert_matches_type(AsyncItemsCursorPagination[AuditEntry], security_history, path=["response"])

        assert cast(Any, response.is_closed) is True
