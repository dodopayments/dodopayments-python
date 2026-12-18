# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["GrantListAllParams"]


class GrantListAllParams(TypedDict, total=False):
    external_license_id: str
    """Filter by the ID of the license key on the platform that you used before Dodo.

    The ID is unique in your business, thus the list has zero or one grant.
    """

    page_number: int
    """Page number (default 0)"""

    page_size: int
    """Page size (default 10, max 100)"""
