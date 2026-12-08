# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["CheckoutAddonParam"]


class CheckoutAddonParam(TypedDict, total=False):
    """One add-on of a checkout session line."""

    addon_id: Required[str]

    quantity: Required[int]
    """Number of units of this addon."""

    max_quantity: Optional[int]
    """
    The maximum quantity of this add-on for this session, for one unit of the
    product. It replaces the add-on maximum. Omit it to keep the add-on maximum.
    """

    min_quantity: Optional[int]
    """
    The minimum quantity of this add-on for this session, for one unit of the
    product. It replaces the add-on minimum. Omit it to keep the add-on minimum.
    """
