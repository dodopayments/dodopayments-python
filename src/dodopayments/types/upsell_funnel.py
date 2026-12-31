# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel
from .upsell_funnel_status import UpsellFunnelStatus
from .upsell_funnel_version import UpsellFunnelVersion

__all__ = ["UpsellFunnel"]


class UpsellFunnel(BaseModel):
    """An upsell funnel with its live version and its draft."""

    id: str

    created_at: datetime

    name: str

    status: UpsellFunnelStatus
    """The status of an upsell funnel. Only a live funnel shows offers."""

    updated_at: datetime

    draft: Optional[UpsellFunnelVersion] = None
    """The changes that are not published. `null` when a live funnel has no changes."""

    live_version: Optional[UpsellFunnelVersion] = None
    """The version that customers see. `null` when the funnel is not live."""
