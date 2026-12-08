# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .price import Price
from .._models import BaseModel
from .metadata import Metadata
from .tax_category import TaxCategory
from .license_key_duration import LicenseKeyDuration
from .products.pricing_mode import PricingMode
from .digital_product_delivery import DigitalProductDelivery
from .product_entitlement_summary import ProductEntitlementSummary
from .credit_entitlement_mapping_response import CreditEntitlementMappingResponse

__all__ = ["Product"]


class Product(BaseModel):
    brand_id: str

    business_id: str
    """Unique identifier for the business to which the product belongs."""

    created_at: datetime
    """Timestamp when the product was created."""

    credit_entitlements: List[CreditEntitlementMappingResponse]
    """Attached credit entitlements with settings"""

    entitlements: List[ProductEntitlementSummary]
    """Attached entitlements (integration-based access grants)"""

    is_recurring: bool
    """Indicates if the product is recurring (e.g., subscriptions)."""

    license_key_enabled: bool
    """Indicates whether the product requires a license key."""

    metadata: Metadata
    """Additional custom data associated with the product"""

    price: Price
    """Pricing information for the product."""

    product_id: str
    """Unique identifier for the product."""

    tax_category: TaxCategory
    """Tax category associated with the product."""

    updated_at: datetime
    """Timestamp when the product was last updated."""

    addons: Optional[List[str]] = None
    """Available Addons for subscription products"""

    description: Optional[str] = None
    """Description of the product, optional."""

    digital_product_delivery: Optional[DigitalProductDelivery] = None
    """
    Digital-product-delivery payload, present on grants for `digital_files`
    entitlements. Each file carries a short-lived presigned download URL.
    """

    image: Optional[str] = None
    """URL of the product image, optional."""

    license_key_activation_message: Optional[str] = None
    """Message sent upon license key activation, if applicable."""

    license_key_activations_limit: Optional[int] = None
    """Limit on the number of activations for the license key, if enabled."""

    license_key_duration: Optional[LicenseKeyDuration] = None
    """Duration of the license key validity, if enabled."""

    name: Optional[str] = None
    """Name of the product, optional."""

    pricing_mode: Optional[PricingMode] = None
    """Pricing mode for localized pricing.

    NULL means base-only (no localized rules apply).
    """

    product_collection_id: Optional[str] = None
    """The product collection ID this product belongs to, if any"""

    receipt_note: Optional[str] = None
    """
    The note that the receipt email and the receipt PDF of a purchase show for this
    product. `null` shows that the product has no note.
    """
