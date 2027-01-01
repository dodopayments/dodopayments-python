import os
import logging
from typing_extensions import override

import httpx

logger: logging.Logger = logging.getLogger("dodopayments")
httpx_logger: logging.Logger = logging.getLogger("httpx")

# httpx itself hides the authorization headers
SENSITIVE_HEADERS = ("location", "set-cookie")


def _redact(arg: object) -> object:
    if isinstance(arg, httpx.URL):
        return arg.copy_with(userinfo=b"", query=None, fragment=None)
    if isinstance(arg, httpx.Headers):
        headers = arg.copy()
        for name in SENSITIVE_HEADERS:
            if name in headers:
                headers[name] = "[secure]"
        return headers
    return arg


class SensitiveDataFilter(logging.Filter):
    """Log a URL without its query and headers without cookies, as they can hold personal data or a token."""

    @override
    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.args, tuple):
            record.args = tuple(_redact(arg) for arg in record.args)
        return True


def _basic_config() -> None:
    # e.g. [2023-10-05 14:12:26 - dodopayments._base_client:818 - DEBUG] HTTP Request: POST http://127.0.0.1:4010/foo/bar "200 OK"
    logging.basicConfig(
        format="[%(asctime)s - %(name)s:%(lineno)d - %(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def setup_logging() -> None:
    env = os.environ.get("DODO_PAYMENTS_LOG")
    if env in ("debug", "info"):
        # httpx logs the URL of each request, before version 0.24 with the logger of its module
        for name in ("httpx", "httpx._client"):
            logging.getLogger(name).addFilter(SensitiveDataFilter())

    if env == "debug":
        _basic_config()
        logger.setLevel(logging.DEBUG)
        httpx_logger.setLevel(logging.DEBUG)
    elif env == "info":
        _basic_config()
        logger.setLevel(logging.INFO)
        httpx_logger.setLevel(logging.INFO)
