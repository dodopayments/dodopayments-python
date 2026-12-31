# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .time_interval import TimeInterval
from .metadata_param import MetadataParam
from .subscription_status import SubscriptionStatus
from .billing_address_param import BillingAddressParam
from .cancellation_feedback import CancellationFeedback
from .auto_top_up_request_param import AutoTopUpRequestParam
from .usage_threshold_failure_action import UsageThresholdFailureAction

__all__ = ["SubscriptionUpdateParams", "CreditEntitlementCart", "DisableOnDemand"]


class SubscriptionUpdateParams(TypedDict, total=False):
    billing: Optional[BillingAddressParam]

    cancel_at_next_billing_date: Optional[bool]
    """When set, the subscription will remain active until the end of billing period

    An on-demand subscription has no next billing date. For it, `true` fails with
    400, unless the same request sends `disable_on_demand`. `false` removes a
    scheduled cancel. To cancel an on-demand subscription now, send
    `status: cancelled`.
    """

    cancel_reason: Optional[
        Literal[
            "cancelled_by_customer",
            "cancelled_by_merchant",
            "cancelled_by_merchant_send_dunning",
            "cancelled_by_merchant_grace_period_expired",
            "dodo_team",
        ]
    ]

    cancellation_comment: Optional[str]
    """
    Free-text cancellation comment (only valid when cancelling or scheduling
    cancellation).
    """

    cancellation_feedback: Optional[CancellationFeedback]
    """
    Customer-supplied churn reason (only valid when cancelling or scheduling
    cancellation).
    """

    credit_entitlement_cart: Optional[Iterable[CreditEntitlementCart]]
    """Update credit entitlement cart settings"""

    customer_business_name: Optional[str]
    """Optional business / legal name associated with the tax id.

    When provided together with a valid tax id for a B2B subscription, this name is
    rendered on the invoice instead of the customer's personal name. Send `null` to
    explicitly clear the business name.
    """

    customer_name: Optional[str]

    disable_on_demand: Optional[DisableOnDemand]

    metadata: Optional[MetadataParam]
    """Arbitrary key-value metadata.

    Values can be string, integer, number, or boolean.
    """

    next_billing_date: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]

    pause: Optional[bool]
    """Removed.

    Use `status: paused` to pause and `status: active` to resume. This field always
    fails with 422, so a caller still on it gets a loud error instead of a silent
    no-op.
    """

    pause_at_next_billing_date: Optional[bool]
    """
    `true` pauses the subscription at `next_billing_date`, the end of the paid
    period. `false` removes the scheduled pause and its resume date. Send it alone,
    or with `resumes_at`.
    """

    resumes_at: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """The date of the automatic resume.

    On the resume date, the subscription becomes `active` again and starts a new
    period. `null` removes the date. No field keeps the current value.

    Send it with `pause_at_next_billing_date: true`, with `status: paused`, or alone
    for a subscription that is paused or has a scheduled pause.
    """

    status: Optional[SubscriptionStatus]
    """Set to `cancelled` to cancel the subscription.

    See `cancel_reason`, `cancellation_feedback`, `cancellation_comment`, and
    `cancel_at_next_billing_date` for cancellation options.

    Set to `paused` to pause an active subscription. Set to `active` to resume a
    `paused` subscription. `active` also resumes an `on_hold` subscription that has
    an unpaid pause invoice. This voids that invoice.

    Send `paused` or `active` alone. A request that combines either with any other
    field fails with 422. `cancelled` is not exclusive this way — see
    `cancel_reason` and friends below.
    """

    subscription_period_count: Optional[int]
    """
    New number of `subscription_period_interval` units the subscription entitlement
    should span. Used together with `subscription_period_interval` to extend the
    subscription period. The resulting period must not be shorter than the current
    one (this endpoint only extends).
    """

    subscription_period_interval: Optional[TimeInterval]
    """New interval unit for the subscription period.

    When changing the period, this may be supplied alongside
    `subscription_period_count`; if omitted the existing interval is retained.
    """

    tax_id: Optional[str]

    usage_threshold_amount: Optional[int]
    """
    When the unbilled usage reaches this amount, Dodo Payments charges the unbilled
    usage at once. Represented in the lowest denomination of the subscription
    currency. `null` removes the usage threshold. No field keeps the current value.
    """

    usage_threshold_failure_action: Optional[UsageThresholdFailureAction]
    """The subscription status after a failed threshold payment.

    The subscription must have a usage threshold. No field keeps the current value.
    """


class CreditEntitlementCart(TypedDict, total=False):
    credit_entitlement_id: Required[str]

    auto_top_up: Optional[AutoTopUpRequestParam]
    """Auto top-up settings of this credit entitlement on the subscription.

    The object replaces all 4 settings.
    """

    credits_amount: Optional[str]

    expires_after_days: Optional[int]
    """The number of days until the credits of each new grant expire.

    On a row with `expires_at_renewal`, the credits also expire at the next renewal
    or plan change. The earlier time applies.
    """

    low_balance_threshold_percent: Optional[int]

    max_rollover_count: Optional[int]

    overage_enabled: Optional[bool]

    overage_limit: Optional[str]

    rollover_enabled: Optional[bool]

    rollover_percentage: Optional[int]

    rollover_timeframe_count: Optional[int]

    rollover_timeframe_interval: Optional[TimeInterval]
    """Unit of a duration count (e.g. license-key validity period)."""


class DisableOnDemand(TypedDict, total=False):
    next_billing_date: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
