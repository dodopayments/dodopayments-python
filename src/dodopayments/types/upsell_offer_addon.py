# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["UpsellOfferAddon"]


class UpsellOfferAddon(BaseModel):
    """An add-on that the customer can add to the offer product."""

    addon_id: str

    default_quantity: int
    """The quantity that the offer shows first."""

    max_quantity: int
