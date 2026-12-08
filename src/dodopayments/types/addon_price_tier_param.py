# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["AddonPriceTierParam"]


class AddonPriceTierParam(TypedDict, total=False):
    """One tier of a Volume or Graduated add-on."""

    min: Required[int]
    """The first quantity of the tier. The first tier starts at 1."""

    unit_price: Required[int]
    """The price of one unit in this tier, in the lowest unit of the add-on currency.

    It must be 0 or more.
    """

    max: Optional[int]
    """The last quantity of the tier.

    Only the last tier has null, and it must have null.
    """
