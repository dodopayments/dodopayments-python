# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .intent_status import IntentStatus

__all__ = ["DiscountRetrieveReservationsResponse", "Item"]


class Item(BaseModel):
    """One open reservation and the first subscription of its payment, if any."""

    created_at: datetime

    customer_id: str

    expires_at: datetime
    """The hold ends at this time if the payment is still open."""

    payment_id: str
    """The payment that holds the use. Cancel it to free the use."""

    payment_status: Optional[IntentStatus] = None
    """The status of the payment. `null` before the provider call."""

    subscription_id: Optional[str] = None
    """The subscription that has this payment as its first payment.

    Cancel the subscription to free the use.
    """


class DiscountRetrieveReservationsResponse(BaseModel):
    """The open holds of a discount code, newest first, a maximum of 100."""

    items: List[Item]
    """Unpaid payments that hold one use of the code each."""
