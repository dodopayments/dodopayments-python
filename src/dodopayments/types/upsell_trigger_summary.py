# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel
from .upsell_trigger_scope import UpsellTriggerScope

__all__ = ["UpsellTriggerSummary"]


class UpsellTriggerSummary(BaseModel):
    ref_id: str

    scope: UpsellTriggerScope
    """The kind of item that `ref_id` of a trigger names."""

    name: Optional[str] = None
    """The name of the product or of the collection."""
