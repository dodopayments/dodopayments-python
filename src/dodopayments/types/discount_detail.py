# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .metadata import Metadata
from .discount_type import DiscountType

__all__ = ["DiscountDetail"]


class DiscountDetail(BaseModel):
    """
    Response struct for a discount with its position in a stack and optional
    cycle-tracking information (for subscriptions).
    """

    amount: int
    """The discount amount in **basis points** (e.g., 540 => 5.4%)."""

    business_id: str
    """The business this discount belongs to"""

    code: str
    """The discount code"""

    created_at: datetime
    """Timestamp when the discount was created"""

    discount_id: str
    """The unique discount ID"""

    metadata: Metadata
    """Additional metadata"""

    position: int
    """Position of this discount in the stack (0-based)"""

    preserve_on_plan_change: bool
    """Whether this discount should be preserved when a subscription changes plans"""

    restricted_to: List[str]
    """The product IDs and the add-on IDs to which this discount is restricted"""

    times_used: int
    """How many times this discount has been used"""

    type: DiscountType
    """The type of discount"""

    cycles_remaining: Optional[int] = None
    """
    Remaining billing cycles for this discount on this subscription (None for
    one-time payments)
    """

    expires_at: Optional[datetime] = None
    """Optional date/time after which discount is expired"""

    name: Optional[str] = None
    """Name for the Discount"""

    subscription_cycles: Optional[int] = None
    """Number of subscription billing cycles this discount is valid for"""

    usage_limit: Optional[int] = None
    """Usage limit for this discount, if any"""
