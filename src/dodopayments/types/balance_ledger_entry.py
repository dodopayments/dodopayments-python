# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .currency import Currency

__all__ = ["BalanceLedgerEntry"]


class BalanceLedgerEntry(BaseModel):
    id: str

    amount: int

    business_id: str

    created_at: datetime

    currency: Currency

    event_type: Literal[
        "payment",
        "refund",
        "refund_reversal",
        "dispute",
        "dispute_reversal",
        "tax",
        "tax_reversal",
        "payment_fees",
        "refund_fees",
        "refund_fees_reversal",
        "dispute_fees",
        "payout",
        "payout_fees",
        "payout_reversal",
        "payout_fees_reversal",
        "dodo_credits",
        "adjustment",
        "currency_conversion",
        "abandoned_cart_recovery_fee",
        "dunning_fees",
        "payment_retry_fee",
        "byop_fee",
        "ethoca_fees",
        "ethoca_fees_reversal",
        "visa_rdr_fee",
        "dispute_fees_reversal",
        "deflection_fees",
        "deflection_fees_reversal",
        "reserve_hold",
        "reserve_release",
        "moderation_fees",
        "dodo_fixed_fee",
        "interchange_fee",
        "scheme_fee",
        "opening_balance",
        "fee_credit",
        "connected_account_transfer",
        "connected_account_transfer_reversal",
        "connected_account_fee",
        "connected_account_fee_reversal",
        "connected_account_onboarding_fee",
    ]

    is_credit: bool

    usd_equivalent_amount: int

    after_balance: Optional[int] = None

    before_balance: Optional[int] = None

    description: Optional[str] = None

    payout_id: Optional[str] = None

    reference_object_id: Optional[str] = None
