# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel
from .currency import Currency
from .addon_pricing_model import AddonPricingModel

__all__ = ["PriceBreakdown", "Tier"]


class Tier(BaseModel):
    """One tier of a [`PriceBreakdown`]."""

    amount: int
    """`quantity` × `unit_price`, before discounts."""

    min: int

    quantity: int
    """The units of the line in this tier.

    It is 0 when the quantity does not reach the tier.
    """

    unit_price: int
    """The price of one unit in this tier, in the lowest unit of the add-on currency."""

    max: Optional[int] = None
    """Null for the last tier."""


class PriceBreakdown(BaseModel):
    """
    The tiers that set the price of a Volume or Graduated line, with the quantity and the
    amount of each tier.
    """

    currency: Currency
    """The currency of the tier prices and amounts: the add-on currency."""

    model: AddonPricingModel
    """The pricing model of the line. It is `volume` or `graduated`."""

    tiers: List[Tier]
    """
    All the tiers of the add-on when the price was calculated, in the order of
    `min`.
    """
