# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel
from .currency import Currency

__all__ = ["FeeAmount"]


class FeeAmount(BaseModel):
    """A fee that Dodo takes, net of its reversals."""

    amount: int
    """The fee in the smallest unit of `currency`, for example cents for USD."""

    currency: Currency
    """The currency of the fee."""
