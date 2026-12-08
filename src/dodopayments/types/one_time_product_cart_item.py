# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel
from .attach_addon import AttachAddon

__all__ = ["OneTimeProductCartItem"]


class OneTimeProductCartItem(BaseModel):
    product_id: str

    quantity: int

    addons: Optional[List[AttachAddon]] = None
    """The add-ons of this product line. The payment charges each add-on one time."""

    amount: Optional[int] = None
    """Amount the customer pays if pay_what_you_want is enabled.

    If disabled then amount will be ignored Represented in the lowest denomination
    of the currency (e.g., cents for USD). For example, to charge $1.00, pass `100`.
    """
