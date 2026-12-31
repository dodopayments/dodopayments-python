# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .currency import Currency
from .upsell_pay_mode import UpsellPayMode
from .upsell_step_outcome import UpsellStepOutcome

__all__ = ["UpsellJourneyStep"]


class UpsellJourneyStep(BaseModel):
    created_at: datetime

    currency: Currency
    """The currency of the first payment."""

    offer_id: str

    outcome: UpsellStepOutcome
    """The state of one offer in a journey."""

    payment_ids: List[str]
    """Each payment of the offer, also a failed one. The oldest comes first."""

    seq: int
    """The position of the offer in the journey. The first offer has `1`."""

    updated_at: datetime

    pay_mode: Optional[UpsellPayMode] = None
    """`null` for an offer that the customer did not see."""

    quote_total: Optional[int] = None
    """The price that the customer saw, with tax, in the smallest unit of `currency`."""
