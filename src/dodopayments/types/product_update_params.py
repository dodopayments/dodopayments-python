# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import TypedDict

from .._types import SequenceNotStr
from .price_param import PriceParam
from .tax_category import TaxCategory
from .metadata_param import MetadataParam
from .products.pricing_mode import PricingMode
from .license_key_duration_param import LicenseKeyDurationParam
from .attach_credit_entitlement_param import AttachCreditEntitlementParam
from .attach_product_entitlement_param import AttachProductEntitlementParam

__all__ = ["ProductUpdateParams", "DigitalProductDelivery"]


class ProductUpdateParams(TypedDict, total=False):
    addons: Optional[SequenceNotStr[str]]
    """Available Addons for subscription products"""

    brand_id: Optional[str]

    credit_entitlements: Optional[Iterable[AttachCreditEntitlementParam]]
    """
    Credit entitlements to update (replaces all existing when present) Send empty
    array to remove all, omit field to leave unchanged
    """

    description: Optional[str]
    """Description of the product, optional and must be at most 1000 characters."""

    digital_product_delivery: Optional[DigitalProductDelivery]
    """Choose how you would like you digital product delivered

    deprecated: use entitlements instead
    """

    entitlements: Optional[Iterable[AttachProductEntitlementParam]]
    """
    Entitlements to attach (replaces all existing when present) Send empty array to
    remove all, omit field to leave unchanged
    """

    image_id: Optional[str]
    """Product image id after its uploaded to S3"""

    license_key_activation_message: Optional[str]
    """Message sent to the customer upon license key activation.

    Only applicable if `license_key_enabled` is `true`. This message contains
    instructions for activating the license key.

    deprecated: use entitlements instead
    """

    license_key_activations_limit: Optional[int]
    """Limit for the number of activations for the license key.

    Only applicable if `license_key_enabled` is `true`. Represents the maximum
    number of times the license key can be activated.

    deprecated: use entitlements instead
    """

    license_key_duration: Optional[LicenseKeyDurationParam]
    """Duration of the license key if enabled.

    Only applicable if `license_key_enabled` is `true`. Represents the duration in
    days for which the license key is valid.

    deprecated: use entitlements instead
    """

    license_key_enabled: Optional[bool]
    """Whether the product requires a license key.

    If `true`, additional fields related to license key (duration, activations
    limit, activation message) become applicable.

    deprecated: use entitlements instead
    """

    metadata: Optional[MetadataParam]
    """Additional metadata for the product"""

    name: Optional[str]
    """Name of the product, optional and must be at most 100 characters."""

    price: Optional[PriceParam]
    """Price details of the product."""

    pricing_mode: Optional[PricingMode]
    """Update the pricing mode.

    Omit to leave unchanged; set to null to clear (which archives all active
    localized rules for this product). Changing to a different non-null mode also
    archives any rules whose mode doesn't match the new mode.
    """

    receipt_note: Optional[str]
    """
    The note that the receipt email and the receipt PDF of a purchase show for this
    product, 1 to 1000 characters, not only white space. Send `null` to remove the
    note. Omit the field to keep the note.
    """

    tax_category: Optional[TaxCategory]
    """Tax category of the product."""


class DigitalProductDelivery(TypedDict, total=False):
    """Choose how you would like you digital product delivered

    deprecated: use entitlements instead
    """

    external_url: Optional[str]
    """External URL to digital product"""

    files: Optional[SequenceNotStr[str]]
    """Uploaded files ids of digital product"""

    instructions: Optional[str]
    """Instructions to download and use the digital product"""
