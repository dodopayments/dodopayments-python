# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .currency import Currency
from .metadata import Metadata
from .trial_type import TrialType
from .time_interval import TimeInterval
from .billing_address import BillingAddress
from .collection_method import CollectionMethod
from .subscription_status import SubscriptionStatus
from .scheduled_plan_change import ScheduledPlanChange
from .customer_limited_details import CustomerLimitedDetails
from .subscription_cancelled_by import SubscriptionCancelledBy
from .usage_threshold_failure_action import UsageThresholdFailureAction

__all__ = ["SubscriptionListResponse", "Discount"]


class Discount(BaseModel):
    """
    Lightweight discount info for list endpoints.
    Array order represents position (no explicit position field).
    """

    discount_id: str
    """The unique discount ID"""

    discount_cycles_remaining: Optional[int] = None
    """Remaining billing cycles for this discount on this subscription"""


class SubscriptionListResponse(BaseModel):
    """Response struct representing subscription details"""

    billing: BillingAddress
    """Billing address details for payments"""

    billing_mode: Literal["normal", "invoice_led"]
    """`invoice_led` when invoices bill the subscription. `normal` otherwise."""

    cancel_at_next_billing_date: bool
    """Indicates if the subscription will cancel at the next billing date"""

    created_at: datetime
    """Timestamp when the subscription was created"""

    currency: Currency
    """Currency used for the subscription payments"""

    customer: CustomerLimitedDetails
    """Customer details associated with the subscription"""

    discounts: List[Discount]
    """All stacked discounts applied, in order of application"""

    has_payment_method: bool
    """Whether a payment method is on file.

    False while a card-optional subscription waits for the customer to add one.
    """

    metadata: Metadata
    """Additional custom data associated with the subscription"""

    next_billing_date: datetime
    """Timestamp of the next scheduled billing.

    Indicates the end of current billing period
    """

    on_demand: bool
    """Wether the subscription is on-demand or not"""

    pause_at_next_billing_date: bool
    """Indicates if the subscription will pause at the next billing date"""

    payment_frequency_count: int
    """Number of payment frequency intervals"""

    payment_frequency_interval: TimeInterval
    """Time interval for payment frequency (e.g. month, year)"""

    previous_billing_date: datetime
    """Timestamp of the last payment. Indicates the start of current billing period"""

    product_id: str
    """Identifier of the product associated with this subscription"""

    quantity: int
    """Number of units/items included in the subscription"""

    recurring_pre_tax_amount: int
    """
    Amount charged before tax for each recurring payment in the currency's smallest
    unit (cents for USD, yen for JPY, fils for KWD)
    """

    status: SubscriptionStatus
    """Current status of the subscription"""

    subscription_id: str
    """Unique identifier for the subscription"""

    subscription_period_count: int
    """Number of subscription period intervals"""

    subscription_period_interval: TimeInterval
    """Time interval for the subscription period (e.g. month, year)"""

    tax_inclusive: bool
    """Indicates if the recurring_pre_tax_amount is tax inclusive"""

    trial_period_days: int
    """Number of days in the trial period (0 if no trial)"""

    trial_type: TrialType
    """The type of the trial.

    `none` when the subscription has no trial. An imported subscription shows
    `none`.
    """

    cancelled_at: Optional[datetime] = None
    """Cancelled timestamp if the subscription is cancelled"""

    cancelled_by: Optional[SubscriptionCancelledBy] = None
    """
    The caller that cancelled the subscription or scheduled its cancel. `null` when
    no caller is known, for example when the system cancelled the subscription.
    """

    collection_method: Optional[CollectionMethod] = None
    """How an invoice-led subscription collects each invoice. `null` for `normal`."""

    customer_business_name: Optional[str] = None
    """Business / legal name associated with the tax id (B2B).

    When set this is used on the invoice in place of the customer's personal name.
    """

    discount_cycles_remaining: Optional[int] = None
    """DEPRECATED: Use discounts[].cycles_remaining instead."""

    discount_id: Optional[str] = None
    """DEPRECATED: Use discounts instead."""

    paused_at: Optional[datetime] = None
    """
    Timestamp when the subscription was paused, if it currently is (or is `OnHold`
    due to an unresolved pause settlement). `null` otherwise.
    """

    payment_method_id: Optional[str] = None
    """Saved payment method id used for recurring charges"""

    payment_terms_days: Optional[int] = None
    """Days from the invoice date to the due date. `null` for `normal`."""

    product_name: Optional[str] = None
    """Name of the product associated with this subscription"""

    resumes_at: Optional[datetime] = None
    """
    The date of the automatic resume of a paused subscription, or of a scheduled
    pause. `null` when the subscription has no resume date.
    """

    scheduled_change: Optional[ScheduledPlanChange] = None
    """Scheduled plan change details, if any"""

    tax_id: Optional[str] = None
    """Tax identifier provided for this subscription (if applicable)"""

    trial_amount: Optional[int] = None
    """
    Per-unit trial amount after discounts, snapshotted at subscription creation
    (price currency minor units, pre-quantity, pre-tax). Null for a free trial or no
    trial.
    """

    trial_end: Optional[datetime] = None
    """The time when the trial ends.

    While the trial runs, it is equal to `next_billing_date`. After the trial, it is
    the start of the first paid billing period, and it does not change. `null` when
    the subscription has no trial. A trial runs when `status` is `active` and
    `trial_end` is after the current time.
    """

    trial_start: Optional[datetime] = None
    """The time when the trial started.

    This is the activation time of the subscription. `null` when the subscription
    has no trial.
    """

    usage_threshold_amount: Optional[int] = None
    """
    When the unbilled usage reaches this amount, Dodo Payments charges the unbilled
    usage at once. Represented in the lowest denomination of the subscription
    currency. `null` when the subscription has no usage threshold.
    """

    usage_threshold_failure_action: Optional[UsageThresholdFailureAction] = None
    """The subscription status after a failed threshold payment.

    `null` when the subscription has no usage threshold.
    """
