# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["AddonPriceTier"]


class AddonPriceTier(BaseModel):
    """One tier of a Volume or Graduated add-on."""

    min: int
    """The first quantity of the tier. The first tier starts at 1."""

    unit_price: int
    """The price of one unit in this tier, in the lowest unit of the add-on currency.

    It must be 0 or more.
    """

    max: Optional[int] = None
    """The last quantity of the tier.

    Only the last tier has null, and it must have null.
    """
