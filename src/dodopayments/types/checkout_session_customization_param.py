# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

from .theme_config_param import ThemeConfigParam

__all__ = ["CheckoutSessionCustomizationParam"]


class CheckoutSessionCustomizationParam(TypedDict, total=False):
    checkout_variant: Literal["standard", "express"]
    """Which checkout the buyer sees.

    `express` always uses the single-page checkout, whatever the value of
    `feature_flags.single_page`.

    Default is `standard`
    """

    force_language: Optional[str]
    """Force the checkout interface to render in a specific language (e.g. `en`, `es`)"""

    google_pay_button_style: Literal["standard", "logo_only"]
    """How the Google Pay button looks in a single-page checkout.

    `logo_only` hides the saved cards that Google can show on the button. It does
    not change the payment.

    Default is `standard`
    """

    payment_method_layout: Optional[Literal["accordion", "tabs"]]
    """How a single-page checkout shows the payment methods.

    Set it only with `feature_flags.single_page: true`. Otherwise, Dodo Payments can
    ignore it or refuse the request.

    If you do not set it, Dodo Payments selects the layout.
    """

    show_inline_discount_input: bool
    """Show a discount code field in an inline single-page checkout.

    Inline checkouts have no order summary, so the field is off unless you enable it
    here. It has no effect when `feature_flags.allow_discount_code` is false, or
    outside an inline single-page checkout.

    Default is false
    """

    show_non_express_payment_methods: bool
    """
    Show the payment methods that are not express (wallet) methods in an express
    checkout. It has no effect when `checkout_variant` is `standard`.

    Default is true
    """

    show_on_demand_tag: bool
    """Show on demand tag

    This field has no effect, because the checkout does not show the on-demand tag.

    Default is true
    """

    show_order_details: bool
    """Show order details by default

    Default is true
    """

    theme: Optional[Literal["dark", "light", "system"]]
    """Theme of the page (determines which mode - light/dark/system - to use)

    If not provided, uses the business-configured theme from business_themes table.
    """

    theme_config: Optional[ThemeConfigParam]
    """Optional custom theme configuration with colors for light and dark modes"""
