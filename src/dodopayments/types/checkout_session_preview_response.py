# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .currency import Currency
from .country_code import CountryCode
from .tax_category import TaxCategory
from .future_payment import FuturePayment
from .price_breakdown import PriceBreakdown
from .applied_discount import AppliedDiscount
from .discount_coverage import DiscountCoverage
from .addon_pricing_model import AddonPricingModel

__all__ = [
    "CheckoutSessionPreviewResponse",
    "CurrentBreakup",
    "ProductCart",
    "ProductCartCreditEntitlement",
    "ProductCartCreditEntitlementOverage",
    "ProductCartMeter",
    "ProductCartAddon",
    "DiscountHold",
    "RecurringBreakup",
    "Subscription",
]


class CurrentBreakup(BaseModel):
    """Breakup of the current payment"""

    discount: int
    """Total discount amount"""

    subtotal: int
    """Subtotal before discount (pre-tax original prices)"""

    total_amount: int
    """Total amount to be charged (final amount after all calculations)"""

    tax: Optional[int] = None
    """Total tax amount"""


class ProductCartCreditEntitlementOverage(BaseModel):
    """Price of each credit used beyond the balance. Null when overage is not billed."""

    currency: Currency

    price_per_unit: str
    """Price of one credit, in the lowest denomination of `currency`"""


class ProductCartCreditEntitlement(BaseModel):
    """
    Minimal credit entitlement info shown at checkout — what credits the customer will receive
    """

    credit_entitlement_id: str
    """ID of the credit entitlement"""

    credit_entitlement_name: str
    """Name of the credit entitlement"""

    credit_entitlement_unit: str
    """Unit label (e.g. "API Calls", "Tokens")"""

    credits_amount: str
    """Number of credits granted"""

    overage: Optional[ProductCartCreditEntitlementOverage] = None
    """Price of each credit used beyond the balance. Null when overage is not billed."""


class ProductCartMeter(BaseModel):
    measurement_unit: str

    name: str

    price_per_unit: str

    credit_entitlement_id: Optional[str] = None
    """The credit entitlement that the usage draws from.

    Null when the meter bills in money.
    """

    description: Optional[str] = None

    free_threshold: Optional[int] = None

    meter_units_per_credit: Optional[str] = None
    """Number of meter units that use one credit"""


class ProductCartAddon(BaseModel):
    addon_id: str

    currency: Currency

    discounted_price: int

    max_quantity_reached: bool
    """
    True when one more unit of this addon puts the cart above the cart value limit
    of the business. False when the limit does not apply to the business.
    """

    name: str

    og_currency: Currency

    og_price: int

    pricing_model: AddonPricingModel
    """The pricing model of the addon."""

    quantity: int

    single_quantity_price: int
    """
    Per-unit price in `currency`, converted and adaptive-priced but pre-tax and
    pre-discount (both depend on quantity and the rest of the cart). Set even when
    `quantity` is 0, so the checkout page can price the addon before the buyer has
    selected any.
    """

    tax_category: TaxCategory
    """
    Represents the different categories of taxation applicable to various products
    and services.
    """

    tax_inclusive: bool

    tax_rate: int

    applied_discounts: Optional[List[AppliedDiscount]] = None
    """
    The codes that reduce this add-on line, with the deduction of each code on the
    line. Absent when the add-on discounts are off.
    """

    billing_starts_at: Optional[datetime] = None
    """
    The trial end, when the add-on bills from the trial end: an At trial end add-on
    of a subscription in a trial. Absent in each other case.
    """

    description: Optional[str] = None

    discount_amount: Optional[int] = None
    """
    Percentage rate (basis points) of the applicable percentage code; null for flat
    codes (their deduction is `og_price - discounted_price`).
    """

    price_breakdown: Optional[PriceBreakdown] = None
    """The tiers that set the line price, in the addon currency.

    Absent for a flat addon.
    """

    tax: Optional[int] = None


class ProductCart(BaseModel):
    credit_entitlements: List[ProductCartCreditEntitlement]
    """Credit entitlements that will be granted upon purchase"""

    currency: Currency
    """the currency in which the calculatiosn were made"""

    discounted_price: int
    """discounted price"""

    is_subscription: bool
    """Whether this is a subscription product (affects tax calculation in breakup)"""

    is_usage_based: bool

    meters: List[ProductCartMeter]

    og_currency: Currency
    """the product currency"""

    og_price: int
    """original price of the product"""

    product_id: str
    """unique id of the product"""

    quantity: int
    """Quanitity"""

    tax_category: TaxCategory
    """tax category"""

    tax_inclusive: bool
    """Whether tax is included in the price"""

    tax_rate: int
    """tax rate"""

    addons: Optional[List[ProductCartAddon]] = None

    applied_discounts: Optional[List[AppliedDiscount]] = None
    """
    The codes that reduce the product line, with the deduction of each code on the
    line. Absent when the add-on discounts are off.
    """

    description: Optional[str] = None

    discount_amount: Optional[int] = None
    """
    Percentage rate (basis points) of the applicable percentage code; null for flat
    codes (their deduction is `og_price - discounted_price`).
    """

    discount_cycle: Optional[int] = None
    """number of cycles the discount will apply"""

    monthly_equivalent: Optional[int] = None
    """
    The monthly equivalent of the yearly unit price after discounts, in minor units
    of `currency`. Only the hosted checkout sets it, when the business shows yearly
    plans as monthly. The value is only for display. The order summary shows the
    amounts that we charge.
    """

    name: Optional[str] = None
    """name of the product"""

    stacked_discount_bps: Optional[int] = None
    """
    The saving of all the applied discount codes together, in basis points of the
    unit price before the codes, rounded down. Null when no code changes the price.
    """

    tax: Optional[int] = None
    """total tax"""


class DiscountHold(BaseModel):
    """A discount code that holds of unpaid payments fill."""

    code: str

    discount_id: str

    times_reserved: int
    """The uses that unpaid payments and open invoices hold now."""

    times_used: int

    usage_limit: int


class RecurringBreakup(BaseModel):
    """Breakup of recurring payments (None for one-time only)"""

    discount: int
    """Total discount amount"""

    subtotal: int
    """Subtotal before discount (pre-tax original prices)"""

    total_amount: int
    """Total recurring amount including tax"""

    tax: Optional[int] = None
    """Total tax on recurring payments"""


class Subscription(BaseModel):
    """The quote of one subscription in a cart of several."""

    amount_due_now: int
    """The amount this subscription charges today, including tax."""

    product_id: str
    """The subscription product."""

    recurring_amount: int
    """The amount of each renewal, including tax."""

    discount_coverage: Optional[List[DiscountCoverage]] = None
    """The lines of this subscription that each code covers.

    Absent when the add-on discounts are off.
    """

    future_payments: Optional[List[FuturePayment]] = None
    """The renewals of this subscription, one item each time a code ends.

    Absent when the add-on discounts are off.
    """

    next_billing_date: Optional[datetime] = None
    """A preview of the first renewal date.

    The date is set when the subscription activates.
    """

    recurring_tax: Optional[int] = None
    """The tax in `recurring_amount`."""

    tax_due_now: Optional[int] = None
    """The tax in `amount_due_now`."""

    trial_period_days: Optional[int] = None
    """The trial duration in days. `None` when the subscription has no trial."""


class CheckoutSessionPreviewResponse(BaseModel):
    """The quote of a session, and the merchant data that only the preview shows."""

    billing_country: CountryCode
    """Billing country"""

    currency: Currency
    """Currency in which the calculations were made"""

    current_breakup: CurrentBreakup
    """Breakup of the current payment"""

    is_byop: bool
    """Whether the payment will be routed through the merchant's own processor (BYOP).

    True when the session's business has a BYOP route configured for the billing
    country; in that case the quoted amounts exclude Dodo-computed tax because the
    merchant is MoR and owns tax.
    """

    payment_method_required: bool
    """
    False when the customer can confirm this session with no card: a one-time cart
    whose total due today is 0, or a subscription cart that passes the card-optional
    gate. True for every other cart.
    """

    product_cart: List[ProductCart]
    """The total product cart"""

    total_price: int
    """Total calculate price of the product cart"""

    discount_coverage: Optional[List[DiscountCoverage]] = None
    """The lines that each code covers. Absent when the add-on discounts are off."""

    discount_holds: Optional[List[DiscountHold]] = None
    """
    The codes that reached `usage_limit` only because unpaid payments hold uses of
    them. A new customer cannot redeem such a code.
    """

    future_payments: Optional[List[FuturePayment]] = None
    """The renewals of the subscription, one item each time a code ends.

    Empty for a cart of more than one subscription: `subscriptions` gives the
    renewals of each one. Absent when the add-on discounts are off.
    """

    next_billing_date: Optional[datetime] = None
    """
    The upcoming billing date for subscriptions, computed relative to now: with a
    trial it is `now + trial_period_days`, otherwise `now + payment frequency`.
    `None` for one-time-only carts. This is a preview estimate; the authoritative
    value is set when the subscription activates. For a cart of more than one
    subscription, this is the earliest date of the cart. `subscriptions` gives the
    date of each subscription.
    """

    recurring_breakup: Optional[RecurringBreakup] = None
    """Breakup of recurring payments (None for one-time only)"""

    subscriptions: Optional[List[Subscription]] = None
    """One entry for each subscription of a cart that holds more than one.

    Each subscription renews on its own schedule, so the checkout shows each one
    here.
    """

    tax_id_business_name: Optional[str] = None
    """Registered business name from the official registry (EU/GB/AU) when found"""

    tax_id_err_msg: Optional[str] = None
    """Error message if tax ID validation failed"""

    tax_id_format_name: Optional[str] = None
    """The matched tax ID notation (e.g. "VAT Number", "GSTIN") when valid"""

    total_tax: Optional[int] = None
    """Total tax"""

    trial_amount: Optional[int] = None
    """
    Per-unit trial amount after discounts, in the price currency's minor units
    (pre-quantity, pre-tax; see `current_breakup` for the taxed total due today).
    Only present for a paid trial; `None` for a free trial or no trial. Always
    `None` for a cart of more than one subscription.
    """

    trial_period_days: Optional[int] = None
    """
    Effective trial duration in days for the subscription line, when there's a trial
    (free or paid). `None` if no subscription or no trial. Always `None` for a cart
    of more than one subscription. Read the trial of each subscription from
    `subscriptions`.
    """
