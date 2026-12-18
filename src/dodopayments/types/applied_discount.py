# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel
from .discount_type import DiscountType

__all__ = ["AppliedDiscount"]


class AppliedDiscount(BaseModel):
    """One code that changed a line, for the quote."""

    amount: int
    """The amount of the code: basis points for `percentage`, subunits for `flat`."""

    amount_saved: int
    """The deduction of this code on this line, in the response currency.

    The quote rounds each deduction alone. After a currency conversion or an
    adaptive fee, the sum can differ from the line discount by the rounding of the
    unit prices.
    """

    code: str

    discount_id: str

    type: DiscountType
    """`percentage` or `flat`."""

    cycles: Optional[int] = None
    """The number of cycles of the code. `None` applies to each renewal."""
