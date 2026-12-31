# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel
from .upsell_live_product import UpsellLiveProduct
from .upsell_live_collection import UpsellLiveCollection
from .upsell_upgrade_product import UpsellUpgradeProduct

__all__ = ["UpsellProductOptions"]


class UpsellProductOptions(BaseModel):
    """The facts that a product picker shows. Publish makes the decision."""

    live_collections: List[UpsellLiveCollection]
    """
    Each active collection that is a live trigger, or that has a product with a live
    trigger. A collection has one row for each funnel.
    """

    live_products: List[UpsellLiveProduct]
    """Each product that a live funnel holds."""

    upgrade_products: List[UpsellUpgradeProduct]
    """The products that can be an upgrade of `upgrade_from`.

    Empty without `upgrade_from`.
    """
