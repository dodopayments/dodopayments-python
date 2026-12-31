# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel
from .upsell_trigger_scope import UpsellTriggerScope

__all__ = ["UpsellFunnelTrigger"]


class UpsellFunnelTrigger(BaseModel):
    """A product or a collection that starts the funnel."""

    ref_id: str
    """The ID of the product or of the collection."""

    scope: UpsellTriggerScope
    """The kind of item that `ref_id` of a trigger names."""
