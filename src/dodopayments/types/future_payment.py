# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import date

from .._models import BaseModel

__all__ = ["FuturePayment"]


class FuturePayment(BaseModel):
    """One block of renewals at the same amount.

    A new block starts each time a code ends.
    """

    amount: int
    """The amount of each renewal, including tax, in the response currency.

    A block after a code ends is an estimate: that renewal can round the price
    again, for example to a charm price.
    """

    starts_at: date
    """The date of the first renewal of the block."""

    tax: int
    """The tax in `amount`. It is an estimate when `amount` is an estimate."""

    cycles: Optional[int] = None
    """The number of renewals at this amount. `None` has no end."""
