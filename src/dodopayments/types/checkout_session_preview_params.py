# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable, Optional
from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr
from .currency import Currency
from .metadata_param import MetadataParam
from .custom_field_param import CustomFieldParam
from .payment_method_types import PaymentMethodTypes
from .customer_request_param import CustomerRequestParam
from .product_item_req_param import ProductItemReqParam
from .subscription_data_param import SubscriptionDataParam
from .checkout_session_flags_param import CheckoutSessionFlagsParam
from .checkout_session_customization_param import CheckoutSessionCustomizationParam
from .checkout_session_billing_address_param import CheckoutSessionBillingAddressParam

__all__ = ["CheckoutSessionPreviewParams"]


class CheckoutSessionPreviewParams(TypedDict, total=False):
    product_cart: Required[Iterable[ProductItemReqParam]]
    """The products of the checkout.

    A cart holds at most 20 of them, one-time and subscription products together. An
    empty cart is valid for the product-collection flow, where the customer chooses
    the product later.
    """

    locale: str
    """
    Shows the translated name, description and unit of the catalog entities in this
    locale. The value must be a code from `GET /locales`, for example `fr`. A field
    with no translation, an unknown code, or no code shows the base text.

    Do not send a text from a localized response back in a create or update request.
    The base text then changes to the translated text.
    """

    allowed_payment_method_types: Optional[List[PaymentMethodTypes]]
    """
    Customers will never see payment methods that are not in this list. However,
    adding a method here does not guarantee customers will see it. Availability
    still depends on other factors (e.g., customer location, merchant settings).

    Disclaimar: Always provide 'credit' and 'debit' as a fallback. If all payment
    methods are unavailable, checkout session will fail.
    """

    billing_address: Optional[CheckoutSessionBillingAddressParam]
    """Billing address information for the session"""

    billing_currency: Optional[Currency]
    """The currency to charge the customer in.

    Adaptive pricing must be enabled for the business. The customer then pays in
    this currency. If you do not set it, the currency comes from the billing
    country.

    If adaptive pricing is disabled, the API discards this field. The currency then
    comes from the product price, or from the billing country.
    """

    cancel_url: Optional[str]
    """
    The URL to redirect the customer if they cancel or go back from the checkout. If
    not provided, the back button will not be displayed.
    """

    confirm: bool
    """If confirm is true, all the details will be finalized.

    If required data is missing, an API error is thrown.
    """

    custom_fields: Optional[Iterable[CustomFieldParam]]
    """Custom fields to collect from customer during checkout (max 5 fields)"""

    customer: Optional[CustomerRequestParam]
    """Customer details for the session"""

    customer_business_name: Optional[str]
    """Optional business / legal name associated with the tax id.

    When provided together with a valid tax id for a B2B purchase, this name is
    rendered on the invoice instead of the customer's personal name.
    """

    customization: CheckoutSessionCustomizationParam
    """Customization for the checkout session page"""

    discount_code: Optional[str]
    """DEPRECATED: Use discount_codes instead.

    Cannot be used together with discount_codes.
    """

    discount_codes: Optional[SequenceNotStr[str]]
    """Stacked discount codes to apply, in order.

    Max 20. Cannot be used together with discount_code.
    """

    feature_flags: CheckoutSessionFlagsParam

    force_3ds: Optional[bool]
    """Override merchant default 3DS behaviour for this session"""

    mandate_min_amount_inr_paise: Optional[int]
    """
    Override the merchant-level mandate floor (in INR paise) for INR e-mandates on
    Indian-card recurring payments. The mandate amount sent to the processor is
    `max(this_floor, actual_billing_amount)`, so this is effectively the
    customer-facing authorization ceiling whenever billing is lower. When unset, the
    merchant setting applies; when that's also unset, the system default of ₹15,000
    applies.
    """

    metadata: Optional[MetadataParam]
    """Additional metadata associated with the payment.

    Defaults to empty if not provided.
    """

    minimal_address: Optional[bool]
    """
    If true, only zipcode is required when confirm is true; other address fields
    remain optional

    Default is true when the session uses the single-page flow. Otherwise, default
    is false.
    """

    payment_method_id: Optional[str]
    """
    Optional payment method ID to use for this checkout session. Only allowed when
    `confirm` is true. If provided, existing customer id must also be provided.
    """

    product_collection_id: Optional[str]
    """Product collection ID for collection-based checkout flow"""

    return_url: Optional[str]
    """The url to redirect after payment failure or success."""

    session_expires_in_minutes: Optional[int]
    """
    The time in minutes from creation until the checkout session expires. The
    minimum is 15 and the maximum is 1440 (24 hours). The default is 1440. Omit this
    field when `confirm` is true. It does not change the payment deadline. A payment
    can finish after `checkout_session.expired`. Always treat `payment.succeeded` as
    proof of payment.
    """

    short_link: bool
    """If true, returns a shortened checkout URL. Defaults to false if not specified."""

    show_saved_payment_methods: bool
    """Display saved payment methods of a returning customer False by default"""

    subscription_data: Optional[SubscriptionDataParam]

    tax_id: Optional[str]
    """Tax ID for the customer (e.g.

    VAT number). Requires billing_address with country.
    """
