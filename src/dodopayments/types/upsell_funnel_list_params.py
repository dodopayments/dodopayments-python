# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from .upsell_funnel_status import UpsellFunnelStatus

__all__ = ["UpsellFunnelListParams"]


class UpsellFunnelListParams(TypedDict, total=False):
    page_number: int
    """The default is 0, the first page."""

    page_size: int
    """1 to 100. The default is 10."""

    status: UpsellFunnelStatus
    """With no status, the list has the funnels of each status."""
