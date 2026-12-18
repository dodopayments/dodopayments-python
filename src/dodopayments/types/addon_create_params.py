# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

from .currency import Currency
from .tax_category import TaxCategory
from .addon_pricing_model import AddonPricingModel
from .addon_trial_billing import AddonTrialBilling
from .addon_price_tier_param import AddonPriceTierParam

__all__ = ["AddonCreateParams"]


class AddonCreateParams(TypedDict, total=False):
    currency: Required[Currency]
    """The currency of the Addon"""

    name: Required[str]
    """Name of the Addon"""

    tax_category: Required[TaxCategory]
    """Tax category applied to this Addon"""

    description: Optional[str]
    """Optional description of the Addon"""

    max_quantity: Optional[int]
    """The maximum quantity of the addon for each unit of the product.

    It must be equal to or more than `min_quantity`, and 1 or more. Omit it for no
    limit.
    """

    min_quantity: int
    """The minimum quantity of the addon for each unit of the product.

    A value of 1 or more makes the addon required. The default is 0.
    """

    price: Optional[int]
    """The unit price of a flat addon.

    It is necessary for the flat pricing model. For the volume and graduated pricing
    models, the server stores the first tier price.
    """

    price_tiers: Optional[Iterable[AddonPriceTierParam]]
    """The tiers of a volume or a graduated addon: 2 to 20 tiers.

    The first tier starts at 1. Each next tier starts at the max of the previous
    tier plus 1. Only the last tier has a null max. A volume tier needs a unit_price
    of 1 or more. A graduated tier can have a unit_price of 0, but not all tiers.
    """

    pricing_model: AddonPricingModel
    """The pricing model of the addon. The default is `flat`."""

    trial_billing: AddonTrialBilling
    """When the addon bills in a trial of its subscription.

    `at_trial_end` (the default) bills it with the plan at the trial end. `upfront`
    charges it at signup and at each change in the trial, for the time until the
    trial end.
    """
