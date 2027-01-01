from __future__ import annotations

import logging

import httpx
import pytest

from dodopayments._utils._logs import setup_logging


def test_httpx_log_has_no_query(caplog: pytest.LogCaptureFixture, monkeypatch: pytest.MonkeyPatch) -> None:
    # caplog restores the levels that setup_logging() changes
    caplog.set_level(logging.NOTSET, logger="dodopayments")
    caplog.set_level(logging.NOTSET, logger="httpx")
    monkeypatch.setenv("DODO_PAYMENTS_LOG", "debug")
    setup_logging()

    with httpx.Client(transport=httpx.MockTransport(lambda _: httpx.Response(200))) as client:
        client.get("https://example.com/foo", params={"email": "secret"})

    assert "HTTP Request: GET https://example.com/foo " in caplog.text
    assert "secret" not in caplog.text
