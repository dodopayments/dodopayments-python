# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .currency import Currency

__all__ = ["CreditAutoTopUpSucceededWebhookEvent", "Data"]


class Data(BaseModel):
    """
    Webhook payload for credit.auto_top_up.succeeded and credit.auto_top_up.failed events
    """

    brand_id: str
    """Brand id of the subscription"""

    credit_entitlement_id: str

    credit_entitlement_name: str

    customer_id: str

    subscription_id: str

    amount: Optional[int] = None
    """The charged amount in minor units of `currency`."""

    credits: Optional[str] = None
    """The credits of the refill. Null when no charge was written."""

    currency: Optional[Currency] = None

    failure_reason: Optional[str] = None
    """The reason of the processor for a failed charge."""

    invoice_id: Optional[str] = None

    payment_id: Optional[str] = None


class CreditAutoTopUpSucceededWebhookEvent(BaseModel):
    business_id: str
    """The business identifier"""

    data: Data
    """
    Webhook payload for credit.auto_top_up.succeeded and credit.auto_top_up.failed
    events
    """

    timestamp: datetime
    """The timestamp of when the event occurred"""

    type: Literal["credit.auto_top_up.succeeded"]
    """The event type"""
