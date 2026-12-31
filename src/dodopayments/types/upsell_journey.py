# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime

from .._models import BaseModel
from .upsell_journey_step import UpsellJourneyStep
from .upsell_journey_status import UpsellJourneyStatus

__all__ = ["UpsellJourney"]


class UpsellJourney(BaseModel):
    """The journey that one first payment started, for the merchant."""

    id: str

    created_at: datetime

    customer_id: str

    expires_at: datetime
    """The customer gets no offer after this time."""

    first_payment_id: str

    funnel_id: str

    status: UpsellJourneyStatus
    """The state of an upsell journey."""

    steps: List[UpsellJourneyStep]
    """The offers of the journey, in the order that the customer reached them."""

    version_no: int
    """The version of the funnel that the customer saw."""
