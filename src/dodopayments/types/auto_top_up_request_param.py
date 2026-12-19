# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["AutoTopUpRequestParam"]


class AutoTopUpRequestParam(TypedDict, total=False):
    """The auto top-up settings of one credit entitlement in a request."""

    enabled: Required[bool]
    """Whether a debit below the threshold starts a refill."""

    credits: Optional[str]
    """The credits of one refill. Null uses the credits of one billing period."""

    max_refills_per_period: Optional[int]
    """The maximum number of refills in one billing period of the subscription."""

    threshold: Optional[str]
    """A refill starts when a debit takes the balance below this value."""
