# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import TypedDict

from .currency import Currency
from .tax_category import TaxCategory
from .addon_pricing_model import AddonPricingModel
from .addon_trial_billing import AddonTrialBilling
from .addon_price_tier_param import AddonPriceTierParam

__all__ = ["AddonUpdateParams"]


class AddonUpdateParams(TypedDict, total=False):
    currency: Optional[Currency]
    """The currency of the Addon"""

    description: Optional[str]
    """Description of the Addon, optional and must be at most 1000 characters."""

    image_id: Optional[str]
    """
    Addon image id after its uploaded to S3. Pass `null` to remove the existing
    image, omit to keep it unchanged.
    """

    max_quantity: Optional[int]
    """
    The maximum quantity of the addon for each unit of the product. Pass `null` to
    remove the limit, omit to keep it unchanged. Current subscriptions do not
    change.
    """

    min_quantity: Optional[int]
    """The minimum quantity of the addon for each unit of the product.

    A value of 1 or more makes the addon required. Omit it to keep the current
    value. Current subscriptions do not change.
    """

    name: Optional[str]
    """Name of the Addon, optional and must be at most 100 characters."""

    price: Optional[int]
    """The unit price of a flat addon.

    For the volume and graduated pricing models, the server stores the first tier
    price.
    """

    price_tiers: Optional[Iterable[AddonPriceTierParam]]
    """The tiers of a volume or a graduated addon.

    Omit them to keep the current tiers. A change to the flat pricing model removes
    the tiers.
    """

    pricing_model: Optional[AddonPricingModel]
    """The pricing model of the addon.

    Omit it to keep the current model. A change applies to new carts and later
    changes, not to renewals.
    """

    tax_category: Optional[TaxCategory]
    """Tax category of the Addon."""

    trial_billing: Optional[AddonTrialBilling]
    """When the addon bills in a trial of its subscription.

    Omit it to keep the current value. A change applies to new signups and later
    changes, not to complete charges.
    """
