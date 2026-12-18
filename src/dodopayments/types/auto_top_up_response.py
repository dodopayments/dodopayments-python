# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["AutoTopUpResponse"]


class AutoTopUpResponse(BaseModel):
    """The auto top-up settings of one credit entitlement in a response."""

    enabled: bool
    """Whether a debit below the threshold starts a refill."""

    credits: Optional[str] = None
    """The credits of one refill. Null uses the credits of one billing period."""

    max_refills_per_period: Optional[int] = None
    """The maximum number of refills in one billing period of the subscription."""

    threshold: Optional[str] = None
    """A refill starts when a debit takes the balance below this value."""
