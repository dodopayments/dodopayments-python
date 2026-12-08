# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .metadata import Metadata
from .addon_cart_response_item import AddonCartResponseItem
from .customer_limited_details import CustomerLimitedDetails

__all__ = ["SubscriptionCreateResponse", "OneTimeProductCart"]


class OneTimeProductCart(BaseModel):
    product_id: str

    quantity: int

    addons: Optional[List[AddonCartResponseItem]] = None
    """The add-ons of this product line. Empty when the line has no add-ons."""


class SubscriptionCreateResponse(BaseModel):
    addons: List[AddonCartResponseItem]
    """Addons associated with this subscription"""

    customer: CustomerLimitedDetails
    """Customer details associated with this subscription"""

    metadata: Metadata
    """Additional metadata associated with the subscription"""

    payment_id: str
    """First payment id for the subscription"""

    payment_method_required: bool
    """
    False when the customer can start this subscription with no card. True for every
    other subscription.
    """

    recurring_pre_tax_amount: int
    """
    Tax will be added to the amount and charged to the customer on each billing
    cycle
    """

    subscription_id: str
    """Unique identifier for the subscription"""

    client_secret: Optional[str] = None
    """
    Client secret used to load Dodo checkout SDK NOTE : Dodo checkout SDK will be
    coming soon
    """

    discount_id: Optional[str] = None
    """DEPRECATED: Use discount_ids instead.

    Returns the first discount's ID if present.
    """

    discount_ids: Optional[List[str]] = None
    """All stacked discount IDs applied, in order of application"""

    expires_on: Optional[datetime] = None
    """Expiry timestamp of the payment link"""

    one_time_product_cart: Optional[List[OneTimeProductCart]] = None
    """One time products associated with the purchase of subscription"""

    payment_link: Optional[str] = None
    """URL to checkout page"""

    trial_amount: Optional[int] = None
    """
    Per-unit trial amount after discounts, in the price currency's minor units
    (pre-quantity, pre-tax). Null for a free trial or no trial.
    """
