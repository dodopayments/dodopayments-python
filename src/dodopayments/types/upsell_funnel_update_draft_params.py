# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

from .upsell_draft_offer_param import UpsellDraftOfferParam
from .upsell_funnel_trigger_param import UpsellFunnelTriggerParam

__all__ = ["UpsellFunnelUpdateDraftParams"]


class UpsellFunnelUpdateDraftParams(TypedDict, total=False):
    offers: Required[Iterable[UpsellDraftOfferParam]]

    triggers: Required[Iterable[UpsellFunnelTriggerParam]]
    """One or more products, or exactly one collection."""

    first_offer: Optional[str]
    """The key of the first offer. Necessary when the draft has offers."""
