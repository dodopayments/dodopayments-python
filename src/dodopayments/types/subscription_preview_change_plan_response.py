# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel
from .currency import Currency
from .subscription import Subscription
from .tax_category import TaxCategory
from .future_payment import FuturePayment
from .price_breakdown import PriceBreakdown
from .addon_pricing_model import AddonPricingModel

__all__ = [
    "SubscriptionPreviewChangePlanResponse",
    "ImmediateCharge",
    "ImmediateChargeLineItem",
    "ImmediateChargeLineItemSubscription",
    "ImmediateChargeLineItemAddon",
    "ImmediateChargeLineItemMeter",
    "ImmediateChargeSummary",
]


class ImmediateChargeLineItemSubscription(BaseModel):
    id: str

    currency: Currency

    product_id: str

    proration_factor: float

    quantity: int

    tax_inclusive: bool

    type: Literal["subscription"]

    unit_price: int

    description: Optional[str] = None

    name: Optional[str] = None

    tax: Optional[int] = None

    tax_rate: Optional[float] = None


class ImmediateChargeLineItemAddon(BaseModel):
    id: str

    currency: Currency

    name: str

    pricing_model: AddonPricingModel
    """The pricing model of the addon line."""

    proration_factor: float

    quantity: int

    tax_category: TaxCategory
    """
    Represents the different categories of taxation applicable to various products
    and services.
    """

    tax_inclusive: bool

    tax_rate: float

    type: Literal["addon"]

    unit_price: int

    description: Optional[str] = None

    line_total: Optional[int] = None
    """The amount of the line in `currency` minor units, before `proration_factor`.

    Like `unit_price`, it includes the tax when `tax_inclusive` is true. `tax` holds
    the tax of the line. `unit_price` is rounded, so `unit_price` times `quantity`
    can differ from this value.
    """

    price_breakdown: Optional[PriceBreakdown] = None
    """The tiers that set the line price, in the addon currency.

    Absent for a flat addon. `unit_price` of a graduated addon is an average.
    """

    tax: Optional[int] = None


class ImmediateChargeLineItemMeter(BaseModel):
    id: str

    chargeable_units: str

    currency: Currency

    free_threshold: int

    name: str

    price_per_unit: str

    subtotal: int

    tax_inclusive: bool

    tax_rate: float

    type: Literal["meter"]

    units_consumed: str

    description: Optional[str] = None

    tax: Optional[int] = None


ImmediateChargeLineItem: TypeAlias = Annotated[
    Union[ImmediateChargeLineItemSubscription, ImmediateChargeLineItemAddon, ImmediateChargeLineItemMeter],
    PropertyInfo(discriminator="type"),
]


class ImmediateChargeSummary(BaseModel):
    currency: Currency

    customer_credits: int
    """Net credit movement in the smallest unit of `customer_credits_currency` (e.g.

    cents). Read `customer_credits_currency` for the currency. It can differ from
    `currency`. **Negative** – credits were deducted from the customer's balance to
    offset the charge (typical on upgrades). **Positive** – credits were added to
    the customer's balance, either from a downgrade proration refund or from
    topping-up the wallet to meet a gateway minimum-charge threshold. **Zero** – no
    credit movement occurred.
    """

    customer_credits_currency: Currency
    """
    This field gives the currency of `customer_credits`. The credit wallet uses the
    subscription currency.
    """

    settlement_amount: int

    settlement_currency: Currency

    total_amount: int

    settlement_tax: Optional[int] = None

    tax: Optional[int] = None


class ImmediateCharge(BaseModel):
    effective_at: datetime
    """When the plan change will be effective"""

    line_items: List[ImmediateChargeLineItem]

    summary: ImmediateChargeSummary


class SubscriptionPreviewChangePlanResponse(BaseModel):
    immediate_charge: ImmediateCharge

    new_plan: Subscription
    """Response struct representing subscription details"""

    future_payments: Optional[List[FuturePayment]] = None
    """The renewals of the new plan, one item each time a code ends.

    Absent when the add-on discounts are off.
    """
