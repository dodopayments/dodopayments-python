# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import List, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import (
    Currency,
    TimeInterval,
    CollectionMethod,
    SubscriptionStatus,
    CancellationFeedback,
    UsageThresholdFailureAction,
    subscription_list_params,
    subscription_charge_params,
    subscription_create_params,
    subscription_update_params,
    subscription_retrieve_params,
    subscription_change_plan_params,
    subscription_start_trial_params,
    subscription_preview_change_plan_params,
    subscription_update_payment_method_params,
    subscription_retrieve_usage_history_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncDefaultPageNumberPagination, AsyncDefaultPageNumberPagination
from .._base_client import AsyncPaginator, make_request_options
from ..types.invoice import Invoice
from ..types.currency import Currency
from ..types.subscription import Subscription
from ..types.time_interval import TimeInterval
from ..types.metadata_param import MetadataParam
from ..types.collection_method import CollectionMethod
from ..types.attach_addon_param import AttachAddonParam
from ..types.subscription_status import SubscriptionStatus
from ..types.payment_method_types import PaymentMethodTypes
from ..types.billing_address_param import BillingAddressParam
from ..types.cancellation_feedback import CancellationFeedback
from ..types.customer_request_param import CustomerRequestParam
from ..types.subscription_list_response import SubscriptionListResponse
from ..types.on_demand_subscription_param import OnDemandSubscriptionParam
from ..types.subscription_charge_response import SubscriptionChargeResponse
from ..types.subscription_create_response import SubscriptionCreateResponse
from ..types.usage_threshold_failure_action import UsageThresholdFailureAction
from ..types.one_time_product_cart_item_param import OneTimeProductCartItemParam
from ..types.subscription_change_plan_response import SubscriptionChangePlanResponse
from ..types.subscription_start_trial_response import SubscriptionStartTrialResponse
from ..types.subscription_preview_change_plan_response import SubscriptionPreviewChangePlanResponse
from ..types.subscription_retrieve_credit_usage_response import SubscriptionRetrieveCreditUsageResponse
from ..types.subscription_update_payment_method_response import SubscriptionUpdatePaymentMethodResponse
from ..types.subscription_retrieve_usage_history_response import SubscriptionRetrieveUsageHistoryResponse

__all__ = ["SubscriptionsResource", "AsyncSubscriptionsResource"]


class SubscriptionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SubscriptionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return SubscriptionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SubscriptionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return SubscriptionsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    def create(
        self,
        *,
        billing: BillingAddressParam,
        customer: CustomerRequestParam,
        product_id: str,
        quantity: int,
        addons: Optional[Iterable[AttachAddonParam]] | Omit = omit,
        allowed_payment_method_types: Optional[List[PaymentMethodTypes]] | Omit = omit,
        billing_currency: Optional[Currency] | Omit = omit,
        customer_business_name: Optional[str] | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        force_3ds: Optional[bool] | Omit = omit,
        mandate_min_amount_inr_paise: Optional[int] | Omit = omit,
        metadata: MetadataParam | Omit = omit,
        on_demand: Optional[OnDemandSubscriptionParam] | Omit = omit,
        one_time_product_cart: Optional[Iterable[OneTimeProductCartItemParam]] | Omit = omit,
        payment_link: Optional[bool] | Omit = omit,
        payment_method_id: Optional[str] | Omit = omit,
        redirect_immediately: bool | Omit = omit,
        require_phone_number: bool | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        short_link: Optional[bool] | Omit = omit,
        show_saved_payment_methods: bool | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        trial_period_days: Optional[int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionCreateResponse:
        """
        Args:
          billing: Billing address information for the subscription

          customer: Customer details for the subscription

          product_id: Unique identifier of the product to subscribe to

          quantity: Number of units to subscribe for. Must be at least 1.

          addons: Attach addons to this subscription

          allowed_payment_method_types: List of payment methods allowed during checkout.

              Customers will **never** see payment methods that are **not** in this list.
              However, adding a method here **does not guarantee** customers will see it.
              Availability still depends on other factors (e.g., customer location, merchant
              settings).

          billing_currency: Fix the currency in which the end customer is billed. If Dodo Payments cannot
              support that currency for this transaction, it will not proceed

          customer_business_name: Optional business / legal name associated with the tax id. When provided
              together with a valid tax id for a B2B purchase, this name is rendered on the
              invoice instead of the customer's personal name.

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply, in order of application. Max 20. Cannot be used
              together with discount_code.

          force_3ds: Override merchant default 3DS behaviour for this subscription

          mandate_min_amount_inr_paise: Override the merchant-level mandate floor (in INR paise) for INR e-mandates on
              Indian-card recurring payments. The mandate amount sent to the processor is
              `max(this_floor, actual_billing_amount)`, so this is effectively the
              customer-facing authorization ceiling whenever billing is lower. When unset, the
              merchant setting applies; when that's also unset, the system default of ₹15,000
              applies.

          metadata: Additional metadata for the subscription Defaults to empty if not specified

          one_time_product_cart: List of one time products that will be bundled with the first payment for this
              subscription

          payment_link: If true, generates a payment link. Defaults to false if not specified.

          payment_method_id: Optional payment method ID to use for this subscription. If provided,
              customer_id must also be provided (via AttachExistingCustomer). The payment
              method will be validated for eligibility with the subscription's currency.

          redirect_immediately: If true, redirects the customer immediately after payment completion False by
              default

          require_phone_number: If true, the customer's phone number is required to create this subscription.
              Typically set alongside `payment_link=true` so merchants can enforce phone
              collection on the hosted payment page. Defaults to false.

          return_url: Optional URL to redirect after successful subscription creation

          short_link: If true, returns a shortened payment link. Defaults to false if not specified.

          show_saved_payment_methods: Display saved payment methods of a returning customer False by default

          tax_id: Tax ID in case the payment is B2B. If tax id validation fails the payment
              creation will fail

          trial_period_days: Optional trial period in days If specified, this value overrides the trial
              period set in the product's price Must be between 0 and 10000 days

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/subscriptions",
            body=maybe_transform(
                {
                    "billing": billing,
                    "customer": customer,
                    "product_id": product_id,
                    "quantity": quantity,
                    "addons": addons,
                    "allowed_payment_method_types": allowed_payment_method_types,
                    "billing_currency": billing_currency,
                    "customer_business_name": customer_business_name,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "force_3ds": force_3ds,
                    "mandate_min_amount_inr_paise": mandate_min_amount_inr_paise,
                    "metadata": metadata,
                    "on_demand": on_demand,
                    "one_time_product_cart": one_time_product_cart,
                    "payment_link": payment_link,
                    "payment_method_id": payment_method_id,
                    "redirect_immediately": redirect_immediately,
                    "require_phone_number": require_phone_number,
                    "return_url": return_url,
                    "short_link": short_link,
                    "show_saved_payment_methods": show_saved_payment_methods,
                    "tax_id": tax_id,
                    "trial_period_days": trial_period_days,
                },
                subscription_create_params.SubscriptionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionCreateResponse,
        )

    def retrieve(
        self,
        subscription_id: str,
        *,
        locale: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Subscription:
        """
        Args:
          locale: Shows the translated name, description and unit of the catalog entities in this
              locale. The value must be a code from `GET /locales`, for example `fr`. A field
              with no translation, an unknown code, or no code shows the base text.

              Do not send a text from a localized response back in a create or update request.
              The base text then changes to the translated text.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._get(
            path_template("/subscriptions/{subscription_id}", subscription_id=subscription_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"locale": locale}, subscription_retrieve_params.SubscriptionRetrieveParams),
            ),
            cast_to=Subscription,
        )

    def update(
        self,
        subscription_id: str,
        *,
        billing: Optional[BillingAddressParam] | Omit = omit,
        cancel_at_next_billing_date: Optional[bool] | Omit = omit,
        cancel_reason: Optional[
            Literal[
                "cancelled_by_customer",
                "cancelled_by_merchant",
                "cancelled_by_merchant_send_dunning",
                "cancelled_by_merchant_grace_period_expired",
                "dodo_team",
            ]
        ]
        | Omit = omit,
        cancellation_comment: Optional[str] | Omit = omit,
        cancellation_feedback: Optional[CancellationFeedback] | Omit = omit,
        credit_entitlement_cart: Optional[Iterable[subscription_update_params.CreditEntitlementCart]] | Omit = omit,
        customer_business_name: Optional[str] | Omit = omit,
        customer_name: Optional[str] | Omit = omit,
        disable_on_demand: Optional[subscription_update_params.DisableOnDemand] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        next_billing_date: Union[str, datetime, None] | Omit = omit,
        pause: Optional[bool] | Omit = omit,
        pause_at_next_billing_date: Optional[bool] | Omit = omit,
        resumes_at: Union[str, datetime, None] | Omit = omit,
        status: Optional[SubscriptionStatus] | Omit = omit,
        subscription_period_count: Optional[int] | Omit = omit,
        subscription_period_interval: Optional[TimeInterval] | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        usage_threshold_amount: Optional[int] | Omit = omit,
        usage_threshold_failure_action: Optional[UsageThresholdFailureAction] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Args:
          cancel_at_next_billing_date: When set, the subscription will remain active until the end of billing period

              An on-demand subscription has no next billing date. For it, `true` fails with
              400, unless the same request sends `disable_on_demand`. `false` removes a
              scheduled cancel. To cancel an on-demand subscription now, send
              `status: cancelled`.

          cancellation_comment: Free-text cancellation comment (only valid when cancelling or scheduling
              cancellation).

          cancellation_feedback: Customer-supplied churn reason (only valid when cancelling or scheduling
              cancellation).

          credit_entitlement_cart: Update credit entitlement cart settings

          customer_business_name: Optional business / legal name associated with the tax id. When provided
              together with a valid tax id for a B2B subscription, this name is rendered on
              the invoice instead of the customer's personal name. Send `null` to explicitly
              clear the business name.

          metadata: Arbitrary key-value metadata. Values can be string, integer, number, or boolean.

          pause: Removed. Use `status: paused` to pause and `status: active` to resume. This
              field always fails with 422, so a caller still on it gets a loud error instead
              of a silent no-op.

          pause_at_next_billing_date: `true` pauses the subscription at `next_billing_date`, the end of the paid
              period. `false` removes the scheduled pause and its resume date. Send it alone,
              or with `resumes_at`.

          resumes_at: The date of the automatic resume. On the resume date, the subscription becomes
              `active` again and starts a new period. `null` removes the date. No field keeps
              the current value.

              Send it with `pause_at_next_billing_date: true`, with `status: paused`, or alone
              for a subscription that is paused or has a scheduled pause.

          status: Set to `cancelled` to cancel the subscription. See `cancel_reason`,
              `cancellation_feedback`, `cancellation_comment`, and
              `cancel_at_next_billing_date` for cancellation options.

              Set to `paused` to pause an active subscription. Set to `active` to resume a
              `paused` subscription. `active` also resumes an `on_hold` subscription that has
              an unpaid pause invoice. This voids that invoice.

              Send `paused` or `active` alone. A request that combines either with any other
              field fails with 422. `cancelled` is not exclusive this way — see
              `cancel_reason` and friends below.

          subscription_period_count: New number of `subscription_period_interval` units the subscription entitlement
              should span. Used together with `subscription_period_interval` to extend the
              subscription period. The resulting period must not be shorter than the current
              one (this endpoint only extends).

          subscription_period_interval: New interval unit for the subscription period. When changing the period, this
              may be supplied alongside `subscription_period_count`; if omitted the existing
              interval is retained.

          usage_threshold_amount: When the unbilled usage reaches this amount, Dodo Payments charges the unbilled
              usage at once. Represented in the lowest denomination of the subscription
              currency. `null` removes the usage threshold. No field keeps the current value.

          usage_threshold_failure_action: The subscription status after a failed threshold payment. The subscription must
              have a usage threshold. No field keeps the current value.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._patch(
            path_template("/subscriptions/{subscription_id}", subscription_id=subscription_id),
            body=maybe_transform(
                {
                    "billing": billing,
                    "cancel_at_next_billing_date": cancel_at_next_billing_date,
                    "cancel_reason": cancel_reason,
                    "cancellation_comment": cancellation_comment,
                    "cancellation_feedback": cancellation_feedback,
                    "credit_entitlement_cart": credit_entitlement_cart,
                    "customer_business_name": customer_business_name,
                    "customer_name": customer_name,
                    "disable_on_demand": disable_on_demand,
                    "metadata": metadata,
                    "next_billing_date": next_billing_date,
                    "pause": pause,
                    "pause_at_next_billing_date": pause_at_next_billing_date,
                    "resumes_at": resumes_at,
                    "status": status,
                    "subscription_period_count": subscription_period_count,
                    "subscription_period_interval": subscription_period_interval,
                    "tax_id": tax_id,
                    "usage_threshold_amount": usage_threshold_amount,
                    "usage_threshold_failure_action": usage_threshold_failure_action,
                },
                subscription_update_params.SubscriptionUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    def list(
        self,
        *,
        billing_country: List[
            Literal[
                "AF",
                "AX",
                "AL",
                "DZ",
                "AS",
                "AD",
                "AO",
                "AI",
                "AQ",
                "AG",
                "AR",
                "AM",
                "AW",
                "AU",
                "AT",
                "AZ",
                "BS",
                "BH",
                "BD",
                "BB",
                "BY",
                "BE",
                "BZ",
                "BJ",
                "BM",
                "BT",
                "BO",
                "BQ",
                "BA",
                "BW",
                "BV",
                "BR",
                "IO",
                "BN",
                "BG",
                "BF",
                "BI",
                "KH",
                "CM",
                "CA",
                "CV",
                "KY",
                "CF",
                "TD",
                "CL",
                "CN",
                "CX",
                "CC",
                "CO",
                "KM",
                "CG",
                "CD",
                "CK",
                "CR",
                "CI",
                "HR",
                "CU",
                "CW",
                "CY",
                "CZ",
                "DK",
                "DJ",
                "DM",
                "DO",
                "EC",
                "EG",
                "SV",
                "GQ",
                "ER",
                "EE",
                "ET",
                "FK",
                "FO",
                "FJ",
                "FI",
                "FR",
                "GF",
                "PF",
                "TF",
                "GA",
                "GM",
                "GE",
                "DE",
                "GH",
                "GI",
                "GR",
                "GL",
                "GD",
                "GP",
                "GU",
                "GT",
                "GG",
                "GN",
                "GW",
                "GY",
                "HT",
                "HM",
                "VA",
                "HN",
                "HK",
                "HU",
                "IS",
                "IN",
                "ID",
                "IR",
                "IQ",
                "IE",
                "IM",
                "IL",
                "IT",
                "JM",
                "JP",
                "JE",
                "JO",
                "KZ",
                "KE",
                "KI",
                "KP",
                "KR",
                "KW",
                "KG",
                "LA",
                "LV",
                "LB",
                "LS",
                "LR",
                "LY",
                "LI",
                "LT",
                "LU",
                "MO",
                "MK",
                "MG",
                "MW",
                "MY",
                "MV",
                "ML",
                "MT",
                "MH",
                "MQ",
                "MR",
                "MU",
                "YT",
                "MX",
                "FM",
                "MD",
                "MC",
                "MN",
                "ME",
                "MS",
                "MA",
                "MZ",
                "MM",
                "NA",
                "NR",
                "NP",
                "NL",
                "NC",
                "NZ",
                "NI",
                "NE",
                "NG",
                "NU",
                "NF",
                "MP",
                "NO",
                "OM",
                "PK",
                "PW",
                "PS",
                "PA",
                "PG",
                "PY",
                "PE",
                "PH",
                "PN",
                "PL",
                "PT",
                "PR",
                "QA",
                "RE",
                "RO",
                "RU",
                "RW",
                "BL",
                "SH",
                "KN",
                "LC",
                "MF",
                "PM",
                "VC",
                "WS",
                "SM",
                "ST",
                "SA",
                "SN",
                "RS",
                "SC",
                "SL",
                "SG",
                "SX",
                "SK",
                "SI",
                "SB",
                "SO",
                "ZA",
                "GS",
                "SS",
                "ES",
                "LK",
                "SD",
                "SR",
                "SJ",
                "SZ",
                "SE",
                "CH",
                "SY",
                "TW",
                "TJ",
                "TZ",
                "TH",
                "TL",
                "TG",
                "TK",
                "TO",
                "TT",
                "TN",
                "TR",
                "TM",
                "TC",
                "TV",
                "UG",
                "UA",
                "AE",
                "GB",
                "UM",
                "US",
                "UY",
                "UZ",
                "VU",
                "VE",
                "VN",
                "VG",
                "VI",
                "WF",
                "EH",
                "YE",
                "ZM",
                "ZW",
            ]
        ]
        | Omit = omit,
        brand_id: str | Omit = omit,
        cancel_at_next_billing_date: bool | Omit = omit,
        created_at_gte: Union[str, datetime] | Omit = omit,
        created_at_lte: Union[str, datetime] | Omit = omit,
        currency: Literal[
            "AED",
            "ALL",
            "AMD",
            "ANG",
            "AOA",
            "ARS",
            "AUD",
            "AWG",
            "AZN",
            "BAM",
            "BBD",
            "BDT",
            "BGN",
            "BHD",
            "BIF",
            "BMD",
            "BND",
            "BOB",
            "BRL",
            "BSD",
            "BWP",
            "BYN",
            "BZD",
            "CAD",
            "CHF",
            "CLP",
            "CNY",
            "COP",
            "CRC",
            "CUP",
            "CVE",
            "CZK",
            "DJF",
            "DKK",
            "DOP",
            "DZD",
            "EGP",
            "ETB",
            "EUR",
            "FJD",
            "FKP",
            "GBP",
            "GEL",
            "GHS",
            "GIP",
            "GMD",
            "GNF",
            "GTQ",
            "GYD",
            "HKD",
            "HNL",
            "HRK",
            "HTG",
            "HUF",
            "IDR",
            "ILS",
            "INR",
            "IQD",
            "JMD",
            "JOD",
            "JPY",
            "KES",
            "KGS",
            "KHR",
            "KMF",
            "KRW",
            "KWD",
            "KYD",
            "KZT",
            "LAK",
            "LBP",
            "LKR",
            "LRD",
            "LSL",
            "LYD",
            "MAD",
            "MDL",
            "MGA",
            "MKD",
            "MMK",
            "MNT",
            "MOP",
            "MRU",
            "MUR",
            "MVR",
            "MWK",
            "MXN",
            "MYR",
            "MZN",
            "NAD",
            "NGN",
            "NIO",
            "NOK",
            "NPR",
            "NZD",
            "OMR",
            "PAB",
            "PEN",
            "PGK",
            "PHP",
            "PKR",
            "PLN",
            "PYG",
            "QAR",
            "RON",
            "RSD",
            "RUB",
            "RWF",
            "SAR",
            "SBD",
            "SCR",
            "SEK",
            "SGD",
            "SHP",
            "SLE",
            "SLL",
            "SOS",
            "SRD",
            "SSP",
            "STN",
            "SVC",
            "SZL",
            "THB",
            "TND",
            "TOP",
            "TRY",
            "TTD",
            "TWD",
            "TZS",
            "UAH",
            "UGX",
            "USD",
            "UYU",
            "UZS",
            "VES",
            "VND",
            "VUV",
            "WST",
            "XAF",
            "XCD",
            "XOF",
            "XPF",
            "YER",
            "ZAR",
            "ZMW",
        ]
        | Omit = omit,
        customer_id: str | Omit = omit,
        in_trial: bool | Omit = omit,
        locale: str | Omit = omit,
        next_billing_date_gte: Union[str, datetime] | Omit = omit,
        next_billing_date_lte: Union[str, datetime] | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        payment_frequency_interval: List[Literal["Day", "Week", "Month", "Year"]] | Omit = omit,
        product_id: str | Omit = omit,
        q: str | Omit = omit,
        recurring_pre_tax_amount_gte: int | Omit = omit,
        recurring_pre_tax_amount_lte: int | Omit = omit,
        sort_by: Literal["created_at", "next_billing_date", "amount"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        status: Literal["pending", "active", "on_hold", "paused", "cancelled", "failed", "expired", "past_due"]
        | Omit = omit,
        statuses: List[SubscriptionStatus] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultPageNumberPagination[SubscriptionListResponse]:
        """Args:
          billing_country: Filter by the billing country.

        Each subscription in the list has one of these
              countries.

          brand_id: filter by Brand id

          cancel_at_next_billing_date: Filter by cancel_at_next_billing_date (subscriptions scheduled for cancellation)

          created_at_gte: Get events after this created time

          created_at_lte: Get events created before this time

          currency: Filter by currency

          customer_id: Filter by customer id

          in_trial:
              Filter by the trial. `true` gives the subscriptions with a trial that runs now:
              `status` is `active` and `trial_end` is after the current time. `false` gives
              all other subscriptions. For a business with a very large number of
              subscriptions, `false` can use all of the time of a list query. Then add a
              filter, for example `created_at_gte`.

          locale: Shows the translated name, description and unit of the catalog entities in this
              locale. The value must be a code from `GET /locales`, for example `fr`. A field
              with no translation, an unknown code, or no code shows the base text.

              Do not send a text from a localized response back in a create or update request.
              The base text then changes to the translated text.

          next_billing_date_gte: Get the subscriptions with a next billing date at or after this time

          next_billing_date_lte: Get the subscriptions with a next billing date at or before this time

          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          payment_frequency_interval: Filter by the payment interval, for example `Month` or `Year`. Each subscription
              in the list has one of these intervals.

          product_id: Filter by product id

          q: Find the subscriptions that contain this text in the subscription id, the
              metadata, or the id, name or email of the customer. The text has 3 to 100
              characters.

          recurring_pre_tax_amount_gte: Get the subscriptions with a `recurring_pre_tax_amount` that is equal to or more
              than this value, in the smallest unit of the subscription currency.

          recurring_pre_tax_amount_lte: Get the subscriptions with a `recurring_pre_tax_amount` that is equal to or less
              than this value, in the smallest unit of the subscription currency.

          sort_by: The field that sets the order of the list. The default is `created_at`. `amount`
              compares `recurring_pre_tax_amount`, and it needs a `currency` filter.
              Subscriptions with the same value are in `created_at` order, then in
              `subscription_id` order. These orders also follow `sort_order`.

          sort_order: The direction of the sort. The default is `desc`.

          status: Filter by status

          statuses: Filter by more than one status. Each subscription in the list has one of these
              statuses. With `status`, each subscription must also have that status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/subscriptions",
            page=SyncDefaultPageNumberPagination[SubscriptionListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "billing_country": billing_country,
                        "brand_id": brand_id,
                        "cancel_at_next_billing_date": cancel_at_next_billing_date,
                        "created_at_gte": created_at_gte,
                        "created_at_lte": created_at_lte,
                        "currency": currency,
                        "customer_id": customer_id,
                        "in_trial": in_trial,
                        "locale": locale,
                        "next_billing_date_gte": next_billing_date_gte,
                        "next_billing_date_lte": next_billing_date_lte,
                        "page_number": page_number,
                        "page_size": page_size,
                        "payment_frequency_interval": payment_frequency_interval,
                        "product_id": product_id,
                        "q": q,
                        "recurring_pre_tax_amount_gte": recurring_pre_tax_amount_gte,
                        "recurring_pre_tax_amount_lte": recurring_pre_tax_amount_lte,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "status": status,
                        "statuses": statuses,
                    },
                    subscription_list_params.SubscriptionListParams,
                ),
            ),
            model=SubscriptionListResponse,
        )

    def cancel_change_plan(
        self,
        subscription_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/subscriptions/{subscription_id}/change-plan/scheduled", subscription_id=subscription_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def change_plan(
        self,
        subscription_id: str,
        *,
        product_id: str,
        proration_billing_mode: Literal[
            "prorated_immediately",
            "full_immediately",
            "difference_immediately",
            "do_not_bill",
            "prorated_immediately_keep_cycle",
        ],
        quantity: int,
        adaptive_currency_fees_inclusive: Optional[bool] | Omit = omit,
        addons: Optional[Iterable[AttachAddonParam]] | Omit = omit,
        cancel_older_payment_link: bool | Omit = omit,
        cancel_scheduled_change_plan: bool | Omit = omit,
        collect_via_payment_link: bool | Omit = omit,
        credit: Optional[Literal["customer_balance", "refund"]] | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        effective_at: Literal["immediately", "next_billing_date"] | Omit = omit,
        invoice: Optional[subscription_change_plan_params.Invoice] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        on_payment_failure: Optional[Literal["prevent_change", "apply_change"]] | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionChangePlanResponse:
        """
        Args:
          product_id: Unique identifier of the product to subscribe to

          proration_billing_mode: Proration Billing Mode

          quantity: Number of units to subscribe for. Must be at least 1.

          adaptive_currency_fees_inclusive: Whether adaptive currency fees should be included in the price (true) or added
              on top (false). If not specified, uses the subscription's stored setting.

          addons: Addons for the new plan. Note : Leaving this empty would remove any existing
              addons

          cancel_older_payment_link: Cancel the payment link of a pending plan change, so that this change can
              replace it.

              The link is cancelled only if the customer has not started to pay. A paid or
              in-progress payment gives a `409`. A failed cancel gives a `503`, and a retry is
              safe.

              The request is validated before the cancel. A later failure, for example an
              amount below the minimum, leaves the subscription on its current plan with no
              open link. A retry is safe.

              The preview route shares this request body and ignores this field.

          cancel_scheduled_change_plan: Replace a scheduled plan change with this one.

              The scheduled change is cancelled by the transaction that applies this change. A
              change that never applies leaves the schedule in place.

              `effective_at: next_billing_date` is allowed. The new schedule then replaces the
              old one in the request transaction.

              A pending plan change still gets a `409`. This field does not affect it.

              The preview route shares this request body, so a preview that sets this field
              also passes the scheduled-change `409`.

          collect_via_payment_link: Collect the plan-change amount with a payment link. The customer then pays on a
              checkout page.

              The business needs the `allow_plan_change_via_payment_link` capability. The
              request needs `effective_at: immediately`. The request also needs
              `on_payment_failure: prevent_change`.

              The preview route shares this request body and ignores this field.

          credit: Where a downgrade credit goes. Only invoice-led subscriptions read it. The
              default is `customer_balance`.

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply to the new plan. Max 20. Cannot be used together
              with discount_code. If provided, replaces any existing discount codes. Empty
              array removes all discounts. If not provided (None), existing discounts with
              preserve_on_plan_change=true are preserved.

          effective_at: When to apply the plan change.

              - `immediately` (default): Apply the plan change right away
              - `next_billing_date`: Schedule the change for the next billing date

          invoice: The invoice of a plan change billed now. Only invoice-led subscriptions read it.

          metadata: Metadata for the payment. If not passed, the metadata of the subscription will
              be taken

          on_payment_failure: Controls behavior when the plan change payment fails.

              - `prevent_change`: Keep subscription on current plan until payment succeeds
              - `apply_change` (default): Apply plan change immediately regardless of payment
                outcome

              With `effective_at: next_billing_date`, the plan change payment replaces the
              renewal payment. If that payment fails with `prevent_change`, the plan change is
              cancelled. The subscription then renews on the current plan, with the usual
              payment retries.

              If not specified, uses the business-level default setting.

          return_url: The URL that receives the customer after they pay the payment link. Needs
              `collect_via_payment_link: true`. Without it, the request gets a `422`. A change
              that collects no money issues no link and does not use the URL. The preview
              route validates this field but does not use it.

              The redirect adds `subscription_id`, `payment_id` and `status`. The `status`
              value is the status of the plan-change payment. It is not the status of the
              subscription. When that payment fails, the subscription stays active on its
              current plan. To try again, call this endpoint again to get a new link. The new
              plan can apply after the redirect, when the payment webhook arrives.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._post(
            path_template("/subscriptions/{subscription_id}/change-plan", subscription_id=subscription_id),
            body=maybe_transform(
                {
                    "product_id": product_id,
                    "proration_billing_mode": proration_billing_mode,
                    "quantity": quantity,
                    "adaptive_currency_fees_inclusive": adaptive_currency_fees_inclusive,
                    "addons": addons,
                    "cancel_older_payment_link": cancel_older_payment_link,
                    "cancel_scheduled_change_plan": cancel_scheduled_change_plan,
                    "collect_via_payment_link": collect_via_payment_link,
                    "credit": credit,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "effective_at": effective_at,
                    "invoice": invoice,
                    "metadata": metadata,
                    "on_payment_failure": on_payment_failure,
                    "return_url": return_url,
                },
                subscription_change_plan_params.SubscriptionChangePlanParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionChangePlanResponse,
        )

    def charge(
        self,
        subscription_id: str,
        *,
        product_price: int,
        adaptive_currency_fees_inclusive: Optional[bool] | Omit = omit,
        customer_balance_config: Optional[subscription_charge_params.CustomerBalanceConfig] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        product_currency: Optional[Currency] | Omit = omit,
        product_description: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionChargeResponse:
        """Args:
          product_price: The product price.

        Represented in the lowest denomination of the currency (e.g.,
              cents for USD). For example, to charge $1.00, pass `100`.

          adaptive_currency_fees_inclusive: Whether adaptive currency fees should be included in the product_price (true) or
              added on top (false). This field is ignored if adaptive pricing is not enabled
              for the business.

          customer_balance_config: Specify how customer balance is used for the payment

          metadata: Metadata for the payment. If not passed, the metadata of the subscription will
              be taken

          product_currency: Optional currency of the product price. If not specified, defaults to the
              currency of the product.

          product_description: Optional product description override for billing and line items. If not
              specified, the stored description of the product will be used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._post(
            path_template("/subscriptions/{subscription_id}/charge", subscription_id=subscription_id),
            body=maybe_transform(
                {
                    "product_price": product_price,
                    "adaptive_currency_fees_inclusive": adaptive_currency_fees_inclusive,
                    "customer_balance_config": customer_balance_config,
                    "metadata": metadata,
                    "product_currency": product_currency,
                    "product_description": product_description,
                },
                subscription_charge_params.SubscriptionChargeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionChargeResponse,
        )

    def preview_change_plan(
        self,
        subscription_id: str,
        *,
        product_id: str,
        proration_billing_mode: Literal[
            "prorated_immediately",
            "full_immediately",
            "difference_immediately",
            "do_not_bill",
            "prorated_immediately_keep_cycle",
        ],
        quantity: int,
        adaptive_currency_fees_inclusive: Optional[bool] | Omit = omit,
        addons: Optional[Iterable[AttachAddonParam]] | Omit = omit,
        cancel_older_payment_link: bool | Omit = omit,
        cancel_scheduled_change_plan: bool | Omit = omit,
        collect_via_payment_link: bool | Omit = omit,
        credit: Optional[Literal["customer_balance", "refund"]] | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        effective_at: Literal["immediately", "next_billing_date"] | Omit = omit,
        invoice: Optional[subscription_preview_change_plan_params.Invoice] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        on_payment_failure: Optional[Literal["prevent_change", "apply_change"]] | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionPreviewChangePlanResponse:
        """
        Args:
          product_id: Unique identifier of the product to subscribe to

          proration_billing_mode: Proration Billing Mode

          quantity: Number of units to subscribe for. Must be at least 1.

          adaptive_currency_fees_inclusive: Whether adaptive currency fees should be included in the price (true) or added
              on top (false). If not specified, uses the subscription's stored setting.

          addons: Addons for the new plan. Note : Leaving this empty would remove any existing
              addons

          cancel_older_payment_link: Cancel the payment link of a pending plan change, so that this change can
              replace it.

              The link is cancelled only if the customer has not started to pay. A paid or
              in-progress payment gives a `409`. A failed cancel gives a `503`, and a retry is
              safe.

              The request is validated before the cancel. A later failure, for example an
              amount below the minimum, leaves the subscription on its current plan with no
              open link. A retry is safe.

              The preview route shares this request body and ignores this field.

          cancel_scheduled_change_plan: Replace a scheduled plan change with this one.

              The scheduled change is cancelled by the transaction that applies this change. A
              change that never applies leaves the schedule in place.

              `effective_at: next_billing_date` is allowed. The new schedule then replaces the
              old one in the request transaction.

              A pending plan change still gets a `409`. This field does not affect it.

              The preview route shares this request body, so a preview that sets this field
              also passes the scheduled-change `409`.

          collect_via_payment_link: Collect the plan-change amount with a payment link. The customer then pays on a
              checkout page.

              The business needs the `allow_plan_change_via_payment_link` capability. The
              request needs `effective_at: immediately`. The request also needs
              `on_payment_failure: prevent_change`.

              The preview route shares this request body and ignores this field.

          credit: Where a downgrade credit goes. Only invoice-led subscriptions read it. The
              default is `customer_balance`.

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply to the new plan. Max 20. Cannot be used together
              with discount_code. If provided, replaces any existing discount codes. Empty
              array removes all discounts. If not provided (None), existing discounts with
              preserve_on_plan_change=true are preserved.

          effective_at: When to apply the plan change.

              - `immediately` (default): Apply the plan change right away
              - `next_billing_date`: Schedule the change for the next billing date

          invoice: The invoice of a plan change billed now. Only invoice-led subscriptions read it.

          metadata: Metadata for the payment. If not passed, the metadata of the subscription will
              be taken

          on_payment_failure: Controls behavior when the plan change payment fails.

              - `prevent_change`: Keep subscription on current plan until payment succeeds
              - `apply_change` (default): Apply plan change immediately regardless of payment
                outcome

              With `effective_at: next_billing_date`, the plan change payment replaces the
              renewal payment. If that payment fails with `prevent_change`, the plan change is
              cancelled. The subscription then renews on the current plan, with the usual
              payment retries.

              If not specified, uses the business-level default setting.

          return_url: The URL that receives the customer after they pay the payment link. Needs
              `collect_via_payment_link: true`. Without it, the request gets a `422`. A change
              that collects no money issues no link and does not use the URL. The preview
              route validates this field but does not use it.

              The redirect adds `subscription_id`, `payment_id` and `status`. The `status`
              value is the status of the plan-change payment. It is not the status of the
              subscription. When that payment fails, the subscription stays active on its
              current plan. To try again, call this endpoint again to get a new link. The new
              plan can apply after the redirect, when the payment webhook arrives.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._post(
            path_template("/subscriptions/{subscription_id}/change-plan/preview", subscription_id=subscription_id),
            body=maybe_transform(
                {
                    "product_id": product_id,
                    "proration_billing_mode": proration_billing_mode,
                    "quantity": quantity,
                    "adaptive_currency_fees_inclusive": adaptive_currency_fees_inclusive,
                    "addons": addons,
                    "cancel_older_payment_link": cancel_older_payment_link,
                    "cancel_scheduled_change_plan": cancel_scheduled_change_plan,
                    "collect_via_payment_link": collect_via_payment_link,
                    "credit": credit,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "effective_at": effective_at,
                    "invoice": invoice,
                    "metadata": metadata,
                    "on_payment_failure": on_payment_failure,
                    "return_url": return_url,
                },
                subscription_preview_change_plan_params.SubscriptionPreviewChangePlanParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionPreviewChangePlanResponse,
        )

    def retrieve_credit_usage(
        self,
        subscription_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubscriptionRetrieveCreditUsageResponse:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._get(
            path_template("/subscriptions/{subscription_id}/credit-usage", subscription_id=subscription_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SubscriptionRetrieveCreditUsageResponse,
        )

    def retrieve_upcoming_invoice(
        self,
        subscription_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Invoice:
        """Prices the next cycle invoice of an invoice-led subscription.

        The invoice ID in
        the response is not stored, so the response has no allowed actions and no
        editable fields.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._get(
            path_template("/subscriptions/{subscription_id}/upcoming-invoice", subscription_id=subscription_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Invoice,
        )

    def retrieve_usage_history(
        self,
        subscription_id: str,
        *,
        end_date: Union[str, datetime, None] | Omit = omit,
        meter_id: Optional[str] | Omit = omit,
        page_number: Optional[int] | Omit = omit,
        page_size: Optional[int] | Omit = omit,
        start_date: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse]:
        """
        Get detailed usage history for a subscription that includes usage-based billing
        (metered components). This endpoint provides insights into customer usage
        patterns and billing calculations over time.

        ## What You'll Get:

        - **Billing periods**: Each item represents a billing cycle with start and end
          dates
        - **Meter usage**: Detailed breakdown of usage for each meter configured on the
          subscription
        - **Usage calculations**: Total units consumed, free threshold units, and
          chargeable units
        - **Historical tracking**: Complete audit trail of usage-based charges

        ## Use Cases:

        - **Customer support**: Investigate billing questions and usage discrepancies
        - **Usage analytics**: Analyze customer consumption patterns over time
        - **Billing transparency**: Provide customers with detailed usage breakdowns
        - **Revenue optimization**: Identify usage trends to optimize pricing strategies

        ## Filtering Options:

        - **Date range filtering**: Get usage history for specific time periods
        - **Meter-specific filtering**: Focus on usage for a particular meter
        - **Pagination**: Navigate through large usage histories efficiently

        ## Important Notes:

        - Only returns data for subscriptions with usage-based (metered) components
        - Usage history is organized by billing periods (subscription cycles)
        - Free threshold units are calculated and displayed separately from chargeable
          units
        - Historical data is preserved even if meter configurations change

        ## Example Query Patterns:

        - Get last 3 months:
          `?start_date=2024-01-01T00:00:00Z&end_date=2024-03-31T23:59:59Z`
        - Filter by meter: `?meter_id=mtr_api_requests`
        - Paginate results: `?page_size=20&page_number=1`
        - Recent usage: `?start_date=2024-03-01T00:00:00Z` (from March 1st to now)

        Args:
          end_date: Filter by end date (inclusive)

          meter_id: Filter by specific meter ID

          page_number: Page number (default: 0)

          page_size: Page size (default: 10, max: 100)

          start_date: Filter by start date (inclusive)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._get_api_list(
            path_template("/subscriptions/{subscription_id}/usage-history", subscription_id=subscription_id),
            page=SyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "end_date": end_date,
                        "meter_id": meter_id,
                        "page_number": page_number,
                        "page_size": page_size,
                        "start_date": start_date,
                    },
                    subscription_retrieve_usage_history_params.SubscriptionRetrieveUsageHistoryParams,
                ),
            ),
            model=SubscriptionRetrieveUsageHistoryResponse,
        )

    def start_trial(
        self,
        *,
        collection_method: CollectionMethod,
        currency: Currency,
        customer_id: str,
        product_id: str,
        billing_address: Optional[subscription_start_trial_params.BillingAddress] | Omit = omit,
        payment_method_id: Optional[str] | Omit = omit,
        payment_terms: Optional[subscription_start_trial_params.PaymentTerms] | Omit = omit,
        quantity: int | Omit = omit,
        review_required: bool | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        trial_period_days: Optional[int] | Omit = omit,
        api_idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionStartTrialResponse:
        """Creates an invoice-led subscription and a first invoice for the trial.

        A free
        trial gets a paid $0 invoice. A paid trial gets an open invoice for the trial
        fee, and the subscription starts when the customer pays it. The first invoice
        after the trial bills the full price at `trial_ends_at`.

        Args:
          product_id: A recurring product.

          billing_address: The billing address of an invoice request.

          payment_method_id: A saved card of the customer. Automatic charge needs it.

          payment_terms: The terms of the trial fee invoice and of the invoices after the trial.

          review_required: `true` keeps each renewal draft for review before it finalises.

          trial_period_days: 1 to 730 days. When this is not set, the product trial applies and the trial
              misuse check runs.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": api_idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/billing/subscriptions",
            body=maybe_transform(
                {
                    "collection_method": collection_method,
                    "currency": currency,
                    "customer_id": customer_id,
                    "product_id": product_id,
                    "billing_address": billing_address,
                    "payment_method_id": payment_method_id,
                    "payment_terms": payment_terms,
                    "quantity": quantity,
                    "review_required": review_required,
                    "tax_id": tax_id,
                    "trial_period_days": trial_period_days,
                },
                subscription_start_trial_params.SubscriptionStartTrialParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionStartTrialResponse,
        )

    def update_payment_method(
        self,
        subscription_id: str,
        *,
        payment_method: subscription_update_payment_method_params.PaymentMethod,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionUpdatePaymentMethodResponse:
        """
        For an invoice-led subscription, billing charges the open invoices after the
        change, so the response has no payment.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._post(
            path_template("/subscriptions/{subscription_id}/update-payment-method", subscription_id=subscription_id),
            body=maybe_transform(
                payment_method, subscription_update_payment_method_params.SubscriptionUpdatePaymentMethodParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionUpdatePaymentMethodResponse,
        )


class AsyncSubscriptionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSubscriptionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSubscriptionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSubscriptionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncSubscriptionsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    async def create(
        self,
        *,
        billing: BillingAddressParam,
        customer: CustomerRequestParam,
        product_id: str,
        quantity: int,
        addons: Optional[Iterable[AttachAddonParam]] | Omit = omit,
        allowed_payment_method_types: Optional[List[PaymentMethodTypes]] | Omit = omit,
        billing_currency: Optional[Currency] | Omit = omit,
        customer_business_name: Optional[str] | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        force_3ds: Optional[bool] | Omit = omit,
        mandate_min_amount_inr_paise: Optional[int] | Omit = omit,
        metadata: MetadataParam | Omit = omit,
        on_demand: Optional[OnDemandSubscriptionParam] | Omit = omit,
        one_time_product_cart: Optional[Iterable[OneTimeProductCartItemParam]] | Omit = omit,
        payment_link: Optional[bool] | Omit = omit,
        payment_method_id: Optional[str] | Omit = omit,
        redirect_immediately: bool | Omit = omit,
        require_phone_number: bool | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        short_link: Optional[bool] | Omit = omit,
        show_saved_payment_methods: bool | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        trial_period_days: Optional[int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionCreateResponse:
        """
        Args:
          billing: Billing address information for the subscription

          customer: Customer details for the subscription

          product_id: Unique identifier of the product to subscribe to

          quantity: Number of units to subscribe for. Must be at least 1.

          addons: Attach addons to this subscription

          allowed_payment_method_types: List of payment methods allowed during checkout.

              Customers will **never** see payment methods that are **not** in this list.
              However, adding a method here **does not guarantee** customers will see it.
              Availability still depends on other factors (e.g., customer location, merchant
              settings).

          billing_currency: Fix the currency in which the end customer is billed. If Dodo Payments cannot
              support that currency for this transaction, it will not proceed

          customer_business_name: Optional business / legal name associated with the tax id. When provided
              together with a valid tax id for a B2B purchase, this name is rendered on the
              invoice instead of the customer's personal name.

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply, in order of application. Max 20. Cannot be used
              together with discount_code.

          force_3ds: Override merchant default 3DS behaviour for this subscription

          mandate_min_amount_inr_paise: Override the merchant-level mandate floor (in INR paise) for INR e-mandates on
              Indian-card recurring payments. The mandate amount sent to the processor is
              `max(this_floor, actual_billing_amount)`, so this is effectively the
              customer-facing authorization ceiling whenever billing is lower. When unset, the
              merchant setting applies; when that's also unset, the system default of ₹15,000
              applies.

          metadata: Additional metadata for the subscription Defaults to empty if not specified

          one_time_product_cart: List of one time products that will be bundled with the first payment for this
              subscription

          payment_link: If true, generates a payment link. Defaults to false if not specified.

          payment_method_id: Optional payment method ID to use for this subscription. If provided,
              customer_id must also be provided (via AttachExistingCustomer). The payment
              method will be validated for eligibility with the subscription's currency.

          redirect_immediately: If true, redirects the customer immediately after payment completion False by
              default

          require_phone_number: If true, the customer's phone number is required to create this subscription.
              Typically set alongside `payment_link=true` so merchants can enforce phone
              collection on the hosted payment page. Defaults to false.

          return_url: Optional URL to redirect after successful subscription creation

          short_link: If true, returns a shortened payment link. Defaults to false if not specified.

          show_saved_payment_methods: Display saved payment methods of a returning customer False by default

          tax_id: Tax ID in case the payment is B2B. If tax id validation fails the payment
              creation will fail

          trial_period_days: Optional trial period in days If specified, this value overrides the trial
              period set in the product's price Must be between 0 and 10000 days

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/subscriptions",
            body=await async_maybe_transform(
                {
                    "billing": billing,
                    "customer": customer,
                    "product_id": product_id,
                    "quantity": quantity,
                    "addons": addons,
                    "allowed_payment_method_types": allowed_payment_method_types,
                    "billing_currency": billing_currency,
                    "customer_business_name": customer_business_name,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "force_3ds": force_3ds,
                    "mandate_min_amount_inr_paise": mandate_min_amount_inr_paise,
                    "metadata": metadata,
                    "on_demand": on_demand,
                    "one_time_product_cart": one_time_product_cart,
                    "payment_link": payment_link,
                    "payment_method_id": payment_method_id,
                    "redirect_immediately": redirect_immediately,
                    "require_phone_number": require_phone_number,
                    "return_url": return_url,
                    "short_link": short_link,
                    "show_saved_payment_methods": show_saved_payment_methods,
                    "tax_id": tax_id,
                    "trial_period_days": trial_period_days,
                },
                subscription_create_params.SubscriptionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionCreateResponse,
        )

    async def retrieve(
        self,
        subscription_id: str,
        *,
        locale: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Subscription:
        """
        Args:
          locale: Shows the translated name, description and unit of the catalog entities in this
              locale. The value must be a code from `GET /locales`, for example `fr`. A field
              with no translation, an unknown code, or no code shows the base text.

              Do not send a text from a localized response back in a create or update request.
              The base text then changes to the translated text.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return await self._get(
            path_template("/subscriptions/{subscription_id}", subscription_id=subscription_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"locale": locale}, subscription_retrieve_params.SubscriptionRetrieveParams
                ),
            ),
            cast_to=Subscription,
        )

    async def update(
        self,
        subscription_id: str,
        *,
        billing: Optional[BillingAddressParam] | Omit = omit,
        cancel_at_next_billing_date: Optional[bool] | Omit = omit,
        cancel_reason: Optional[
            Literal[
                "cancelled_by_customer",
                "cancelled_by_merchant",
                "cancelled_by_merchant_send_dunning",
                "cancelled_by_merchant_grace_period_expired",
                "dodo_team",
            ]
        ]
        | Omit = omit,
        cancellation_comment: Optional[str] | Omit = omit,
        cancellation_feedback: Optional[CancellationFeedback] | Omit = omit,
        credit_entitlement_cart: Optional[Iterable[subscription_update_params.CreditEntitlementCart]] | Omit = omit,
        customer_business_name: Optional[str] | Omit = omit,
        customer_name: Optional[str] | Omit = omit,
        disable_on_demand: Optional[subscription_update_params.DisableOnDemand] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        next_billing_date: Union[str, datetime, None] | Omit = omit,
        pause: Optional[bool] | Omit = omit,
        pause_at_next_billing_date: Optional[bool] | Omit = omit,
        resumes_at: Union[str, datetime, None] | Omit = omit,
        status: Optional[SubscriptionStatus] | Omit = omit,
        subscription_period_count: Optional[int] | Omit = omit,
        subscription_period_interval: Optional[TimeInterval] | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        usage_threshold_amount: Optional[int] | Omit = omit,
        usage_threshold_failure_action: Optional[UsageThresholdFailureAction] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Args:
          cancel_at_next_billing_date: When set, the subscription will remain active until the end of billing period

              An on-demand subscription has no next billing date. For it, `true` fails with
              400, unless the same request sends `disable_on_demand`. `false` removes a
              scheduled cancel. To cancel an on-demand subscription now, send
              `status: cancelled`.

          cancellation_comment: Free-text cancellation comment (only valid when cancelling or scheduling
              cancellation).

          cancellation_feedback: Customer-supplied churn reason (only valid when cancelling or scheduling
              cancellation).

          credit_entitlement_cart: Update credit entitlement cart settings

          customer_business_name: Optional business / legal name associated with the tax id. When provided
              together with a valid tax id for a B2B subscription, this name is rendered on
              the invoice instead of the customer's personal name. Send `null` to explicitly
              clear the business name.

          metadata: Arbitrary key-value metadata. Values can be string, integer, number, or boolean.

          pause: Removed. Use `status: paused` to pause and `status: active` to resume. This
              field always fails with 422, so a caller still on it gets a loud error instead
              of a silent no-op.

          pause_at_next_billing_date: `true` pauses the subscription at `next_billing_date`, the end of the paid
              period. `false` removes the scheduled pause and its resume date. Send it alone,
              or with `resumes_at`.

          resumes_at: The date of the automatic resume. On the resume date, the subscription becomes
              `active` again and starts a new period. `null` removes the date. No field keeps
              the current value.

              Send it with `pause_at_next_billing_date: true`, with `status: paused`, or alone
              for a subscription that is paused or has a scheduled pause.

          status: Set to `cancelled` to cancel the subscription. See `cancel_reason`,
              `cancellation_feedback`, `cancellation_comment`, and
              `cancel_at_next_billing_date` for cancellation options.

              Set to `paused` to pause an active subscription. Set to `active` to resume a
              `paused` subscription. `active` also resumes an `on_hold` subscription that has
              an unpaid pause invoice. This voids that invoice.

              Send `paused` or `active` alone. A request that combines either with any other
              field fails with 422. `cancelled` is not exclusive this way — see
              `cancel_reason` and friends below.

          subscription_period_count: New number of `subscription_period_interval` units the subscription entitlement
              should span. Used together with `subscription_period_interval` to extend the
              subscription period. The resulting period must not be shorter than the current
              one (this endpoint only extends).

          subscription_period_interval: New interval unit for the subscription period. When changing the period, this
              may be supplied alongside `subscription_period_count`; if omitted the existing
              interval is retained.

          usage_threshold_amount: When the unbilled usage reaches this amount, Dodo Payments charges the unbilled
              usage at once. Represented in the lowest denomination of the subscription
              currency. `null` removes the usage threshold. No field keeps the current value.

          usage_threshold_failure_action: The subscription status after a failed threshold payment. The subscription must
              have a usage threshold. No field keeps the current value.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return await self._patch(
            path_template("/subscriptions/{subscription_id}", subscription_id=subscription_id),
            body=await async_maybe_transform(
                {
                    "billing": billing,
                    "cancel_at_next_billing_date": cancel_at_next_billing_date,
                    "cancel_reason": cancel_reason,
                    "cancellation_comment": cancellation_comment,
                    "cancellation_feedback": cancellation_feedback,
                    "credit_entitlement_cart": credit_entitlement_cart,
                    "customer_business_name": customer_business_name,
                    "customer_name": customer_name,
                    "disable_on_demand": disable_on_demand,
                    "metadata": metadata,
                    "next_billing_date": next_billing_date,
                    "pause": pause,
                    "pause_at_next_billing_date": pause_at_next_billing_date,
                    "resumes_at": resumes_at,
                    "status": status,
                    "subscription_period_count": subscription_period_count,
                    "subscription_period_interval": subscription_period_interval,
                    "tax_id": tax_id,
                    "usage_threshold_amount": usage_threshold_amount,
                    "usage_threshold_failure_action": usage_threshold_failure_action,
                },
                subscription_update_params.SubscriptionUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    def list(
        self,
        *,
        billing_country: List[
            Literal[
                "AF",
                "AX",
                "AL",
                "DZ",
                "AS",
                "AD",
                "AO",
                "AI",
                "AQ",
                "AG",
                "AR",
                "AM",
                "AW",
                "AU",
                "AT",
                "AZ",
                "BS",
                "BH",
                "BD",
                "BB",
                "BY",
                "BE",
                "BZ",
                "BJ",
                "BM",
                "BT",
                "BO",
                "BQ",
                "BA",
                "BW",
                "BV",
                "BR",
                "IO",
                "BN",
                "BG",
                "BF",
                "BI",
                "KH",
                "CM",
                "CA",
                "CV",
                "KY",
                "CF",
                "TD",
                "CL",
                "CN",
                "CX",
                "CC",
                "CO",
                "KM",
                "CG",
                "CD",
                "CK",
                "CR",
                "CI",
                "HR",
                "CU",
                "CW",
                "CY",
                "CZ",
                "DK",
                "DJ",
                "DM",
                "DO",
                "EC",
                "EG",
                "SV",
                "GQ",
                "ER",
                "EE",
                "ET",
                "FK",
                "FO",
                "FJ",
                "FI",
                "FR",
                "GF",
                "PF",
                "TF",
                "GA",
                "GM",
                "GE",
                "DE",
                "GH",
                "GI",
                "GR",
                "GL",
                "GD",
                "GP",
                "GU",
                "GT",
                "GG",
                "GN",
                "GW",
                "GY",
                "HT",
                "HM",
                "VA",
                "HN",
                "HK",
                "HU",
                "IS",
                "IN",
                "ID",
                "IR",
                "IQ",
                "IE",
                "IM",
                "IL",
                "IT",
                "JM",
                "JP",
                "JE",
                "JO",
                "KZ",
                "KE",
                "KI",
                "KP",
                "KR",
                "KW",
                "KG",
                "LA",
                "LV",
                "LB",
                "LS",
                "LR",
                "LY",
                "LI",
                "LT",
                "LU",
                "MO",
                "MK",
                "MG",
                "MW",
                "MY",
                "MV",
                "ML",
                "MT",
                "MH",
                "MQ",
                "MR",
                "MU",
                "YT",
                "MX",
                "FM",
                "MD",
                "MC",
                "MN",
                "ME",
                "MS",
                "MA",
                "MZ",
                "MM",
                "NA",
                "NR",
                "NP",
                "NL",
                "NC",
                "NZ",
                "NI",
                "NE",
                "NG",
                "NU",
                "NF",
                "MP",
                "NO",
                "OM",
                "PK",
                "PW",
                "PS",
                "PA",
                "PG",
                "PY",
                "PE",
                "PH",
                "PN",
                "PL",
                "PT",
                "PR",
                "QA",
                "RE",
                "RO",
                "RU",
                "RW",
                "BL",
                "SH",
                "KN",
                "LC",
                "MF",
                "PM",
                "VC",
                "WS",
                "SM",
                "ST",
                "SA",
                "SN",
                "RS",
                "SC",
                "SL",
                "SG",
                "SX",
                "SK",
                "SI",
                "SB",
                "SO",
                "ZA",
                "GS",
                "SS",
                "ES",
                "LK",
                "SD",
                "SR",
                "SJ",
                "SZ",
                "SE",
                "CH",
                "SY",
                "TW",
                "TJ",
                "TZ",
                "TH",
                "TL",
                "TG",
                "TK",
                "TO",
                "TT",
                "TN",
                "TR",
                "TM",
                "TC",
                "TV",
                "UG",
                "UA",
                "AE",
                "GB",
                "UM",
                "US",
                "UY",
                "UZ",
                "VU",
                "VE",
                "VN",
                "VG",
                "VI",
                "WF",
                "EH",
                "YE",
                "ZM",
                "ZW",
            ]
        ]
        | Omit = omit,
        brand_id: str | Omit = omit,
        cancel_at_next_billing_date: bool | Omit = omit,
        created_at_gte: Union[str, datetime] | Omit = omit,
        created_at_lte: Union[str, datetime] | Omit = omit,
        currency: Literal[
            "AED",
            "ALL",
            "AMD",
            "ANG",
            "AOA",
            "ARS",
            "AUD",
            "AWG",
            "AZN",
            "BAM",
            "BBD",
            "BDT",
            "BGN",
            "BHD",
            "BIF",
            "BMD",
            "BND",
            "BOB",
            "BRL",
            "BSD",
            "BWP",
            "BYN",
            "BZD",
            "CAD",
            "CHF",
            "CLP",
            "CNY",
            "COP",
            "CRC",
            "CUP",
            "CVE",
            "CZK",
            "DJF",
            "DKK",
            "DOP",
            "DZD",
            "EGP",
            "ETB",
            "EUR",
            "FJD",
            "FKP",
            "GBP",
            "GEL",
            "GHS",
            "GIP",
            "GMD",
            "GNF",
            "GTQ",
            "GYD",
            "HKD",
            "HNL",
            "HRK",
            "HTG",
            "HUF",
            "IDR",
            "ILS",
            "INR",
            "IQD",
            "JMD",
            "JOD",
            "JPY",
            "KES",
            "KGS",
            "KHR",
            "KMF",
            "KRW",
            "KWD",
            "KYD",
            "KZT",
            "LAK",
            "LBP",
            "LKR",
            "LRD",
            "LSL",
            "LYD",
            "MAD",
            "MDL",
            "MGA",
            "MKD",
            "MMK",
            "MNT",
            "MOP",
            "MRU",
            "MUR",
            "MVR",
            "MWK",
            "MXN",
            "MYR",
            "MZN",
            "NAD",
            "NGN",
            "NIO",
            "NOK",
            "NPR",
            "NZD",
            "OMR",
            "PAB",
            "PEN",
            "PGK",
            "PHP",
            "PKR",
            "PLN",
            "PYG",
            "QAR",
            "RON",
            "RSD",
            "RUB",
            "RWF",
            "SAR",
            "SBD",
            "SCR",
            "SEK",
            "SGD",
            "SHP",
            "SLE",
            "SLL",
            "SOS",
            "SRD",
            "SSP",
            "STN",
            "SVC",
            "SZL",
            "THB",
            "TND",
            "TOP",
            "TRY",
            "TTD",
            "TWD",
            "TZS",
            "UAH",
            "UGX",
            "USD",
            "UYU",
            "UZS",
            "VES",
            "VND",
            "VUV",
            "WST",
            "XAF",
            "XCD",
            "XOF",
            "XPF",
            "YER",
            "ZAR",
            "ZMW",
        ]
        | Omit = omit,
        customer_id: str | Omit = omit,
        in_trial: bool | Omit = omit,
        locale: str | Omit = omit,
        next_billing_date_gte: Union[str, datetime] | Omit = omit,
        next_billing_date_lte: Union[str, datetime] | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        payment_frequency_interval: List[Literal["Day", "Week", "Month", "Year"]] | Omit = omit,
        product_id: str | Omit = omit,
        q: str | Omit = omit,
        recurring_pre_tax_amount_gte: int | Omit = omit,
        recurring_pre_tax_amount_lte: int | Omit = omit,
        sort_by: Literal["created_at", "next_billing_date", "amount"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        status: Literal["pending", "active", "on_hold", "paused", "cancelled", "failed", "expired", "past_due"]
        | Omit = omit,
        statuses: List[SubscriptionStatus] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[SubscriptionListResponse, AsyncDefaultPageNumberPagination[SubscriptionListResponse]]:
        """Args:
          billing_country: Filter by the billing country.

        Each subscription in the list has one of these
              countries.

          brand_id: filter by Brand id

          cancel_at_next_billing_date: Filter by cancel_at_next_billing_date (subscriptions scheduled for cancellation)

          created_at_gte: Get events after this created time

          created_at_lte: Get events created before this time

          currency: Filter by currency

          customer_id: Filter by customer id

          in_trial:
              Filter by the trial. `true` gives the subscriptions with a trial that runs now:
              `status` is `active` and `trial_end` is after the current time. `false` gives
              all other subscriptions. For a business with a very large number of
              subscriptions, `false` can use all of the time of a list query. Then add a
              filter, for example `created_at_gte`.

          locale: Shows the translated name, description and unit of the catalog entities in this
              locale. The value must be a code from `GET /locales`, for example `fr`. A field
              with no translation, an unknown code, or no code shows the base text.

              Do not send a text from a localized response back in a create or update request.
              The base text then changes to the translated text.

          next_billing_date_gte: Get the subscriptions with a next billing date at or after this time

          next_billing_date_lte: Get the subscriptions with a next billing date at or before this time

          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          payment_frequency_interval: Filter by the payment interval, for example `Month` or `Year`. Each subscription
              in the list has one of these intervals.

          product_id: Filter by product id

          q: Find the subscriptions that contain this text in the subscription id, the
              metadata, or the id, name or email of the customer. The text has 3 to 100
              characters.

          recurring_pre_tax_amount_gte: Get the subscriptions with a `recurring_pre_tax_amount` that is equal to or more
              than this value, in the smallest unit of the subscription currency.

          recurring_pre_tax_amount_lte: Get the subscriptions with a `recurring_pre_tax_amount` that is equal to or less
              than this value, in the smallest unit of the subscription currency.

          sort_by: The field that sets the order of the list. The default is `created_at`. `amount`
              compares `recurring_pre_tax_amount`, and it needs a `currency` filter.
              Subscriptions with the same value are in `created_at` order, then in
              `subscription_id` order. These orders also follow `sort_order`.

          sort_order: The direction of the sort. The default is `desc`.

          status: Filter by status

          statuses: Filter by more than one status. Each subscription in the list has one of these
              statuses. With `status`, each subscription must also have that status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/subscriptions",
            page=AsyncDefaultPageNumberPagination[SubscriptionListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "billing_country": billing_country,
                        "brand_id": brand_id,
                        "cancel_at_next_billing_date": cancel_at_next_billing_date,
                        "created_at_gte": created_at_gte,
                        "created_at_lte": created_at_lte,
                        "currency": currency,
                        "customer_id": customer_id,
                        "in_trial": in_trial,
                        "locale": locale,
                        "next_billing_date_gte": next_billing_date_gte,
                        "next_billing_date_lte": next_billing_date_lte,
                        "page_number": page_number,
                        "page_size": page_size,
                        "payment_frequency_interval": payment_frequency_interval,
                        "product_id": product_id,
                        "q": q,
                        "recurring_pre_tax_amount_gte": recurring_pre_tax_amount_gte,
                        "recurring_pre_tax_amount_lte": recurring_pre_tax_amount_lte,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "status": status,
                        "statuses": statuses,
                    },
                    subscription_list_params.SubscriptionListParams,
                ),
            ),
            model=SubscriptionListResponse,
        )

    async def cancel_change_plan(
        self,
        subscription_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/subscriptions/{subscription_id}/change-plan/scheduled", subscription_id=subscription_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def change_plan(
        self,
        subscription_id: str,
        *,
        product_id: str,
        proration_billing_mode: Literal[
            "prorated_immediately",
            "full_immediately",
            "difference_immediately",
            "do_not_bill",
            "prorated_immediately_keep_cycle",
        ],
        quantity: int,
        adaptive_currency_fees_inclusive: Optional[bool] | Omit = omit,
        addons: Optional[Iterable[AttachAddonParam]] | Omit = omit,
        cancel_older_payment_link: bool | Omit = omit,
        cancel_scheduled_change_plan: bool | Omit = omit,
        collect_via_payment_link: bool | Omit = omit,
        credit: Optional[Literal["customer_balance", "refund"]] | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        effective_at: Literal["immediately", "next_billing_date"] | Omit = omit,
        invoice: Optional[subscription_change_plan_params.Invoice] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        on_payment_failure: Optional[Literal["prevent_change", "apply_change"]] | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionChangePlanResponse:
        """
        Args:
          product_id: Unique identifier of the product to subscribe to

          proration_billing_mode: Proration Billing Mode

          quantity: Number of units to subscribe for. Must be at least 1.

          adaptive_currency_fees_inclusive: Whether adaptive currency fees should be included in the price (true) or added
              on top (false). If not specified, uses the subscription's stored setting.

          addons: Addons for the new plan. Note : Leaving this empty would remove any existing
              addons

          cancel_older_payment_link: Cancel the payment link of a pending plan change, so that this change can
              replace it.

              The link is cancelled only if the customer has not started to pay. A paid or
              in-progress payment gives a `409`. A failed cancel gives a `503`, and a retry is
              safe.

              The request is validated before the cancel. A later failure, for example an
              amount below the minimum, leaves the subscription on its current plan with no
              open link. A retry is safe.

              The preview route shares this request body and ignores this field.

          cancel_scheduled_change_plan: Replace a scheduled plan change with this one.

              The scheduled change is cancelled by the transaction that applies this change. A
              change that never applies leaves the schedule in place.

              `effective_at: next_billing_date` is allowed. The new schedule then replaces the
              old one in the request transaction.

              A pending plan change still gets a `409`. This field does not affect it.

              The preview route shares this request body, so a preview that sets this field
              also passes the scheduled-change `409`.

          collect_via_payment_link: Collect the plan-change amount with a payment link. The customer then pays on a
              checkout page.

              The business needs the `allow_plan_change_via_payment_link` capability. The
              request needs `effective_at: immediately`. The request also needs
              `on_payment_failure: prevent_change`.

              The preview route shares this request body and ignores this field.

          credit: Where a downgrade credit goes. Only invoice-led subscriptions read it. The
              default is `customer_balance`.

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply to the new plan. Max 20. Cannot be used together
              with discount_code. If provided, replaces any existing discount codes. Empty
              array removes all discounts. If not provided (None), existing discounts with
              preserve_on_plan_change=true are preserved.

          effective_at: When to apply the plan change.

              - `immediately` (default): Apply the plan change right away
              - `next_billing_date`: Schedule the change for the next billing date

          invoice: The invoice of a plan change billed now. Only invoice-led subscriptions read it.

          metadata: Metadata for the payment. If not passed, the metadata of the subscription will
              be taken

          on_payment_failure: Controls behavior when the plan change payment fails.

              - `prevent_change`: Keep subscription on current plan until payment succeeds
              - `apply_change` (default): Apply plan change immediately regardless of payment
                outcome

              With `effective_at: next_billing_date`, the plan change payment replaces the
              renewal payment. If that payment fails with `prevent_change`, the plan change is
              cancelled. The subscription then renews on the current plan, with the usual
              payment retries.

              If not specified, uses the business-level default setting.

          return_url: The URL that receives the customer after they pay the payment link. Needs
              `collect_via_payment_link: true`. Without it, the request gets a `422`. A change
              that collects no money issues no link and does not use the URL. The preview
              route validates this field but does not use it.

              The redirect adds `subscription_id`, `payment_id` and `status`. The `status`
              value is the status of the plan-change payment. It is not the status of the
              subscription. When that payment fails, the subscription stays active on its
              current plan. To try again, call this endpoint again to get a new link. The new
              plan can apply after the redirect, when the payment webhook arrives.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return await self._post(
            path_template("/subscriptions/{subscription_id}/change-plan", subscription_id=subscription_id),
            body=await async_maybe_transform(
                {
                    "product_id": product_id,
                    "proration_billing_mode": proration_billing_mode,
                    "quantity": quantity,
                    "adaptive_currency_fees_inclusive": adaptive_currency_fees_inclusive,
                    "addons": addons,
                    "cancel_older_payment_link": cancel_older_payment_link,
                    "cancel_scheduled_change_plan": cancel_scheduled_change_plan,
                    "collect_via_payment_link": collect_via_payment_link,
                    "credit": credit,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "effective_at": effective_at,
                    "invoice": invoice,
                    "metadata": metadata,
                    "on_payment_failure": on_payment_failure,
                    "return_url": return_url,
                },
                subscription_change_plan_params.SubscriptionChangePlanParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionChangePlanResponse,
        )

    async def charge(
        self,
        subscription_id: str,
        *,
        product_price: int,
        adaptive_currency_fees_inclusive: Optional[bool] | Omit = omit,
        customer_balance_config: Optional[subscription_charge_params.CustomerBalanceConfig] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        product_currency: Optional[Currency] | Omit = omit,
        product_description: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionChargeResponse:
        """Args:
          product_price: The product price.

        Represented in the lowest denomination of the currency (e.g.,
              cents for USD). For example, to charge $1.00, pass `100`.

          adaptive_currency_fees_inclusive: Whether adaptive currency fees should be included in the product_price (true) or
              added on top (false). This field is ignored if adaptive pricing is not enabled
              for the business.

          customer_balance_config: Specify how customer balance is used for the payment

          metadata: Metadata for the payment. If not passed, the metadata of the subscription will
              be taken

          product_currency: Optional currency of the product price. If not specified, defaults to the
              currency of the product.

          product_description: Optional product description override for billing and line items. If not
              specified, the stored description of the product will be used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return await self._post(
            path_template("/subscriptions/{subscription_id}/charge", subscription_id=subscription_id),
            body=await async_maybe_transform(
                {
                    "product_price": product_price,
                    "adaptive_currency_fees_inclusive": adaptive_currency_fees_inclusive,
                    "customer_balance_config": customer_balance_config,
                    "metadata": metadata,
                    "product_currency": product_currency,
                    "product_description": product_description,
                },
                subscription_charge_params.SubscriptionChargeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionChargeResponse,
        )

    async def preview_change_plan(
        self,
        subscription_id: str,
        *,
        product_id: str,
        proration_billing_mode: Literal[
            "prorated_immediately",
            "full_immediately",
            "difference_immediately",
            "do_not_bill",
            "prorated_immediately_keep_cycle",
        ],
        quantity: int,
        adaptive_currency_fees_inclusive: Optional[bool] | Omit = omit,
        addons: Optional[Iterable[AttachAddonParam]] | Omit = omit,
        cancel_older_payment_link: bool | Omit = omit,
        cancel_scheduled_change_plan: bool | Omit = omit,
        collect_via_payment_link: bool | Omit = omit,
        credit: Optional[Literal["customer_balance", "refund"]] | Omit = omit,
        discount_code: Optional[str] | Omit = omit,
        discount_codes: Optional[SequenceNotStr[str]] | Omit = omit,
        effective_at: Literal["immediately", "next_billing_date"] | Omit = omit,
        invoice: Optional[subscription_preview_change_plan_params.Invoice] | Omit = omit,
        metadata: Optional[MetadataParam] | Omit = omit,
        on_payment_failure: Optional[Literal["prevent_change", "apply_change"]] | Omit = omit,
        return_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionPreviewChangePlanResponse:
        """
        Args:
          product_id: Unique identifier of the product to subscribe to

          proration_billing_mode: Proration Billing Mode

          quantity: Number of units to subscribe for. Must be at least 1.

          adaptive_currency_fees_inclusive: Whether adaptive currency fees should be included in the price (true) or added
              on top (false). If not specified, uses the subscription's stored setting.

          addons: Addons for the new plan. Note : Leaving this empty would remove any existing
              addons

          cancel_older_payment_link: Cancel the payment link of a pending plan change, so that this change can
              replace it.

              The link is cancelled only if the customer has not started to pay. A paid or
              in-progress payment gives a `409`. A failed cancel gives a `503`, and a retry is
              safe.

              The request is validated before the cancel. A later failure, for example an
              amount below the minimum, leaves the subscription on its current plan with no
              open link. A retry is safe.

              The preview route shares this request body and ignores this field.

          cancel_scheduled_change_plan: Replace a scheduled plan change with this one.

              The scheduled change is cancelled by the transaction that applies this change. A
              change that never applies leaves the schedule in place.

              `effective_at: next_billing_date` is allowed. The new schedule then replaces the
              old one in the request transaction.

              A pending plan change still gets a `409`. This field does not affect it.

              The preview route shares this request body, so a preview that sets this field
              also passes the scheduled-change `409`.

          collect_via_payment_link: Collect the plan-change amount with a payment link. The customer then pays on a
              checkout page.

              The business needs the `allow_plan_change_via_payment_link` capability. The
              request needs `effective_at: immediately`. The request also needs
              `on_payment_failure: prevent_change`.

              The preview route shares this request body and ignores this field.

          credit: Where a downgrade credit goes. Only invoice-led subscriptions read it. The
              default is `customer_balance`.

          discount_code: DEPRECATED: Use discount_codes instead. Cannot be used together with
              discount_codes.

          discount_codes: Stacked discount codes to apply to the new plan. Max 20. Cannot be used together
              with discount_code. If provided, replaces any existing discount codes. Empty
              array removes all discounts. If not provided (None), existing discounts with
              preserve_on_plan_change=true are preserved.

          effective_at: When to apply the plan change.

              - `immediately` (default): Apply the plan change right away
              - `next_billing_date`: Schedule the change for the next billing date

          invoice: The invoice of a plan change billed now. Only invoice-led subscriptions read it.

          metadata: Metadata for the payment. If not passed, the metadata of the subscription will
              be taken

          on_payment_failure: Controls behavior when the plan change payment fails.

              - `prevent_change`: Keep subscription on current plan until payment succeeds
              - `apply_change` (default): Apply plan change immediately regardless of payment
                outcome

              With `effective_at: next_billing_date`, the plan change payment replaces the
              renewal payment. If that payment fails with `prevent_change`, the plan change is
              cancelled. The subscription then renews on the current plan, with the usual
              payment retries.

              If not specified, uses the business-level default setting.

          return_url: The URL that receives the customer after they pay the payment link. Needs
              `collect_via_payment_link: true`. Without it, the request gets a `422`. A change
              that collects no money issues no link and does not use the URL. The preview
              route validates this field but does not use it.

              The redirect adds `subscription_id`, `payment_id` and `status`. The `status`
              value is the status of the plan-change payment. It is not the status of the
              subscription. When that payment fails, the subscription stays active on its
              current plan. To try again, call this endpoint again to get a new link. The new
              plan can apply after the redirect, when the payment webhook arrives.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return await self._post(
            path_template("/subscriptions/{subscription_id}/change-plan/preview", subscription_id=subscription_id),
            body=await async_maybe_transform(
                {
                    "product_id": product_id,
                    "proration_billing_mode": proration_billing_mode,
                    "quantity": quantity,
                    "adaptive_currency_fees_inclusive": adaptive_currency_fees_inclusive,
                    "addons": addons,
                    "cancel_older_payment_link": cancel_older_payment_link,
                    "cancel_scheduled_change_plan": cancel_scheduled_change_plan,
                    "collect_via_payment_link": collect_via_payment_link,
                    "credit": credit,
                    "discount_code": discount_code,
                    "discount_codes": discount_codes,
                    "effective_at": effective_at,
                    "invoice": invoice,
                    "metadata": metadata,
                    "on_payment_failure": on_payment_failure,
                    "return_url": return_url,
                },
                subscription_preview_change_plan_params.SubscriptionPreviewChangePlanParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionPreviewChangePlanResponse,
        )

    async def retrieve_credit_usage(
        self,
        subscription_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubscriptionRetrieveCreditUsageResponse:
        """
        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return await self._get(
            path_template("/subscriptions/{subscription_id}/credit-usage", subscription_id=subscription_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SubscriptionRetrieveCreditUsageResponse,
        )

    async def retrieve_upcoming_invoice(
        self,
        subscription_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Invoice:
        """Prices the next cycle invoice of an invoice-led subscription.

        The invoice ID in
        the response is not stored, so the response has no allowed actions and no
        editable fields.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return await self._get(
            path_template("/subscriptions/{subscription_id}/upcoming-invoice", subscription_id=subscription_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Invoice,
        )

    def retrieve_usage_history(
        self,
        subscription_id: str,
        *,
        end_date: Union[str, datetime, None] | Omit = omit,
        meter_id: Optional[str] | Omit = omit,
        page_number: Optional[int] | Omit = omit,
        page_size: Optional[int] | Omit = omit,
        start_date: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[
        SubscriptionRetrieveUsageHistoryResponse,
        AsyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse],
    ]:
        """
        Get detailed usage history for a subscription that includes usage-based billing
        (metered components). This endpoint provides insights into customer usage
        patterns and billing calculations over time.

        ## What You'll Get:

        - **Billing periods**: Each item represents a billing cycle with start and end
          dates
        - **Meter usage**: Detailed breakdown of usage for each meter configured on the
          subscription
        - **Usage calculations**: Total units consumed, free threshold units, and
          chargeable units
        - **Historical tracking**: Complete audit trail of usage-based charges

        ## Use Cases:

        - **Customer support**: Investigate billing questions and usage discrepancies
        - **Usage analytics**: Analyze customer consumption patterns over time
        - **Billing transparency**: Provide customers with detailed usage breakdowns
        - **Revenue optimization**: Identify usage trends to optimize pricing strategies

        ## Filtering Options:

        - **Date range filtering**: Get usage history for specific time periods
        - **Meter-specific filtering**: Focus on usage for a particular meter
        - **Pagination**: Navigate through large usage histories efficiently

        ## Important Notes:

        - Only returns data for subscriptions with usage-based (metered) components
        - Usage history is organized by billing periods (subscription cycles)
        - Free threshold units are calculated and displayed separately from chargeable
          units
        - Historical data is preserved even if meter configurations change

        ## Example Query Patterns:

        - Get last 3 months:
          `?start_date=2024-01-01T00:00:00Z&end_date=2024-03-31T23:59:59Z`
        - Filter by meter: `?meter_id=mtr_api_requests`
        - Paginate results: `?page_size=20&page_number=1`
        - Recent usage: `?start_date=2024-03-01T00:00:00Z` (from March 1st to now)

        Args:
          end_date: Filter by end date (inclusive)

          meter_id: Filter by specific meter ID

          page_number: Page number (default: 0)

          page_size: Page size (default: 10, max: 100)

          start_date: Filter by start date (inclusive)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return self._get_api_list(
            path_template("/subscriptions/{subscription_id}/usage-history", subscription_id=subscription_id),
            page=AsyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "end_date": end_date,
                        "meter_id": meter_id,
                        "page_number": page_number,
                        "page_size": page_size,
                        "start_date": start_date,
                    },
                    subscription_retrieve_usage_history_params.SubscriptionRetrieveUsageHistoryParams,
                ),
            ),
            model=SubscriptionRetrieveUsageHistoryResponse,
        )

    async def start_trial(
        self,
        *,
        collection_method: CollectionMethod,
        currency: Currency,
        customer_id: str,
        product_id: str,
        billing_address: Optional[subscription_start_trial_params.BillingAddress] | Omit = omit,
        payment_method_id: Optional[str] | Omit = omit,
        payment_terms: Optional[subscription_start_trial_params.PaymentTerms] | Omit = omit,
        quantity: int | Omit = omit,
        review_required: bool | Omit = omit,
        tax_id: Optional[str] | Omit = omit,
        trial_period_days: Optional[int] | Omit = omit,
        api_idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionStartTrialResponse:
        """Creates an invoice-led subscription and a first invoice for the trial.

        A free
        trial gets a paid $0 invoice. A paid trial gets an open invoice for the trial
        fee, and the subscription starts when the customer pays it. The first invoice
        after the trial bills the full price at `trial_ends_at`.

        Args:
          product_id: A recurring product.

          billing_address: The billing address of an invoice request.

          payment_method_id: A saved card of the customer. Automatic charge needs it.

          payment_terms: The terms of the trial fee invoice and of the invoices after the trial.

          review_required: `true` keeps each renewal draft for review before it finalises.

          trial_period_days: 1 to 730 days. When this is not set, the product trial applies and the trial
              misuse check runs.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": api_idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/billing/subscriptions",
            body=await async_maybe_transform(
                {
                    "collection_method": collection_method,
                    "currency": currency,
                    "customer_id": customer_id,
                    "product_id": product_id,
                    "billing_address": billing_address,
                    "payment_method_id": payment_method_id,
                    "payment_terms": payment_terms,
                    "quantity": quantity,
                    "review_required": review_required,
                    "tax_id": tax_id,
                    "trial_period_days": trial_period_days,
                },
                subscription_start_trial_params.SubscriptionStartTrialParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionStartTrialResponse,
        )

    async def update_payment_method(
        self,
        subscription_id: str,
        *,
        payment_method: subscription_update_payment_method_params.PaymentMethod,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionUpdatePaymentMethodResponse:
        """
        For an invoice-led subscription, billing charges the open invoices after the
        change, so the response has no payment.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        return await self._post(
            path_template("/subscriptions/{subscription_id}/update-payment-method", subscription_id=subscription_id),
            body=await async_maybe_transform(
                payment_method, subscription_update_payment_method_params.SubscriptionUpdatePaymentMethodParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionUpdatePaymentMethodResponse,
        )


class SubscriptionsResourceWithRawResponse:
    def __init__(self, subscriptions: SubscriptionsResource) -> None:
        self._subscriptions = subscriptions

        self.create = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                subscriptions.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = to_raw_response_wrapper(
            subscriptions.retrieve,
        )
        self.update = to_raw_response_wrapper(
            subscriptions.update,
        )
        self.list = to_raw_response_wrapper(
            subscriptions.list,
        )
        self.cancel_change_plan = to_raw_response_wrapper(
            subscriptions.cancel_change_plan,
        )
        self.change_plan = to_raw_response_wrapper(
            subscriptions.change_plan,
        )
        self.charge = to_raw_response_wrapper(
            subscriptions.charge,
        )
        self.preview_change_plan = to_raw_response_wrapper(
            subscriptions.preview_change_plan,
        )
        self.retrieve_credit_usage = to_raw_response_wrapper(
            subscriptions.retrieve_credit_usage,
        )
        self.retrieve_upcoming_invoice = to_raw_response_wrapper(
            subscriptions.retrieve_upcoming_invoice,
        )
        self.retrieve_usage_history = to_raw_response_wrapper(
            subscriptions.retrieve_usage_history,
        )
        self.start_trial = to_raw_response_wrapper(
            subscriptions.start_trial,
        )
        self.update_payment_method = to_raw_response_wrapper(
            subscriptions.update_payment_method,
        )


class AsyncSubscriptionsResourceWithRawResponse:
    def __init__(self, subscriptions: AsyncSubscriptionsResource) -> None:
        self._subscriptions = subscriptions

        self.create = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                subscriptions.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = async_to_raw_response_wrapper(
            subscriptions.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            subscriptions.update,
        )
        self.list = async_to_raw_response_wrapper(
            subscriptions.list,
        )
        self.cancel_change_plan = async_to_raw_response_wrapper(
            subscriptions.cancel_change_plan,
        )
        self.change_plan = async_to_raw_response_wrapper(
            subscriptions.change_plan,
        )
        self.charge = async_to_raw_response_wrapper(
            subscriptions.charge,
        )
        self.preview_change_plan = async_to_raw_response_wrapper(
            subscriptions.preview_change_plan,
        )
        self.retrieve_credit_usage = async_to_raw_response_wrapper(
            subscriptions.retrieve_credit_usage,
        )
        self.retrieve_upcoming_invoice = async_to_raw_response_wrapper(
            subscriptions.retrieve_upcoming_invoice,
        )
        self.retrieve_usage_history = async_to_raw_response_wrapper(
            subscriptions.retrieve_usage_history,
        )
        self.start_trial = async_to_raw_response_wrapper(
            subscriptions.start_trial,
        )
        self.update_payment_method = async_to_raw_response_wrapper(
            subscriptions.update_payment_method,
        )


class SubscriptionsResourceWithStreamingResponse:
    def __init__(self, subscriptions: SubscriptionsResource) -> None:
        self._subscriptions = subscriptions

        self.create = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                subscriptions.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = to_streamed_response_wrapper(
            subscriptions.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            subscriptions.update,
        )
        self.list = to_streamed_response_wrapper(
            subscriptions.list,
        )
        self.cancel_change_plan = to_streamed_response_wrapper(
            subscriptions.cancel_change_plan,
        )
        self.change_plan = to_streamed_response_wrapper(
            subscriptions.change_plan,
        )
        self.charge = to_streamed_response_wrapper(
            subscriptions.charge,
        )
        self.preview_change_plan = to_streamed_response_wrapper(
            subscriptions.preview_change_plan,
        )
        self.retrieve_credit_usage = to_streamed_response_wrapper(
            subscriptions.retrieve_credit_usage,
        )
        self.retrieve_upcoming_invoice = to_streamed_response_wrapper(
            subscriptions.retrieve_upcoming_invoice,
        )
        self.retrieve_usage_history = to_streamed_response_wrapper(
            subscriptions.retrieve_usage_history,
        )
        self.start_trial = to_streamed_response_wrapper(
            subscriptions.start_trial,
        )
        self.update_payment_method = to_streamed_response_wrapper(
            subscriptions.update_payment_method,
        )


class AsyncSubscriptionsResourceWithStreamingResponse:
    def __init__(self, subscriptions: AsyncSubscriptionsResource) -> None:
        self._subscriptions = subscriptions

        self.create = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                subscriptions.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = async_to_streamed_response_wrapper(
            subscriptions.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            subscriptions.update,
        )
        self.list = async_to_streamed_response_wrapper(
            subscriptions.list,
        )
        self.cancel_change_plan = async_to_streamed_response_wrapper(
            subscriptions.cancel_change_plan,
        )
        self.change_plan = async_to_streamed_response_wrapper(
            subscriptions.change_plan,
        )
        self.charge = async_to_streamed_response_wrapper(
            subscriptions.charge,
        )
        self.preview_change_plan = async_to_streamed_response_wrapper(
            subscriptions.preview_change_plan,
        )
        self.retrieve_credit_usage = async_to_streamed_response_wrapper(
            subscriptions.retrieve_credit_usage,
        )
        self.retrieve_upcoming_invoice = async_to_streamed_response_wrapper(
            subscriptions.retrieve_upcoming_invoice,
        )
        self.retrieve_usage_history = async_to_streamed_response_wrapper(
            subscriptions.retrieve_usage_history,
        )
        self.start_trial = async_to_streamed_response_wrapper(
            subscriptions.start_trial,
        )
        self.update_payment_method = async_to_streamed_response_wrapper(
            subscriptions.update_payment_method,
        )
