# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["CheckoutSessionBlockedWebhookEvent", "Data"]


class Data(BaseModel):
    """The payload of a `checkout_session.blocked` webhook."""

    checkout_session_id: str

    message: str
    """The reason that the checkout cannot start a live payment."""

    domain: Optional[str] = None
    """The origin host that the session has when Dodo Payments sends the webhook.

    When the host of `return_url` is the reason, it is that host, and `message`
    tells this. Null when the checkout has no host, or has a host of Dodo Payments,
    a host of a site for links (for example `l.instagram.com`) or a private address.
    After the refusal, a page load from a different site can set the host, if the
    session had no host or a host of Dodo Payments.
    """


class CheckoutSessionBlockedWebhookEvent(BaseModel):
    business_id: str
    """The business identifier"""

    data: Data
    """The payload of a `checkout_session.blocked` webhook."""

    timestamp: datetime
    """The timestamp of when the event occurred"""

    type: Literal["checkout_session.blocked"]
    """The event type"""
