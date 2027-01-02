# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
import json
import time
from typing import Any, Dict, cast
from datetime import datetime, timezone

import httpx
import pytest
import standardwebhooks

from tests import webhook_vectors
from tests.utils import assert_matches_type
from dodopayments import DodoPayments, AsyncDodoPayments
from dodopayments.types import (
    WebhookDetails,
    WebhookRetrieveSecretResponse,
)
from dodopayments._webhooks import UnknownWebhookEvent
from dodopayments.pagination import SyncCursorPagePagination, AsyncCursorPagePagination
from dodopayments._exceptions import DodoPaymentsError, APIWebhookValidationError

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestWebhooks:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: DodoPayments) -> None:
        webhook = client.webhooks.create(
            url="url",
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: DodoPayments) -> None:
        webhook = client.webhooks.create(
            url="url",
            description="description",
            disabled=True,
            filter_types=["payment.succeeded"],
            headers={"foo": "string"},
            api_idempotency_key="idempotency_key",
            metadata={"foo": "string"},
            rate_limit=0,
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: DodoPayments) -> None:
        response = client.webhooks.with_raw_response.create(
            url="url",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: DodoPayments) -> None:
        with client.webhooks.with_streaming_response.create(
            url="url",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert_matches_type(WebhookDetails, webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: DodoPayments) -> None:
        webhook = client.webhooks.retrieve(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: DodoPayments) -> None:
        response = client.webhooks.with_raw_response.retrieve(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: DodoPayments) -> None:
        with client.webhooks.with_streaming_response.retrieve(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert_matches_type(WebhookDetails, webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            client.webhooks.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: DodoPayments) -> None:
        webhook = client.webhooks.update(
            webhook_id="whk_YdWqVEGKmSYKbsIyDxEab",
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: DodoPayments) -> None:
        webhook = client.webhooks.update(
            webhook_id="whk_YdWqVEGKmSYKbsIyDxEab",
            description="description",
            disabled=True,
            filter_types=["payment.succeeded"],
            metadata={"foo": "string"},
            rate_limit=0,
            url="url",
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: DodoPayments) -> None:
        response = client.webhooks.with_raw_response.update(
            webhook_id="whk_YdWqVEGKmSYKbsIyDxEab",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: DodoPayments) -> None:
        with client.webhooks.with_streaming_response.update(
            webhook_id="whk_YdWqVEGKmSYKbsIyDxEab",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert_matches_type(WebhookDetails, webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            client.webhooks.with_raw_response.update(
                webhook_id="",
            )

    @parametrize
    def test_method_list(self, client: DodoPayments) -> None:
        webhook = client.webhooks.list()
        assert_matches_type(SyncCursorPagePagination[WebhookDetails], webhook, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: DodoPayments) -> None:
        webhook = client.webhooks.list(
            iterator="iterator",
            limit=0,
        )
        assert_matches_type(SyncCursorPagePagination[WebhookDetails], webhook, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: DodoPayments) -> None:
        response = client.webhooks.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert_matches_type(SyncCursorPagePagination[WebhookDetails], webhook, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: DodoPayments) -> None:
        with client.webhooks.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert_matches_type(SyncCursorPagePagination[WebhookDetails], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: DodoPayments) -> None:
        webhook = client.webhooks.delete(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )
        assert webhook is None

    @parametrize
    def test_raw_response_delete(self, client: DodoPayments) -> None:
        response = client.webhooks.with_raw_response.delete(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert webhook is None

    @parametrize
    def test_streaming_response_delete(self, client: DodoPayments) -> None:
        with client.webhooks.with_streaming_response.delete(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert webhook is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            client.webhooks.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_retrieve_secret(self, client: DodoPayments) -> None:
        webhook = client.webhooks.retrieve_secret(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )
        assert_matches_type(WebhookRetrieveSecretResponse, webhook, path=["response"])

    @parametrize
    def test_raw_response_retrieve_secret(self, client: DodoPayments) -> None:
        response = client.webhooks.with_raw_response.retrieve_secret(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert_matches_type(WebhookRetrieveSecretResponse, webhook, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_secret(self, client: DodoPayments) -> None:
        with client.webhooks.with_streaming_response.retrieve_secret(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert_matches_type(WebhookRetrieveSecretResponse, webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_secret(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            client.webhooks.with_raw_response.retrieve_secret(
                "",
            )

    def test_method_unsafe_unwrap_unknown_event(self, client: DodoPayments) -> None:
        payload = {
            "type": "brand.new_event",
            "business_id": "bus_1",
            "timestamp": "2026-01-02T03:04:05Z",
            "data": {"id": "1"},
        }
        event = cast(Any, client.webhooks.unsafe_unwrap(json.dumps(payload)))
        assert type(event) is UnknownWebhookEvent
        assert event.type == "brand.new_event"
        assert event.business_id == "bus_1"
        assert event.timestamp == datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc)
        assert event.data == {"id": "1"}
        assert event.to_dict() == {**payload, "timestamp": event.timestamp}

        for name in ["type", "business_id", "timestamp"]:
            partial = {key: value for key, value in payload.items() if key != name}
            event = cast(Any, client.webhooks.unsafe_unwrap(json.dumps(partial)))
            assert type(event) is UnknownWebhookEvent
            assert getattr(event, name) is None
            assert event.data == {"id": "1"}

        # an event of a known type keeps its class, also with data that does not match
        payload = {
            **json.loads(
                """{"business_id":"business_id","data":{"abandoned_at":"2019-12-27T18:11:19.117Z","abandonment_reason":"payment_failed","brand_id":"brand_id","customer_id":"customer_id","payment_id":"payment_id","status":"abandoned","recovered_payment_id":"recovered_payment_id"},"timestamp":"2019-12-27T18:11:19.117Z","type":"abandoned_checkout.detected"}"""
            ),
            "data": "other",
        }
        event = cast(Any, client.webhooks.unsafe_unwrap(json.dumps(payload)))
        assert type(event) is not UnknownWebhookEvent
        assert event.type == payload["type"]

    @pytest.mark.parametrize(
        "client_opt,method_opt",
        [
            ("whsec_c2VjcmV0Cg==", None),
            ("wrong", b"secret\n"),
            ("wrong", "whsec_c2VjcmV0Cg=="),
            (None, b"secret\n"),
            (None, "whsec_c2VjcmV0Cg=="),
        ],
    )
    def test_method_unwrap(self, client: DodoPayments, client_opt: str | None, method_opt: str | bytes | None) -> None:
        hook = standardwebhooks.Webhook(b"secret\n")

        client = client.with_options(webhook_key=client_opt)

        data = """{"business_id":"business_id","data":{"abandoned_at":"2019-12-27T18:11:19.117Z","abandonment_reason":"payment_failed","brand_id":"brand_id","customer_id":"customer_id","payment_id":"payment_id","status":"abandoned","recovered_payment_id":"recovered_payment_id"},"timestamp":"2019-12-27T18:11:19.117Z","type":"abandoned_checkout.detected"}"""
        msg_id = "1"
        timestamp = datetime.now(tz=timezone.utc)
        sig = hook.sign(msg_id=msg_id, timestamp=timestamp, data=data)
        headers = {
            "webhook-id": msg_id,
            "webhook-timestamp": str(int(timestamp.timestamp())),
            "webhook-signature": sig,
        }

        try:
            _ = client.webhooks.unwrap(data, headers=headers, key=method_opt)
        except standardwebhooks.WebhookVerificationError as e:
            raise AssertionError("Failed to unwrap valid webhook") from e

        bad_headers = [
            {**headers, "webhook-signature": hook.sign(msg_id=msg_id, timestamp=timestamp, data="xxx")},
            {**headers, "webhook-id": "bad"},
            {**headers, "webhook-timestamp": "0"},
        ]
        for bad_header in bad_headers:
            with pytest.raises(standardwebhooks.WebhookVerificationError):
                _ = client.webhooks.unwrap(data, headers=bad_header, key=method_opt)

    def test_method_unwrap_errors(self, client: DodoPayments) -> None:
        headers = {
            "webhook-id": "1",
            "webhook-timestamp": str(int(datetime.now(tz=timezone.utc).timestamp())),
            "webhook-signature": "v1,d3Jvbmc=",
        }
        # The key has no base64 padding: standardwebhooks accepts that.
        for bad_headers in [
            headers,
            {},
            {**headers, "webhook-signature": "invalid"},
            {**headers, "webhook-timestamp": "0"},
        ]:
            for error in [APIWebhookValidationError, DodoPaymentsError, standardwebhooks.WebhookVerificationError]:
                with pytest.raises(error):
                    client.webhooks.unwrap("{}", headers=bad_headers, key="whsec_c2VjcmV0Cg")

        for bad_key in ["", b"", "whsec_", "whsec_ ", "\n", "whsec_a", None]:
            for key_error in [DodoPaymentsError, ValueError]:
                with pytest.raises(key_error, match="key"):
                    client.webhooks.unwrap("{}", headers=headers, key=bad_key)

    @pytest.mark.parametrize("case", webhook_vectors.CASES, ids=[case["name"] for case in webhook_vectors.CASES])
    def test_method_unwrap_vectors(self, client: DodoPayments, case: Dict[str, Any]) -> None:
        payload, headers = webhook_vectors.sign(case)
        if not case["valid"]:
            with pytest.raises(APIWebhookValidationError):
                client.webhooks.unwrap(payload, headers=headers, key=webhook_vectors.KEY)
            return

        event = client.webhooks.unwrap(payload, headers=headers, key=webhook_vectors.KEY)
        assert event.to_dict(mode="json")["type"] == json.loads(payload)["type"]
        assert isinstance(event, UnknownWebhookEvent) is not case.get("known_event", True)

    def test_method_unwrap_header_types(self, client: DodoPayments) -> None:
        payload, lines = webhook_vectors.sign(webhook_vectors.CASES[0])
        for headers in [dict(lines), httpx.Headers(dict(lines)), {name: [value] for name, value in lines.items()}]:
            client.webhooks.unwrap(payload, headers=cast(Any, headers), key=webhook_vectors.KEY)

        # a header that the request does not have
        with pytest.raises(APIWebhookValidationError):
            client.webhooks.unwrap(
                payload, headers=cast(Any, {**dict(lines), "webhook-signature": None}), key=webhook_vectors.KEY
            )

    def test_method_unwrap_long_signature_header(self, client: DodoPayments) -> None:
        payload, lines = webhook_vectors.sign(webhook_vectors.CASES[0])
        headers = {**dict(lines), "webhook-signature": "v" * 200_000 + " " + lines["webhook-signature"]}
        start = time.thread_time()
        client.webhooks.unwrap(payload, headers=headers, key=webhook_vectors.KEY)
        # Linear time takes a few milliseconds.
        assert time.thread_time() - start < 5


class TestAsyncWebhooks:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncDodoPayments) -> None:
        webhook = await async_client.webhooks.create(
            url="url",
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        webhook = await async_client.webhooks.create(
            url="url",
            description="description",
            disabled=True,
            filter_types=["payment.succeeded"],
            headers={"foo": "string"},
            api_idempotency_key="idempotency_key",
            metadata={"foo": "string"},
            rate_limit=0,
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.webhooks.with_raw_response.create(
            url="url",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.webhooks.with_streaming_response.create(
            url="url",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert_matches_type(WebhookDetails, webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncDodoPayments) -> None:
        webhook = await async_client.webhooks.retrieve(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.webhooks.with_raw_response.retrieve(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.webhooks.with_streaming_response.retrieve(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert_matches_type(WebhookDetails, webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            await async_client.webhooks.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncDodoPayments) -> None:
        webhook = await async_client.webhooks.update(
            webhook_id="whk_YdWqVEGKmSYKbsIyDxEab",
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        webhook = await async_client.webhooks.update(
            webhook_id="whk_YdWqVEGKmSYKbsIyDxEab",
            description="description",
            disabled=True,
            filter_types=["payment.succeeded"],
            metadata={"foo": "string"},
            rate_limit=0,
            url="url",
        )
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.webhooks.with_raw_response.update(
            webhook_id="whk_YdWqVEGKmSYKbsIyDxEab",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert_matches_type(WebhookDetails, webhook, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.webhooks.with_streaming_response.update(
            webhook_id="whk_YdWqVEGKmSYKbsIyDxEab",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert_matches_type(WebhookDetails, webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            await async_client.webhooks.with_raw_response.update(
                webhook_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncDodoPayments) -> None:
        webhook = await async_client.webhooks.list()
        assert_matches_type(AsyncCursorPagePagination[WebhookDetails], webhook, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        webhook = await async_client.webhooks.list(
            iterator="iterator",
            limit=0,
        )
        assert_matches_type(AsyncCursorPagePagination[WebhookDetails], webhook, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.webhooks.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert_matches_type(AsyncCursorPagePagination[WebhookDetails], webhook, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.webhooks.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert_matches_type(AsyncCursorPagePagination[WebhookDetails], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncDodoPayments) -> None:
        webhook = await async_client.webhooks.delete(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )
        assert webhook is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.webhooks.with_raw_response.delete(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert webhook is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.webhooks.with_streaming_response.delete(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert webhook is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            await async_client.webhooks.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_retrieve_secret(self, async_client: AsyncDodoPayments) -> None:
        webhook = await async_client.webhooks.retrieve_secret(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )
        assert_matches_type(WebhookRetrieveSecretResponse, webhook, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_secret(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.webhooks.with_raw_response.retrieve_secret(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert_matches_type(WebhookRetrieveSecretResponse, webhook, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_secret(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.webhooks.with_streaming_response.retrieve_secret(
            "whk_YdWqVEGKmSYKbsIyDxEab",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert_matches_type(WebhookRetrieveSecretResponse, webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_secret(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            await async_client.webhooks.with_raw_response.retrieve_secret(
                "",
            )

    def test_method_unsafe_unwrap_unknown_event(self, async_client: DodoPayments) -> None:
        payload = {
            "type": "brand.new_event",
            "business_id": "bus_1",
            "timestamp": "2026-01-02T03:04:05Z",
            "data": {"id": "1"},
        }
        event = cast(Any, async_client.webhooks.unsafe_unwrap(json.dumps(payload)))
        assert type(event) is UnknownWebhookEvent
        assert event.type == "brand.new_event"
        assert event.business_id == "bus_1"
        assert event.timestamp == datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc)
        assert event.data == {"id": "1"}
        assert event.to_dict() == {**payload, "timestamp": event.timestamp}

        for name in ["type", "business_id", "timestamp"]:
            partial = {key: value for key, value in payload.items() if key != name}
            event = cast(Any, async_client.webhooks.unsafe_unwrap(json.dumps(partial)))
            assert type(event) is UnknownWebhookEvent
            assert getattr(event, name) is None
            assert event.data == {"id": "1"}

        # an event of a known type keeps its class, also with data that does not match
        payload = {
            **json.loads(
                """{"business_id":"business_id","data":{"abandoned_at":"2019-12-27T18:11:19.117Z","abandonment_reason":"payment_failed","brand_id":"brand_id","customer_id":"customer_id","payment_id":"payment_id","status":"abandoned","recovered_payment_id":"recovered_payment_id"},"timestamp":"2019-12-27T18:11:19.117Z","type":"abandoned_checkout.detected"}"""
            ),
            "data": "other",
        }
        event = cast(Any, async_client.webhooks.unsafe_unwrap(json.dumps(payload)))
        assert type(event) is not UnknownWebhookEvent
        assert event.type == payload["type"]

    @pytest.mark.parametrize(
        "client_opt,method_opt",
        [
            ("whsec_c2VjcmV0Cg==", None),
            ("wrong", b"secret\n"),
            ("wrong", "whsec_c2VjcmV0Cg=="),
            (None, b"secret\n"),
            (None, "whsec_c2VjcmV0Cg=="),
        ],
    )
    def test_method_unwrap(
        self, async_client: DodoPayments, client_opt: str | None, method_opt: str | bytes | None
    ) -> None:
        hook = standardwebhooks.Webhook(b"secret\n")

        async_client = async_client.with_options(webhook_key=client_opt)

        data = """{"business_id":"business_id","data":{"abandoned_at":"2019-12-27T18:11:19.117Z","abandonment_reason":"payment_failed","brand_id":"brand_id","customer_id":"customer_id","payment_id":"payment_id","status":"abandoned","recovered_payment_id":"recovered_payment_id"},"timestamp":"2019-12-27T18:11:19.117Z","type":"abandoned_checkout.detected"}"""
        msg_id = "1"
        timestamp = datetime.now(tz=timezone.utc)
        sig = hook.sign(msg_id=msg_id, timestamp=timestamp, data=data)
        headers = {
            "webhook-id": msg_id,
            "webhook-timestamp": str(int(timestamp.timestamp())),
            "webhook-signature": sig,
        }

        try:
            _ = async_client.webhooks.unwrap(data, headers=headers, key=method_opt)
        except standardwebhooks.WebhookVerificationError as e:
            raise AssertionError("Failed to unwrap valid webhook") from e

        bad_headers = [
            {**headers, "webhook-signature": hook.sign(msg_id=msg_id, timestamp=timestamp, data="xxx")},
            {**headers, "webhook-id": "bad"},
            {**headers, "webhook-timestamp": "0"},
        ]
        for bad_header in bad_headers:
            with pytest.raises(standardwebhooks.WebhookVerificationError):
                _ = async_client.webhooks.unwrap(data, headers=bad_header, key=method_opt)

    def test_method_unwrap_errors(self, async_client: DodoPayments) -> None:
        headers = {
            "webhook-id": "1",
            "webhook-timestamp": str(int(datetime.now(tz=timezone.utc).timestamp())),
            "webhook-signature": "v1,d3Jvbmc=",
        }
        # The key has no base64 padding: standardwebhooks accepts that.
        for bad_headers in [
            headers,
            {},
            {**headers, "webhook-signature": "invalid"},
            {**headers, "webhook-timestamp": "0"},
        ]:
            for error in [APIWebhookValidationError, DodoPaymentsError, standardwebhooks.WebhookVerificationError]:
                with pytest.raises(error):
                    async_client.webhooks.unwrap("{}", headers=bad_headers, key="whsec_c2VjcmV0Cg")

        for bad_key in ["", b"", "whsec_", "whsec_ ", "\n", "whsec_a", None]:
            for key_error in [DodoPaymentsError, ValueError]:
                with pytest.raises(key_error, match="key"):
                    async_client.webhooks.unwrap("{}", headers=headers, key=bad_key)

    @pytest.mark.parametrize("case", webhook_vectors.CASES, ids=[case["name"] for case in webhook_vectors.CASES])
    def test_method_unwrap_vectors(self, async_client: DodoPayments, case: Dict[str, Any]) -> None:
        payload, headers = webhook_vectors.sign(case)
        if not case["valid"]:
            with pytest.raises(APIWebhookValidationError):
                async_client.webhooks.unwrap(payload, headers=headers, key=webhook_vectors.KEY)
            return

        event = async_client.webhooks.unwrap(payload, headers=headers, key=webhook_vectors.KEY)
        assert event.to_dict(mode="json")["type"] == json.loads(payload)["type"]
        assert isinstance(event, UnknownWebhookEvent) is not case.get("known_event", True)

    def test_method_unwrap_header_types(self, async_client: DodoPayments) -> None:
        payload, lines = webhook_vectors.sign(webhook_vectors.CASES[0])
        for headers in [dict(lines), httpx.Headers(dict(lines)), {name: [value] for name, value in lines.items()}]:
            async_client.webhooks.unwrap(payload, headers=cast(Any, headers), key=webhook_vectors.KEY)

        # a header that the request does not have
        with pytest.raises(APIWebhookValidationError):
            async_client.webhooks.unwrap(
                payload, headers=cast(Any, {**dict(lines), "webhook-signature": None}), key=webhook_vectors.KEY
            )

    def test_method_unwrap_long_signature_header(self, async_client: DodoPayments) -> None:
        payload, lines = webhook_vectors.sign(webhook_vectors.CASES[0])
        headers = {**dict(lines), "webhook-signature": "v" * 200_000 + " " + lines["webhook-signature"]}
        start = time.thread_time()
        async_client.webhooks.unwrap(payload, headers=headers, key=webhook_vectors.KEY)
        # Linear time takes a few milliseconds.
        assert time.thread_time() - start < 5
