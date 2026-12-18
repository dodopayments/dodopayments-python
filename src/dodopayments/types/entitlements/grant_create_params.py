# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["GrantCreateParams"]


class GrantCreateParams(TypedDict, total=False):
    customer_id: Required[str]
    """The customer that gets the entitlement."""

    subscription_id: Optional[str]
    """A subscription of the customer whose current product has the entitlement.

    The grant then follows the subscription: Dodo revokes it on hold and restores it
    on resume. Omit it for a grant that stays until you revoke it.
    """
