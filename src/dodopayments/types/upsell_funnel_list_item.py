# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .upsell_funnel_status import UpsellFunnelStatus
from .upsell_trigger_summary import UpsellTriggerSummary

__all__ = ["UpsellFunnelListItem"]


class UpsellFunnelListItem(BaseModel):
    """
    `triggers` and `offer_count` come from the live version, or from the draft of a funnel that is
    not live.
    """

    id: str

    created_at: datetime

    has_draft: bool
    """For a live funnel, `true` means that it has changes to publish.

    Always `true` for a funnel that is not live.
    """

    name: str

    offer_count: int

    status: UpsellFunnelStatus
    """The status of an upsell funnel. Only a live funnel shows offers."""

    triggers: List[UpsellTriggerSummary]

    updated_at: datetime

    live_version_id: Optional[str] = None
