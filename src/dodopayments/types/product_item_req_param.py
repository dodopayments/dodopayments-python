# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

__all__ = ["ProductItemReqParam", "Addon", "CreditEntitlement"]


class Addon(TypedDict, total=False):
    """One add-on of a checkout session line."""

    addon_id: Required[str]

    quantity: Required[int]
    """Number of units of this addon."""

    max_quantity: Optional[int]
    """
    The maximum quantity of this add-on for this session, for one unit of the
    product. It replaces the add-on maximum. Omit it to keep the add-on maximum.
    """

    min_quantity: Optional[int]
    """
    The minimum quantity of this add-on for this session, for one unit of the
    product. It replaces the add-on minimum. Omit it to keep the add-on minimum.
    """


class CreditEntitlement(TypedDict, total=False):
    """
    Per-checkout-session override for a single credit entitlement attached to a product.
    """

    credit_entitlement_id: Required[str]
    """ID of the credit entitlement to override.

    Must already be attached to the product.
    """

    credits_amount: Required[str]
    """
    Number of credits to grant for this checkout session, overriding the
    product-level `credits_amount` set on the credit entitlement mapping. Must be
    greater than zero.
    """


class ProductItemReqParam(TypedDict, total=False):
    product_id: Required[str]
    """unique id of the product"""

    quantity: Required[int]

    addons: Optional[Iterable[Addon]]
    """The add-ons of this product line.

    A subscription line bills them on each renewal. A one-time line charges them one
    time.
    """

    amount: Optional[int]
    """Amount the customer pays if pay_what_you_want is enabled.

    If disabled then amount will be ignored Represented in the lowest denomination
    of the currency (e.g., cents for USD). For example, to charge $1.00, pass `100`.
    Only applicable for one time payments

    If amount is not set for pay_what_you_want product, customer is allowed to
    select the amount.
    """

    credit_entitlements: Optional[Iterable[CreditEntitlement]]
    """
    Per-checkout-session overrides for credit entitlements already attached to this
    product. Each entry overrides the `credits_amount` granted by the referenced
    credit entitlement when this checkout session is fulfilled. The
    credit_entitlement_id must already be attached to the product.
    """
