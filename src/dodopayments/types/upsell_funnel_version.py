# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .upsell_offer import UpsellOffer
from .upsell_funnel_trigger import UpsellFunnelTrigger

__all__ = ["UpsellFunnelVersion"]


class UpsellFunnelVersion(BaseModel):
    id: str

    offers: List[UpsellOffer]

    triggers: List[UpsellFunnelTrigger]

    version_no: int

    first_offer: Optional[str] = None
    """The ID of the first offer."""

    published_at: Optional[datetime] = None
    """`null` for a draft."""
