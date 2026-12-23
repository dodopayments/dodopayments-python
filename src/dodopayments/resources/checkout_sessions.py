# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable, Optional

import httpx

from ..types import (
    Currency,
    checkout_session_create_params,
    checkout_session_preview_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.currency import Currency
from ..types.metadata_param import MetadataParam
from ..types.custom_field_param import CustomFieldParam
from ..types.payment_method_types import PaymentMethodTypes
from ..types.customer_request_param import CustomerRequestParam
from ..types.product_item_req_param import ProductItemReqParam
from ..types.checkout_session_status import CheckoutSessionStatus
from ..types.subscription_data_param import SubscriptionDataParam
from ..types.checkout_session_response import CheckoutSessionResponse
from ..types.checkout_session_flags_param import CheckoutSessionFlagsParam
from ..types.checkout_session_preview_response import CheckoutSessionPreviewResponse
from ..types.checkout_session_customization_param import CheckoutSessionCustomizationParam
from ..types.checkout_session_billing_address_param import CheckoutSessionBillingAddressParam

__all__ = ["CheckoutSessionsResource", "AsyncCheckoutSessionsResource"]


class CheckoutSessionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CheckoutSessionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return CheckoutSessionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CheckoutSessionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return CheckoutSessionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        product_cart: Iterable[ProductItemReqParam],
        allowed_payment_method_types: Optional[List[PaymentMethodTypes]] | Omit = omit,
        billing_address: Optional[CheckoutSessionBillingAddressParam] | Omit = omit,
        billing_currency: Optional[Currency] | Omit = omit,
        cancel_url: Optional[str] | Omit = omit,
        confirm: bool | Omit = omit,
        custom_fields: Optional[Iterable[CustomFieldParam]] | Omit = omit,
        customer: Optional[CustomerRequestParam] | Omit = omit,
        customer_business_name: Optional[str] | Omit = omit,
        customization: CheckoutSessionCustomizationParam | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        feature_flags: CheckoutSessionFlagsParam | Omit = omit,
        force_3ds: Optional[bool] | Omit = omit,
        mandate_min_amount_inr_paise: Optional[int] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        minimal_address: Optional[bool] | Omit = omit,
        payment_method_id: Optional[str] | Omit = omit,
        product_collection_id: Optional[str] | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        session_expires_in_minutes: Optional[int] | Omit = omit,
        short_link: bool | Omit = omit,
        show_saved_payment_methods: bool | Omit = omit,
        subscription_data: Optional[SubscriptionDataParam] | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CheckoutSessionResponse:
        """Args:
          product_cart: The products of the checkout.

        A cart holds at most 20 of them, one-time and
              subscription products together. An empty cart is valid for the
              product-collection flow, where the customer chooses the product later.

          allowed_payment_method_types: Customers will never see payment methods that are not in this list. However,
              adding a method here does not guarantee customers will see it. Availability
              still depends on other factors (e.g., customer location, merchant settings).

              Disclaimar: Always provide 'credit' and 'debit' as a fallback. If all payment
              methods are unavailable, checkout session will fail.

          billing_address: Billing address information for the session

          billing_currency: The currency to charge the customer in.

              Adaptive pricing must be enabled for the business. The customer then pays in
              this currency. If you do not set it, the currency comes from the billing
              country.

              If adaptive pricing is disabled, the API discards this field. The currency then
              comes from the product price, or from the billing country.

          cancel_url: The URL to redirect the customer if they cancel or go back from the checkout. If
              not provided, the back button will not be displayed.

          confirm: If confirm is true, all the details will be finalized. If required data is
              missing, an API error is thrown.

          custom_fields: Custom fields to collect from customer during checkout (max 5 fields)

          customer: Customer details for the session

          customer_business_name: Optional business / legal name associated with the tax id. When provided
              together with a valid tax id for a B2B purchase, this name is rendered on the
              invoice instead of the customer's personal name.

          customization: Customization for the checkout session page

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply, in order. Max 20. Cannot be used together with
              discount_code.

          force_3ds: Override merchant default 3DS behaviour for this session

          mandate_min_amount_inr_paise: Override the merchant-level mandate floor (in INR paise) for INR e-mandates on
              Indian-card recurring payments. The mandate amount sent to the processor is
              `max(this_floor, actual_billing_amount)`, so this is effectively the
              customer-facing authorization ceiling whenever billing is lower. When unset, the
              merchant setting applies; when that's also unset, the system default of ₹15,000
              applies.

          metadata: Additional metadata associated with the payment. Defaults to empty if not
              provided.

          minimal_address: If true, only zipcode is required when confirm is true; other address fields
              remain optional

              Default is true when the session uses the single-page flow. Otherwise, default
              is false.

          payment_method_id: Optional payment method ID to use for this checkout session. Only allowed when
              `confirm` is true. If provided, existing customer id must also be provided.

          product_collection_id: Product collection ID for collection-based checkout flow

          return_url: The url to redirect after payment failure or success.

          session_expires_in_minutes: The time in minutes from creation until the checkout session expires. The
              minimum is 15 and the maximum is 1440 (24 hours). The default is 1440. Omit this
              field when `confirm` is true. It does not change the payment deadline. A payment
              can finish after `checkout_session.expired`. Always treat `payment.succeeded` as
              proof of payment.

          short_link: If true, returns a shortened checkout URL. Defaults to false if not specified.

          show_saved_payment_methods: Display saved payment methods of a returning customer False by default

          tax_id: Tax ID for the customer (e.g. VAT number). Requires billing_address with
              country.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/checkouts",
            body=maybe_transform(
                {
                    "product_cart": product_cart,
                    "allowed_payment_method_types": allowed_payment_method_types,
                    "billing_address": billing_address,
                    "billing_currency": billing_currency,
                    "cancel_url": cancel_url,
                    "confirm": confirm,
                    "custom_fields": custom_fields,
                    "customer": customer,
                    "customer_business_name": customer_business_name,
                    "customization": customization,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "feature_flags": feature_flags,
                    "force_3ds": force_3ds,
                    "mandate_min_amount_inr_paise": mandate_min_amount_inr_paise,
                    "metadata": metadata,
                    "minimal_address": minimal_address,
                    "payment_method_id": payment_method_id,
                    "product_collection_id": product_collection_id,
                    "return_url": return_url,
                    "session_expires_in_minutes": session_expires_in_minutes,
                    "short_link": short_link,
                    "show_saved_payment_methods": show_saved_payment_methods,
                    "subscription_data": subscription_data,
                    "tax_id": tax_id,
                },
                checkout_session_create_params.CheckoutSessionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CheckoutSessionResponse,
        )

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CheckoutSessionStatus:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/checkouts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CheckoutSessionStatus,
        )

    def expire(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CheckoutSessionStatus:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/checkouts/{id}/expire", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CheckoutSessionStatus,
        )

    def preview(
        self,
        *,
        product_cart: Iterable[ProductItemReqParam],
        locale: str | Omit = omit,
        allowed_payment_method_types: Optional[List[PaymentMethodTypes]] | Omit = omit,
        billing_address: Optional[CheckoutSessionBillingAddressParam] | Omit = omit,
        billing_currency: Optional[Currency] | Omit = omit,
        cancel_url: Optional[str] | Omit = omit,
        confirm: bool | Omit = omit,
        custom_fields: Optional[Iterable[CustomFieldParam]] | Omit = omit,
        customer: Optional[CustomerRequestParam] | Omit = omit,
        customer_business_name: Optional[str] | Omit = omit,
        customization: CheckoutSessionCustomizationParam | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        feature_flags: CheckoutSessionFlagsParam | Omit = omit,
        force_3ds: Optional[bool] | Omit = omit,
        mandate_min_amount_inr_paise: Optional[int] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        minimal_address: Optional[bool] | Omit = omit,
        payment_method_id: Optional[str] | Omit = omit,
        product_collection_id: Optional[str] | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        session_expires_in_minutes: Optional[int] | Omit = omit,
        short_link: bool | Omit = omit,
        show_saved_payment_methods: bool | Omit = omit,
        subscription_data: Optional[SubscriptionDataParam] | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CheckoutSessionPreviewResponse:
        """Args:
          product_cart: The products of the checkout.

        A cart holds at most 20 of them, one-time and
              subscription products together. An empty cart is valid for the
              product-collection flow, where the customer chooses the product later.

          locale: Shows the translated name, description and unit of the catalog entities in this
              locale. The value must be a code from `GET /locales`, for example `fr`. A field
              with no translation, an unknown code, or no code shows the base text.

              Do not send a text from a localized response back in a create or update request.
              The base text then changes to the translated text.

          allowed_payment_method_types: Customers will never see payment methods that are not in this list. However,
              adding a method here does not guarantee customers will see it. Availability
              still depends on other factors (e.g., customer location, merchant settings).

              Disclaimar: Always provide 'credit' and 'debit' as a fallback. If all payment
              methods are unavailable, checkout session will fail.

          billing_address: Billing address information for the session

          billing_currency: The currency to charge the customer in.

              Adaptive pricing must be enabled for the business. The customer then pays in
              this currency. If you do not set it, the currency comes from the billing
              country.

              If adaptive pricing is disabled, the API discards this field. The currency then
              comes from the product price, or from the billing country.

          cancel_url: The URL to redirect the customer if they cancel or go back from the checkout. If
              not provided, the back button will not be displayed.

          confirm: If confirm is true, all the details will be finalized. If required data is
              missing, an API error is thrown.

          custom_fields: Custom fields to collect from customer during checkout (max 5 fields)

          customer: Customer details for the session

          customer_business_name: Optional business / legal name associated with the tax id. When provided
              together with a valid tax id for a B2B purchase, this name is rendered on the
              invoice instead of the customer's personal name.

          customization: Customization for the checkout session page

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply, in order. Max 20. Cannot be used together with
              discount_code.

          force_3ds: Override merchant default 3DS behaviour for this session

          mandate_min_amount_inr_paise: Override the merchant-level mandate floor (in INR paise) for INR e-mandates on
              Indian-card recurring payments. The mandate amount sent to the processor is
              `max(this_floor, actual_billing_amount)`, so this is effectively the
              customer-facing authorization ceiling whenever billing is lower. When unset, the
              merchant setting applies; when that's also unset, the system default of ₹15,000
              applies.

          metadata: Additional metadata associated with the payment. Defaults to empty if not
              provided.

          minimal_address: If true, only zipcode is required when confirm is true; other address fields
              remain optional

              Default is true when the session uses the single-page flow. Otherwise, default
              is false.

          payment_method_id: Optional payment method ID to use for this checkout session. Only allowed when
              `confirm` is true. If provided, existing customer id must also be provided.

          product_collection_id: Product collection ID for collection-based checkout flow

          return_url: The url to redirect after payment failure or success.

          session_expires_in_minutes: The time in minutes from creation until the checkout session expires. The
              minimum is 15 and the maximum is 1440 (24 hours). The default is 1440. Omit this
              field when `confirm` is true. It does not change the payment deadline. A payment
              can finish after `checkout_session.expired`. Always treat `payment.succeeded` as
              proof of payment.

          short_link: If true, returns a shortened checkout URL. Defaults to false if not specified.

          show_saved_payment_methods: Display saved payment methods of a returning customer False by default

          tax_id: Tax ID for the customer (e.g. VAT number). Requires billing_address with
              country.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/checkouts/preview",
            body=maybe_transform(
                {
                    "product_cart": product_cart,
                    "allowed_payment_method_types": allowed_payment_method_types,
                    "billing_address": billing_address,
                    "billing_currency": billing_currency,
                    "cancel_url": cancel_url,
                    "confirm": confirm,
                    "custom_fields": custom_fields,
                    "customer": customer,
                    "customer_business_name": customer_business_name,
                    "customization": customization,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "feature_flags": feature_flags,
                    "force_3ds": force_3ds,
                    "mandate_min_amount_inr_paise": mandate_min_amount_inr_paise,
                    "metadata": metadata,
                    "minimal_address": minimal_address,
                    "payment_method_id": payment_method_id,
                    "product_collection_id": product_collection_id,
                    "return_url": return_url,
                    "session_expires_in_minutes": session_expires_in_minutes,
                    "short_link": short_link,
                    "show_saved_payment_methods": show_saved_payment_methods,
                    "subscription_data": subscription_data,
                    "tax_id": tax_id,
                },
                checkout_session_preview_params.CheckoutSessionPreviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=maybe_transform({"locale": locale}, checkout_session_preview_params.CheckoutSessionPreviewParams),
            ),
            cast_to=CheckoutSessionPreviewResponse,
        )


class AsyncCheckoutSessionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCheckoutSessionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCheckoutSessionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCheckoutSessionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncCheckoutSessionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        product_cart: Iterable[ProductItemReqParam],
        allowed_payment_method_types: Optional[List[PaymentMethodTypes]] | Omit = omit,
        billing_address: Optional[CheckoutSessionBillingAddressParam] | Omit = omit,
        billing_currency: Optional[Currency] | Omit = omit,
        cancel_url: Optional[str] | Omit = omit,
        confirm: bool | Omit = omit,
        custom_fields: Optional[Iterable[CustomFieldParam]] | Omit = omit,
        customer: Optional[CustomerRequestParam] | Omit = omit,
        customer_business_name: Optional[str] | Omit = omit,
        customization: CheckoutSessionCustomizationParam | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        feature_flags: CheckoutSessionFlagsParam | Omit = omit,
        force_3ds: Optional[bool] | Omit = omit,
        mandate_min_amount_inr_paise: Optional[int] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        minimal_address: Optional[bool] | Omit = omit,
        payment_method_id: Optional[str] | Omit = omit,
        product_collection_id: Optional[str] | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        session_expires_in_minutes: Optional[int] | Omit = omit,
        short_link: bool | Omit = omit,
        show_saved_payment_methods: bool | Omit = omit,
        subscription_data: Optional[SubscriptionDataParam] | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CheckoutSessionResponse:
        """Args:
          product_cart: The products of the checkout.

        A cart holds at most 20 of them, one-time and
              subscription products together. An empty cart is valid for the
              product-collection flow, where the customer chooses the product later.

          allowed_payment_method_types: Customers will never see payment methods that are not in this list. However,
              adding a method here does not guarantee customers will see it. Availability
              still depends on other factors (e.g., customer location, merchant settings).

              Disclaimar: Always provide 'credit' and 'debit' as a fallback. If all payment
              methods are unavailable, checkout session will fail.

          billing_address: Billing address information for the session

          billing_currency: The currency to charge the customer in.

              Adaptive pricing must be enabled for the business. The customer then pays in
              this currency. If you do not set it, the currency comes from the billing
              country.

              If adaptive pricing is disabled, the API discards this field. The currency then
              comes from the product price, or from the billing country.

          cancel_url: The URL to redirect the customer if they cancel or go back from the checkout. If
              not provided, the back button will not be displayed.

          confirm: If confirm is true, all the details will be finalized. If required data is
              missing, an API error is thrown.

          custom_fields: Custom fields to collect from customer during checkout (max 5 fields)

          customer: Customer details for the session

          customer_business_name: Optional business / legal name associated with the tax id. When provided
              together with a valid tax id for a B2B purchase, this name is rendered on the
              invoice instead of the customer's personal name.

          customization: Customization for the checkout session page

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply, in order. Max 20. Cannot be used together with
              discount_code.

          force_3ds: Override merchant default 3DS behaviour for this session

          mandate_min_amount_inr_paise: Override the merchant-level mandate floor (in INR paise) for INR e-mandates on
              Indian-card recurring payments. The mandate amount sent to the processor is
              `max(this_floor, actual_billing_amount)`, so this is effectively the
              customer-facing authorization ceiling whenever billing is lower. When unset, the
              merchant setting applies; when that's also unset, the system default of ₹15,000
              applies.

          metadata: Additional metadata associated with the payment. Defaults to empty if not
              provided.

          minimal_address: If true, only zipcode is required when confirm is true; other address fields
              remain optional

              Default is true when the session uses the single-page flow. Otherwise, default
              is false.

          payment_method_id: Optional payment method ID to use for this checkout session. Only allowed when
              `confirm` is true. If provided, existing customer id must also be provided.

          product_collection_id: Product collection ID for collection-based checkout flow

          return_url: The url to redirect after payment failure or success.

          session_expires_in_minutes: The time in minutes from creation until the checkout session expires. The
              minimum is 15 and the maximum is 1440 (24 hours). The default is 1440. Omit this
              field when `confirm` is true. It does not change the payment deadline. A payment
              can finish after `checkout_session.expired`. Always treat `payment.succeeded` as
              proof of payment.

          short_link: If true, returns a shortened checkout URL. Defaults to false if not specified.

          show_saved_payment_methods: Display saved payment methods of a returning customer False by default

          tax_id: Tax ID for the customer (e.g. VAT number). Requires billing_address with
              country.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/checkouts",
            body=await async_maybe_transform(
                {
                    "product_cart": product_cart,
                    "allowed_payment_method_types": allowed_payment_method_types,
                    "billing_address": billing_address,
                    "billing_currency": billing_currency,
                    "cancel_url": cancel_url,
                    "confirm": confirm,
                    "custom_fields": custom_fields,
                    "customer": customer,
                    "customer_business_name": customer_business_name,
                    "customization": customization,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "feature_flags": feature_flags,
                    "force_3ds": force_3ds,
                    "mandate_min_amount_inr_paise": mandate_min_amount_inr_paise,
                    "metadata": metadata,
                    "minimal_address": minimal_address,
                    "payment_method_id": payment_method_id,
                    "product_collection_id": product_collection_id,
                    "return_url": return_url,
                    "session_expires_in_minutes": session_expires_in_minutes,
                    "short_link": short_link,
                    "show_saved_payment_methods": show_saved_payment_methods,
                    "subscription_data": subscription_data,
                    "tax_id": tax_id,
                },
                checkout_session_create_params.CheckoutSessionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CheckoutSessionResponse,
        )

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CheckoutSessionStatus:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/checkouts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CheckoutSessionStatus,
        )

    async def expire(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CheckoutSessionStatus:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/checkouts/{id}/expire", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CheckoutSessionStatus,
        )

    async def preview(
        self,
        *,
        product_cart: Iterable[ProductItemReqParam],
        locale: str | Omit = omit,
        allowed_payment_method_types: Optional[List[PaymentMethodTypes]] | Omit = omit,
        billing_address: Optional[CheckoutSessionBillingAddressParam] | Omit = omit,
        billing_currency: Optional[Currency] | Omit = omit,
        cancel_url: Optional[str] | Omit = omit,
        confirm: bool | Omit = omit,
        custom_fields: Optional[Iterable[CustomFieldParam]] | Omit = omit,
        customer: Optional[CustomerRequestParam] | Omit = omit,
        customer_business_name: Optional[str] | Omit = omit,
        customization: CheckoutSessionCustomizationParam | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        feature_flags: CheckoutSessionFlagsParam | Omit = omit,
        force_3ds: Optional[bool] | Omit = omit,
        mandate_min_amount_inr_paise: Optional[int] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        minimal_address: Optional[bool] | Omit = omit,
        payment_method_id: Optional[str] | Omit = omit,
        product_collection_id: Optional[str] | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        session_expires_in_minutes: Optional[int] | Omit = omit,
        short_link: bool | Omit = omit,
        show_saved_payment_methods: bool | Omit = omit,
        subscription_data: Optional[SubscriptionDataParam] | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CheckoutSessionPreviewResponse:
        """Args:
          product_cart: The products of the checkout.

        A cart holds at most 20 of them, one-time and
              subscription products together. An empty cart is valid for the
              product-collection flow, where the customer chooses the product later.

          locale: Shows the translated name, description and unit of the catalog entities in this
              locale. The value must be a code from `GET /locales`, for example `fr`. A field
              with no translation, an unknown code, or no code shows the base text.

              Do not send a text from a localized response back in a create or update request.
              The base text then changes to the translated text.

          allowed_payment_method_types: Customers will never see payment methods that are not in this list. However,
              adding a method here does not guarantee customers will see it. Availability
              still depends on other factors (e.g., customer location, merchant settings).

              Disclaimar: Always provide 'credit' and 'debit' as a fallback. If all payment
              methods are unavailable, checkout session will fail.

          billing_address: Billing address information for the session

          billing_currency: The currency to charge the customer in.

              Adaptive pricing must be enabled for the business. The customer then pays in
              this currency. If you do not set it, the currency comes from the billing
              country.

              If adaptive pricing is disabled, the API discards this field. The currency then
              comes from the product price, or from the billing country.

          cancel_url: The URL to redirect the customer if they cancel or go back from the checkout. If
              not provided, the back button will not be displayed.

          confirm: If confirm is true, all the details will be finalized. If required data is
              missing, an API error is thrown.

          custom_fields: Custom fields to collect from customer during checkout (max 5 fields)

          customer: Customer details for the session

          customer_business_name: Optional business / legal name associated with the tax id. When provided
              together with a valid tax id for a B2B purchase, this name is rendered on the
              invoice instead of the customer's personal name.

          customization: Customization for the checkout session page

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply, in order. Max 20. Cannot be used together with
              discount_code.

          force_3ds: Override merchant default 3DS behaviour for this session

          mandate_min_amount_inr_paise: Override the merchant-level mandate floor (in INR paise) for INR e-mandates on
              Indian-card recurring payments. The mandate amount sent to the processor is
              `max(this_floor, actual_billing_amount)`, so this is effectively the
              customer-facing authorization ceiling whenever billing is lower. When unset, the
              merchant setting applies; when that's also unset, the system default of ₹15,000
              applies.

          metadata: Additional metadata associated with the payment. Defaults to empty if not
              provided.

          minimal_address: If true, only zipcode is required when confirm is true; other address fields
              remain optional

              Default is true when the session uses the single-page flow. Otherwise, default
              is false.

          payment_method_id: Optional payment method ID to use for this checkout session. Only allowed when
              `confirm` is true. If provided, existing customer id must also be provided.

          product_collection_id: Product collection ID for collection-based checkout flow

          return_url: The url to redirect after payment failure or success.

          session_expires_in_minutes: The time in minutes from creation until the checkout session expires. The
              minimum is 15 and the maximum is 1440 (24 hours). The default is 1440. Omit this
              field when `confirm` is true. It does not change the payment deadline. A payment
              can finish after `checkout_session.expired`. Always treat `payment.succeeded` as
              proof of payment.

          short_link: If true, returns a shortened checkout URL. Defaults to false if not specified.

          show_saved_payment_methods: Display saved payment methods of a returning customer False by default

          tax_id: Tax ID for the customer (e.g. VAT number). Requires billing_address with
              country.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/checkouts/preview",
            body=await async_maybe_transform(
                {
                    "product_cart": product_cart,
                    "allowed_payment_method_types": allowed_payment_method_types,
                    "billing_address": billing_address,
                    "billing_currency": billing_currency,
                    "cancel_url": cancel_url,
                    "confirm": confirm,
                    "custom_fields": custom_fields,
                    "customer": customer,
                    "customer_business_name": customer_business_name,
                    "customization": customization,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "feature_flags": feature_flags,
                    "force_3ds": force_3ds,
                    "mandate_min_amount_inr_paise": mandate_min_amount_inr_paise,
                    "metadata": metadata,
                    "minimal_address": minimal_address,
                    "payment_method_id": payment_method_id,
                    "product_collection_id": product_collection_id,
                    "return_url": return_url,
                    "session_expires_in_minutes": session_expires_in_minutes,
                    "short_link": short_link,
                    "show_saved_payment_methods": show_saved_payment_methods,
                    "subscription_data": subscription_data,
                    "tax_id": tax_id,
                },
                checkout_session_preview_params.CheckoutSessionPreviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=await async_maybe_transform(
                    {"locale": locale}, checkout_session_preview_params.CheckoutSessionPreviewParams
                ),
            ),
            cast_to=CheckoutSessionPreviewResponse,
        )


class CheckoutSessionsResourceWithRawResponse:
    def __init__(self, checkout_sessions: CheckoutSessionsResource) -> None:
        self._checkout_sessions = checkout_sessions

        self.create = to_raw_response_wrapper(
            checkout_sessions.create,
        )
        self.retrieve = to_raw_response_wrapper(
            checkout_sessions.retrieve,
        )
        self.expire = to_raw_response_wrapper(
            checkout_sessions.expire,
        )
        self.preview = to_raw_response_wrapper(
            checkout_sessions.preview,
        )


class AsyncCheckoutSessionsResourceWithRawResponse:
    def __init__(self, checkout_sessions: AsyncCheckoutSessionsResource) -> None:
        self._checkout_sessions = checkout_sessions

        self.create = async_to_raw_response_wrapper(
            checkout_sessions.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            checkout_sessions.retrieve,
        )
        self.expire = async_to_raw_response_wrapper(
            checkout_sessions.expire,
        )
        self.preview = async_to_raw_response_wrapper(
            checkout_sessions.preview,
        )


class CheckoutSessionsResourceWithStreamingResponse:
    def __init__(self, checkout_sessions: CheckoutSessionsResource) -> None:
        self._checkout_sessions = checkout_sessions

        self.create = to_streamed_response_wrapper(
            checkout_sessions.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            checkout_sessions.retrieve,
        )
        self.expire = to_streamed_response_wrapper(
            checkout_sessions.expire,
        )
        self.preview = to_streamed_response_wrapper(
            checkout_sessions.preview,
        )


class AsyncCheckoutSessionsResourceWithStreamingResponse:
    def __init__(self, checkout_sessions: AsyncCheckoutSessionsResource) -> None:
        self._checkout_sessions = checkout_sessions

        self.create = async_to_streamed_response_wrapper(
            checkout_sessions.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            checkout_sessions.retrieve,
        )
        self.expire = async_to_streamed_response_wrapper(
            checkout_sessions.expire,
        )
        self.preview = async_to_streamed_response_wrapper(
            checkout_sessions.preview,
        )
