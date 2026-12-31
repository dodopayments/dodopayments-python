# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .brand import Brand
from .._models import BaseModel

__all__ = ["BrandListResponse", "WebsiteDomain", "WebsiteDomainAppeal"]


class WebsiteDomainAppeal(BaseModel):
    """The last appeal of the domain.

    Null when the domain has no appeal, and after a reviewer
    reopened the domain.
    """

    note: str
    """What the merchant changed after the failed review."""

    sent_at: datetime

    status: Literal["pending", "approved", "rejected"]

    decided_at: Optional[datetime] = None
    """Null while the appeal waits for a review."""

    url: Optional[str] = None
    """A page of the domain that shows the change."""


class WebsiteDomain(BaseModel):
    appeal_allowed: bool
    """False when the reviewer failed the domain with no appeal."""

    brand_id: str
    """The brand of the domain. The business id is the primary brand."""

    can_appeal: bool
    """True when the merchant can send an appeal now. A domain gets one appeal."""

    can_resubmit: bool
    """
    True when the reviewer lets the merchant change this on hold or failed domain
    and submit it again. The merchant deletes it and adds the changed domain, which
    gets a new review.
    """

    created_at: datetime

    domain_name: str
    """The normalized name, for example `cakecoco.com`."""

    shared_host: bool
    """True when a shared host, for example `vercel.app`, gives the domain.

    The approval applies only to this host.
    """

    status: Literal["draft", "under_review", "on_hold", "approved", "failed"]
    """The review state of a website domain. The order matches the Postgres enum."""

    submitted_urls: List[str]
    """
    The pages that the merchant sent, the oldest first, for example
    `https://cakecoco.com/pricing`. The review is for the full host. Empty for a
    domain that Dodo Payments found in earlier payments, and for a domain that is
    older than this field.
    """

    website_domain_id: str

    appeal: Optional[WebsiteDomainAppeal] = None
    """The last appeal of the domain.

    Null when the domain has no appeal, and after a reviewer reopened the domain.
    """

    failure_reason: Optional[str] = None
    """The reason of a failed review."""

    hold_reason: Optional[str] = None
    """The reason of an on hold domain.

    The merchant answers the request for information.
    """


class BrandListResponse(BaseModel):
    items: List[Brand]
    """List of brands for this business"""

    website_domains: Optional[List[WebsiteDomain]] = None
    """The active website domains of the business, the oldest first.

    The `brand_id` of each domain is its brand, and the business id is the primary
    brand. The response does not have this field while website approval is not
    available.
    """
