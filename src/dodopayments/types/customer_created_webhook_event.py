# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .customer import Customer

__all__ = ["CustomerCreatedWebhookEvent"]


class CustomerCreatedWebhookEvent(BaseModel):
    business_id: str
    """The business identifier"""

    data: Customer

    timestamp: datetime
    """The timestamp of when the event occurred"""

    type: Literal["customer.created"]
    """The event type"""
