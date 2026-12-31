# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["UpsellReportRevenue"]


class UpsellReportRevenue(BaseModel):
    """The succeeded payments of an offer in one currency.

    A refund does not decrease the amount.
    """

    amount: int
    """In the smallest unit of the currency."""

    currency: str

    payments: int
