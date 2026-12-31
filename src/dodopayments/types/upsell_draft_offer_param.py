# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

from .upsell_offer_kind import UpsellOfferKind
from .upsell_offer_addon_param import UpsellOfferAddonParam
from .upsell_offer_condition_param import UpsellOfferConditionParam

__all__ = ["UpsellDraftOfferParam"]


class UpsellDraftOfferParam(TypedDict, total=False):
    key: Required[str]
    """The name of the offer in this request.

    The server gives each saved offer a new ID.
    """

    kind: Required[UpsellOfferKind]
    """`purchase` sells one more product.

    `upgrade` replaces the subscription of the first payment.
    """

    product_id: Required[str]

    accepted: Optional[str]
    """The key of the next offer after an accept. Only the first offer can have it."""

    addons: Iterable[UpsellOfferAddonParam]

    condition: Optional[UpsellOfferConditionParam]
    """A customer who does not match the condition skips the offer."""

    declined: Optional[str]
    """The key of the next offer after a decline, a skip or a timeout.

    Only the first offer can have it.
    """

    discount_id: Optional[str]

    headline: Optional[str]

    timer_seconds: Optional[int]
    """300, 600 or 900 seconds. `null` means that the offer has no timer."""
