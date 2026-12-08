# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

from .attach_addon_param import AttachAddonParam

__all__ = ["OneTimeProductCartItemParam"]


class OneTimeProductCartItemParam(TypedDict, total=False):
    product_id: Required[str]

    quantity: Required[int]

    addons: Optional[Iterable[AttachAddonParam]]
    """The add-ons of this product line. The payment charges each add-on one time."""

    amount: Optional[int]
    """Amount the customer pays if pay_what_you_want is enabled.

    If disabled then amount will be ignored Represented in the lowest denomination
    of the currency (e.g., cents for USD). For example, to charge $1.00, pass `100`.
    """
