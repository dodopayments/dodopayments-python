# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["AcceptedPolicy"]


class AcceptedPolicy(BaseModel):
    """The policy links of one brand that the customer accepted at checkout."""

    brand_id: str
    """The brand of the links. The business id is the primary brand."""

    terms_of_service: str

    privacy_policy: Optional[str] = None

    refund_policy: Optional[str] = None
