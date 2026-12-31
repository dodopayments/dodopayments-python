# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel
from .upsell_offer_kind import UpsellOfferKind
from .upsell_report_revenue import UpsellReportRevenue
from .upsell_offer_condition import UpsellOfferCondition

__all__ = ["UpsellReportOffer"]


class UpsellReportOffer(BaseModel):
    accepted: int

    declined: int
    """How many customers selected "No thanks"."""

    failed: int

    kind: UpsellOfferKind
    """`purchase` sells one more product.

    `upgrade` replaces the subscription of the first payment.
    """

    offer_id: str

    open: int
    """The offers with no result at this time."""

    product_id: str

    revenue: List[UpsellReportRevenue]
    """One item for each currency."""

    shown: int
    """How many customers saw the offer. It includes each result other than `skipped`."""

    skipped: int

    timed_out: int

    condition: Optional[UpsellOfferCondition] = None
    """A customer who does not match the condition skips the offer."""

    product_name: Optional[str] = None

    take_rate: Optional[float] = None
    """`accepted` divided by `shown`, from 0 to 1.

    `null` when no customer saw the offer.
    """
