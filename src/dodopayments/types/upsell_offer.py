# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel
from .upsell_offer_kind import UpsellOfferKind
from .upsell_offer_addon import UpsellOfferAddon
from .upsell_offer_condition import UpsellOfferCondition

__all__ = ["UpsellOffer"]


class UpsellOffer(BaseModel):
    """An offer of a version. A client can send the IDs back as the keys of a draft."""

    id: str
    """The ID of the offer. Each save of the draft gives new IDs."""

    addons: List[UpsellOfferAddon]

    kind: UpsellOfferKind
    """`purchase` sells one more product.

    `upgrade` replaces the subscription of the first payment.
    """

    product_id: str

    accepted: Optional[str] = None
    """The ID of the next offer after an accept."""

    condition: Optional[UpsellOfferCondition] = None
    """A customer who does not match the condition skips the offer."""

    declined: Optional[str] = None
    """The ID of the next offer after a decline, a skip or a timeout."""

    discount_id: Optional[str] = None

    headline: Optional[str] = None

    timer_seconds: Optional[int] = None
    """`null` means that the offer has no timer."""
