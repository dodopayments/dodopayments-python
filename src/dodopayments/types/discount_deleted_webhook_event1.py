# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .discount import Discount

__all__ = ["DiscountDeletedWebhookEvent", "Data"]


class Data(Discount):
    """A discount, with `deleted_at`. A deleted discount still loads."""

    deleted_at: Optional[datetime] = None
    """The time when the merchant deleted the discount. Null for a live discount."""


class DiscountDeletedWebhookEvent(BaseModel):
    business_id: str
    """The business identifier"""

    data: Data
    """A discount, with `deleted_at`. A deleted discount still loads."""

    timestamp: datetime
    """The timestamp of when the event occurred"""

    type: Literal["discount.deleted"]
    """The event type"""
