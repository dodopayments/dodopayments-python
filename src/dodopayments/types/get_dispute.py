# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .fee_amount import FeeAmount
from .dispute_stage import DisputeStage
from .dispute_status import DisputeStatus
from .accepted_policy import AcceptedPolicy
from .customer_limited_details import CustomerLimitedDetails

__all__ = ["GetDispute"]


class GetDispute(BaseModel):
    accepted_policies: List[AcceptedPolicy]
    """The policy links that the customer accepted, one item for each brand."""

    amount: str
    """
    The amount involved in the dispute, represented as a string to accommodate
    precision.
    """

    brand_id: str
    """Brand id this dispute belongs to"""

    business_id: str
    """The unique identifier of the business involved in the dispute."""

    created_at: datetime
    """The timestamp of when the dispute was created, in UTC."""

    currency: str
    """The currency of the disputed amount, represented as an ISO 4217 currency code."""

    customer: CustomerLimitedDetails
    """The customer who filed the dispute"""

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

    draft_updated_at: Optional[datetime] = None
    """The last save of the draft evidence of the merchant.

    Null when the dispute has no draft.
    """

    fee: Optional[FeeAmount] = None
    """Dodo's fee for this dispute, net of reversals.

    It changes when the dispute is resolved through Visa RDR. Null when no fee
    applies.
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

    reason: Optional[str] = None
    """Reason for the dispute"""

    reason_title: Optional[str] = None
    """
    A short name for the dispute reason, for example "Fraud: card-absent
    transaction".
    """

    remarks: Optional[str] = None
    """Remarks"""

    terms_accepted_at: Optional[datetime] = None
    """The time when the customer accepted the policy links of the merchant at
    checkout.

    For a payment of a subscription, this is the acceptance of the first payment.
    Null when the customer accepted no policy links.
    """
