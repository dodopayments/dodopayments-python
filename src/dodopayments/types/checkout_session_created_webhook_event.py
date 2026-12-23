# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .currency import Currency
from .country_code import CountryCode
from .intent_status import IntentStatus

__all__ = ["CheckoutSessionCreatedWebhookEvent", "Data", "DataBillingAddress", "DataProductCart"]


class DataBillingAddress(BaseModel):
    city: Optional[str] = None

    country: Optional[CountryCode] = None
    """ISO country code alpha2 variant"""

    state: Optional[str] = None

    street: Optional[str] = None

    zipcode: Optional[str] = None


class DataProductCart(BaseModel):
    """One product line of a checkout session."""

    product_id: str

    quantity: int

    amount: Optional[int] = None
    """The amount that the merchant set for a pay-what-you-want product."""


class Data(BaseModel):
    """The webhook payload of a checkout session.

    It has no phone number and no tax ID.
    """

    billing_address: DataBillingAddress

    checkout_session_id: str

    created_at: datetime

    discount_codes: List[str]

    expires_at: datetime

    origin: Literal["merchant", "recovery", "dunning"]
    """The source of a checkout session."""

    product_cart: List[DataProductCart]

    session_type: Literal["one_time", "subscription"]

    status: Literal["open", "paid", "expired"]
    """The state of a checkout session for a webhook."""

    updated_at: datetime

    billing_currency: Optional[Currency] = None

    customer_email: Optional[str] = None
    """The email that the buyer entered, else the email that the merchant set."""

    customer_id: Optional[str] = None

    customer_name: Optional[str] = None
    """The name that the buyer entered, else the name that the merchant set."""

    metadata: Optional[object] = None

    payment_id: Optional[str] = None
    """
    The payment that decides the outcome of the session: a succeeded payment, else
    the newest attempt.
    """

    payment_status: Optional[IntentStatus] = None


class CheckoutSessionCreatedWebhookEvent(BaseModel):
    business_id: str
    """The business identifier"""

    data: Data
    """The webhook payload of a checkout session.

    It has no phone number and no tax ID.
    """

    timestamp: datetime
    """The timestamp of when the event occurred"""

    type: Literal["checkout_session.created"]
    """The event type"""
