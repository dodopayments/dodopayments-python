# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .dispute_stage import DisputeStage
from .dispute_status import DisputeStatus

__all__ = ["DisputeListResponse"]


class DisputeListResponse(BaseModel):
    amount: str
    """
    The amount involved in the dispute, represented as a string to accommodate
    precision.
    """

    business_id: str
    """The unique identifier of the business involved in the dispute."""

    created_at: datetime
    """The timestamp of when the dispute was created, in UTC."""

    currency: str
    """The currency of the disputed amount, represented as an ISO 4217 currency code."""

    dispute_id: str
    """The unique identifier of the dispute."""

    dispute_stage: DisputeStage
    """The current stage of the dispute process."""

    dispute_status: DisputeStatus
    """The current status of the dispute."""

    payment_id: str
    """The unique identifier of the payment associated with the dispute."""

    payment_provider: Literal["stripe", "adyen", "dodo"]
    """Which processor handled the underlying payment.

    `stripe` / `adyen` for BYOP routes (the merchant's own payment connector);
    `dodo` for everything Dodo processed itself.
    """

    respond_by: datetime
    """The time by which the merchant must respond to the dispute, in UTC.

    An open dispute that has no response by this time is accepted.
    """

    customer_email: Optional[str] = None
    """The email of the customer who filed the dispute.

    Null when the dispute has no customer.
    """

    draft_updated_at: Optional[datetime] = None
    """The last save of the draft evidence of the merchant.

    Null when the dispute has no draft.
    """

    is_resolved_by_rdr: Optional[bool] = None
    """Whether the dispute was resolved by Rapid Dispute Resolution"""

    network: Optional[str] = None
    """
    The card network that has the reason code in its code list, for example `visa`
    or `upi`. If no list has the code, this is the network of the payment.
    """

    network_reason_code: Optional[str] = None
    """The reason code that the card network gave to the dispute, for example `10.4`."""

    reason_title: Optional[str] = None
    """
    A short name for the dispute reason, for example "Fraud: card-absent
    transaction".
    """
