# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["BrandPolicies", "Policies"]


class Policies(BaseModel):
    """The policy links of one version."""

    terms_of_service: str

    privacy_policy: Optional[str] = None

    refund_policy: Optional[str] = None


class BrandPolicies(BaseModel):
    """The current version of the policy links of a brand."""

    brand_id: str
    """The brand of the links. The business id is the primary brand."""

    policies: Policies
    """The policy links of one version."""

    updated_at: datetime
    """The time when this version was added."""
