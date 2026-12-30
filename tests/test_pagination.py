from __future__ import annotations

import httpx
import pytest

from dodopayments import DodoPayments, AsyncDodoPayments


def payment_pages(requested: list[int]) -> httpx.MockTransport:
    def respond(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/payments"
        assert request.url.params["page_size"] == "1"
        page = int(request.url.params.get("page_number", "0"))
        requested.append(page)
        assert len(requested) <= 4
        if page >= 3:
            return httpx.Response(200, json={"items": []})

        payment: dict[str, object] = {
            "payment_id": f"pay_{page}",
            "brand_id": "brand_test",
            "billing_country": "US",
            "created_at": "2026-01-01T00:00:00Z",
            "currency": "USD",
            "customer": {"customer_id": "cust_test", "email": "test@example.com", "name": "Test"},
            "digital_products_delivered": False,
            "has_license_key": False,
            "includes_usage": False,
            "is_multi_subscription": False,
            "metadata": {},
            "payment_provider": "dodo",
            "retry_attempt": 0,
            "service_periods": [],
            "subscription_ids": [],
            "total_amount": 100,
        }
        return httpx.Response(200, json={"items": [payment]})

    return httpx.MockTransport(respond)


@pytest.mark.parametrize("start", [None, 0, 1])
def test_payment_pagination(start: int | None) -> None:
    requested: list[int] = []
    with DodoPayments(
        bearer_token="test",
        base_url="https://test.invalid",
        http_client=httpx.Client(transport=payment_pages(requested)),
        _strict_response_validation=True,
    ) as client:
        payments = client.payments
        page = payments.list(page_size=1) if start is None else payments.list(page_number=start, page_size=1)
        assert [p.payment_id for p in page] == [f"pay_{n}" for n in range(start or 0, 3)]
    assert requested == list(range(start or 0, 4))


@pytest.mark.parametrize("start", [None, 0, 1])
async def test_async_payment_pagination(start: int | None) -> None:
    requested: list[int] = []
    async with AsyncDodoPayments(
        bearer_token="test",
        base_url="https://test.invalid",
        http_client=httpx.AsyncClient(transport=payment_pages(requested)),
        _strict_response_validation=True,
    ) as client:
        payments = client.payments
        page = payments.list(page_size=1) if start is None else payments.list(page_number=start, page_size=1)
        assert [p.payment_id async for p in page] == [f"pay_{n}" for n in range(start or 0, 3)]
    assert requested == list(range(start or 0, 4))
