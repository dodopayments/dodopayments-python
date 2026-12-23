# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from .product import Product
from .._models import BaseModel

__all__ = ["ProductUpdatedWebhookEvent", "Data"]


class Data(Product):
    """A product, with `is_archived`. An archived product still loads."""

    is_archived: bool
    """`true` when the merchant archived the product."""


class ProductUpdatedWebhookEvent(BaseModel):
    business_id: str
    """The business identifier"""

    data: Data
    """A product, with `is_archived`. An archived product still loads."""

    timestamp: datetime
    """The timestamp of when the event occurred"""

    type: Literal["product.updated"]
    """The event type"""
