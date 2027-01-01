# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["AuditLogListParams"]


class AuditLogListParams(TypedDict, total=False):
    action: SequenceNotStr[str]
    """A maximum of 50 values, each with a maximum of 256 characters."""

    actor_type: List[
        Literal["merchant_user", "api_key", "oauth_client", "customer", "dodo_team", "system", "connected_account"]
    ]
    """A maximum of 50 values."""

    actor_user_id: SequenceNotStr[str]
    """A maximum of 50 values, each with a maximum of 256 characters."""

    category: SequenceNotStr[str]
    """A maximum of 50 values, each with a maximum of 256 characters."""

    created_at_gte: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Only the entries at this time or later, in UTC.

    The default is 30 days before `created_at_lte`.
    """

    created_at_lte: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Only the entries at this time or before, in UTC.

    The default is the current time.
    """

    credential_id: SequenceNotStr[str]
    """A maximum of 50 values, each with a maximum of 256 characters."""

    cursor: str
    """The `next_cursor` value of the page before."""

    customer_email: str
    """Only the entries of the customer with this email. A maximum of 256 characters."""

    http_method: SequenceNotStr[str]
    """For example `POST`.

    A maximum of 50 values, each with a maximum of 256 characters.
    """

    ip_address: str
    """A maximum of 256 characters."""

    page_size: int
    """From 1 to 100. The default is 50."""

    search: str
    """An object ID or a request ID, with a maximum of 256 characters."""

    status: List[Literal["pending", "succeeded", "failed", "interrupted"]]
    """A maximum of 50 values."""

    surface: List[
        Literal[
            "dashboard",
            "api",
            "mcp",
            "sentra",
            "customer_portal",
            "dodo_internal",
            "system",
            "connected_account_portal",
        ]
    ]
    """A maximum of 50 values."""
