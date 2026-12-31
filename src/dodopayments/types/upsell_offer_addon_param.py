# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["UpsellOfferAddonParam"]


class UpsellOfferAddonParam(TypedDict, total=False):
    """An add-on that the customer can add to the offer product."""

    addon_id: Required[str]

    default_quantity: Required[int]
    """The quantity that the offer shows first."""

    max_quantity: Required[int]
