# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import balance_retrieve_ledger_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import maybe_transform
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
from ..types.balance_ledger_entry import BalanceLedgerEntry

__all__ = ["BalancesResource", "AsyncBalancesResource"]


class BalancesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> BalancesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return BalancesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BalancesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return BalancesResourceWithStreamingResponse(self)

    def retrieve_ledger(
        self,
        *,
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
        event_type: Literal[
            "payment",
            "refund",
            "refund_reversal",
            "dispute",
            "dispute_reversal",
            "tax",
            "tax_reversal",
            "payment_fees",
            "refund_fees",
            "refund_fees_reversal",
            "dispute_fees",
            "payout",
            "payout_fees",
            "payout_reversal",
            "payout_fees_reversal",
            "dodo_credits",
            "adjustment",
            "currency_conversion",
            "abandoned_cart_recovery_fee",
            "dunning_fees",
            "payment_retry_fee",
            "byop_fee",
            "ethoca_fees",
            "ethoca_fees_reversal",
            "visa_rdr_fee",
            "dispute_fees_reversal",
            "deflection_fees",
            "deflection_fees_reversal",
            "reserve_hold",
            "reserve_release",
            "moderation_fees",
            "dodo_fixed_fee",
            "interchange_fee",
            "scheme_fee",
            "opening_balance",
            "fee_credit",
            "connected_account_transfer",
            "connected_account_transfer_reversal",
            "connected_account_fee",
            "connected_account_fee_reversal",
            "connected_account_onboarding_fee",
        ]
        | Omit = omit,
        limit: int | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        reference_object_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultPageNumberPagination[BalanceLedgerEntry]:
        """
        Args:
          created_at_gte: Get events after this created time

          created_at_lte: Get events created before this time

          currency: Filter by currency

          event_type: Filter by Ledger Event Type

          limit: Min : 1, Max : 100, default 10

          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          reference_object_id: Get events history of a specific object like payment/subscription/refund/dispute

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/balances/ledger",
            page=SyncDefaultPageNumberPagination[BalanceLedgerEntry],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "created_at_gte": created_at_gte,
                        "created_at_lte": created_at_lte,
                        "currency": currency,
                        "event_type": event_type,
                        "limit": limit,
                        "page_number": page_number,
                        "page_size": page_size,
                        "reference_object_id": reference_object_id,
                    },
                    balance_retrieve_ledger_params.BalanceRetrieveLedgerParams,
                ),
            ),
            model=BalanceLedgerEntry,
        )


class AsyncBalancesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncBalancesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncBalancesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBalancesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncBalancesResourceWithStreamingResponse(self)

    def retrieve_ledger(
        self,
        *,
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
        event_type: Literal[
            "payment",
            "refund",
            "refund_reversal",
            "dispute",
            "dispute_reversal",
            "tax",
            "tax_reversal",
            "payment_fees",
            "refund_fees",
            "refund_fees_reversal",
            "dispute_fees",
            "payout",
            "payout_fees",
            "payout_reversal",
            "payout_fees_reversal",
            "dodo_credits",
            "adjustment",
            "currency_conversion",
            "abandoned_cart_recovery_fee",
            "dunning_fees",
            "payment_retry_fee",
            "byop_fee",
            "ethoca_fees",
            "ethoca_fees_reversal",
            "visa_rdr_fee",
            "dispute_fees_reversal",
            "deflection_fees",
            "deflection_fees_reversal",
            "reserve_hold",
            "reserve_release",
            "moderation_fees",
            "dodo_fixed_fee",
            "interchange_fee",
            "scheme_fee",
            "opening_balance",
            "fee_credit",
            "connected_account_transfer",
            "connected_account_transfer_reversal",
            "connected_account_fee",
            "connected_account_fee_reversal",
            "connected_account_onboarding_fee",
        ]
        | Omit = omit,
        limit: int | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        reference_object_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[BalanceLedgerEntry, AsyncDefaultPageNumberPagination[BalanceLedgerEntry]]:
        """
        Args:
          created_at_gte: Get events after this created time

          created_at_lte: Get events created before this time

          currency: Filter by currency

          event_type: Filter by Ledger Event Type

          limit: Min : 1, Max : 100, default 10

          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          reference_object_id: Get events history of a specific object like payment/subscription/refund/dispute

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/balances/ledger",
            page=AsyncDefaultPageNumberPagination[BalanceLedgerEntry],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "created_at_gte": created_at_gte,
                        "created_at_lte": created_at_lte,
                        "currency": currency,
                        "event_type": event_type,
                        "limit": limit,
                        "page_number": page_number,
                        "page_size": page_size,
                        "reference_object_id": reference_object_id,
                    },
                    balance_retrieve_ledger_params.BalanceRetrieveLedgerParams,
                ),
            ),
            model=BalanceLedgerEntry,
        )


class BalancesResourceWithRawResponse:
    def __init__(self, balances: BalancesResource) -> None:
        self._balances = balances

        self.retrieve_ledger = to_raw_response_wrapper(
            balances.retrieve_ledger,
        )


class AsyncBalancesResourceWithRawResponse:
    def __init__(self, balances: AsyncBalancesResource) -> None:
        self._balances = balances

        self.retrieve_ledger = async_to_raw_response_wrapper(
            balances.retrieve_ledger,
        )


class BalancesResourceWithStreamingResponse:
    def __init__(self, balances: BalancesResource) -> None:
        self._balances = balances

        self.retrieve_ledger = to_streamed_response_wrapper(
            balances.retrieve_ledger,
        )


class AsyncBalancesResourceWithStreamingResponse:
    def __init__(self, balances: AsyncBalancesResource) -> None:
        self._balances = balances

        self.retrieve_ledger = async_to_streamed_response_wrapper(
            balances.retrieve_ledger,
        )
