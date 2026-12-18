# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .time_interval import TimeInterval

__all__ = ["ScheduledPlanChange", "Addon"]


class Addon(BaseModel):
    addon_id: str
    """The addon ID"""

    name: str
    """Name of the addon"""

    quantity: int
    """Quantity of the addon"""


class ScheduledPlanChange(BaseModel):
    id: str
    """The scheduled plan change ID"""

    addons: List[Addon]
    """Addons included in the scheduled change"""

    created_at: datetime
    """When this scheduled change was created"""

    effective_at: datetime
    """When the change will be applied"""

    payment_frequency_count: int
    """
    The number of `payment_frequency_interval` units in one billing period of the
    new plan.
    """

    payment_frequency_interval: TimeInterval
    """The time unit of one billing period of the new plan."""

    product_id: str
    """The product ID the subscription will change to"""

    quantity: int
    """Quantity for the new plan"""

    recurring_pre_tax_amount: int
    """
    The recurring amount of the new plan for one billing period, in the lowest
    denomination of the subscription `currency`. It includes the quantity, the
    addons and the discounts at the time of the schedule. It does not include usage
    charges. When `tax_inclusive` is true, this amount includes the tax. Dodo
    Payments converts the amount again at the exchange rate on `effective_at`. Thus
    the charged amount can be different.
    """

    tax_inclusive: bool
    """True when `recurring_pre_tax_amount` includes the tax."""

    product_description: Optional[str] = None
    """Description of the product being changed to"""

    product_name: Optional[str] = None
    """Name of the product being changed to"""
