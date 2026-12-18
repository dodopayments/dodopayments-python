# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .currency import Currency
from .tax_category import TaxCategory
from .addon_price_tier import AddonPriceTier
from .addon_pricing_model import AddonPricingModel
from .addon_trial_billing import AddonTrialBilling

__all__ = ["AddonResponse"]


class AddonResponse(BaseModel):
    id: str
    """id of the Addon"""

    business_id: str
    """Unique identifier for the business to which the addon belongs."""

    created_at: datetime
    """Created time"""

    currency: Currency
    """Currency of the Addon"""

    min_quantity: int
    """The minimum quantity of the addon for each unit of the product.

    A value of 1 or more makes the addon required.
    """

    name: str
    """Name of the Addon"""

    price: int
    """The unit price of a flat addon.

    For the volume and graduated pricing models, the first tier price.
    """

    pricing_model: AddonPricingModel
    """The pricing model of the addon."""

    tax_category: TaxCategory
    """Tax category applied to this Addon"""

    trial_billing: AddonTrialBilling
    """When the addon bills in a trial of its subscription."""

    updated_at: datetime
    """Updated time"""

    description: Optional[str] = None
    """Optional description of the Addon"""

    image: Optional[str] = None
    """Image of the Addon"""

    max_quantity: Optional[int] = None
    """The maximum quantity of the addon for each unit of the product.

    Null means no limit.
    """

    price_tiers: Optional[List[AddonPriceTier]] = None
    """The tiers of a volume or a graduated addon. Absent for a flat addon."""
