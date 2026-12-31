# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .upsell_trigger_scope import UpsellTriggerScope

__all__ = ["UpsellFunnelTriggerParam"]


class UpsellFunnelTriggerParam(TypedDict, total=False):
    """A product or a collection that starts the funnel."""

    ref_id: Required[str]
    """The ID of the product or of the collection."""

    scope: Required[UpsellTriggerScope]
    """The kind of item that `ref_id` of a trigger names."""
