# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["PolicyUpdateParams"]


class PolicyUpdateParams(TypedDict, total=False):
    terms_of_service: Required[str]
    """URL of the Terms of Service page. Only http and https URLs are valid."""

    privacy_policy: Optional[str]
    """URL of the Privacy Policy page.

    Only http and https URLs are valid. An empty value is no link.
    """

    refund_policy: Optional[str]
    """URL of the Refund Policy page.

    Only http and https URLs are valid. An empty value is no link.
    """
