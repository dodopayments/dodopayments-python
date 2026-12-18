# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional

import httpx

from ...types import (
    Currency,
    TaxCategory,
    AddonPricingModel,
    AddonTrialBilling,
    addon_list_params,
    addon_create_params,
    addon_update_params,
    addon_retrieve_params,
)
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncDefaultPageNumberPagination, AsyncDefaultPageNumberPagination
from .translations import (
    TranslationsResource,
    AsyncTranslationsResource,
    TranslationsResourceWithRawResponse,
    AsyncTranslationsResourceWithRawResponse,
    TranslationsResourceWithStreamingResponse,
    AsyncTranslationsResourceWithStreamingResponse,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.currency import Currency
from ...types.tax_category import TaxCategory
from ...types.addon_response import AddonResponse
from ...types.addon_pricing_model import AddonPricingModel
from ...types.addon_trial_billing import AddonTrialBilling
from ...types.addon_price_tier_param import AddonPriceTierParam
from ...types.addon_update_images_response import AddonUpdateImagesResponse

__all__ = ["AddonsResource", "AsyncAddonsResource"]


class AddonsResource(SyncAPIResource):
    @cached_property
    def translations(self) -> TranslationsResource:
        return TranslationsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AddonsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AddonsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AddonsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AddonsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        currency: Currency,
        name: str,
        tax_category: TaxCategory,
        description: Optional[str] | Omit = omit,
        max_quantity: Optional[int] | Omit = omit,
        min_quantity: int | Omit = omit,
        price: Optional[int] | Omit = omit,
        price_tiers: Optional[Iterable[AddonPriceTierParam]] | Omit = omit,
        pricing_model: AddonPricingModel | Omit = omit,
        trial_billing: AddonTrialBilling | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AddonResponse:
        """
        Args:
          currency: The currency of the Addon

          name: Name of the Addon

          tax_category: Tax category applied to this Addon

          description: Optional description of the Addon

          max_quantity: The maximum quantity of the addon for each unit of the product. It must be equal
              to or more than `min_quantity`, and 1 or more. Omit it for no limit.

          min_quantity: The minimum quantity of the addon for each unit of the product. A value of 1 or
              more makes the addon required. The default is 0.

          price: The unit price of a flat addon. It is necessary for the flat pricing model. For
              the volume and graduated pricing models, the server stores the first tier price.

          price_tiers: The tiers of a volume or a graduated addon: 2 to 20 tiers. The first tier starts
              at 1. Each next tier starts at the max of the previous tier plus 1. Only the
              last tier has a null max. A volume tier needs a unit_price of 1 or more. A
              graduated tier can have a unit_price of 0, but not all tiers.

          pricing_model: The pricing model of the addon. The default is `flat`.

          trial_billing: When the addon bills in a trial of its subscription. `at_trial_end` (the
              default) bills it with the plan at the trial end. `upfront` charges it at signup
              and at each change in the trial, for the time until the trial end.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/addons",
            body=maybe_transform(
                {
                    "currency": currency,
                    "name": name,
                    "tax_category": tax_category,
                    "description": description,
                    "max_quantity": max_quantity,
                    "min_quantity": min_quantity,
                    "price": price,
                    "price_tiers": price_tiers,
                    "pricing_model": pricing_model,
                    "trial_billing": trial_billing,
                },
                addon_create_params.AddonCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AddonResponse,
        )

    def retrieve(
        self,
        id: str,
        *,
        locale: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AddonResponse:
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
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/addons/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"locale": locale}, addon_retrieve_params.AddonRetrieveParams),
            ),
            cast_to=AddonResponse,
        )

    def update(
        self,
        id: str,
        *,
        currency: Optional[Currency] | Omit = omit,
        description: Optional[str] | Omit = omit,
        image_id: Optional[str] | Omit = omit,
        max_quantity: Optional[int] | Omit = omit,
        min_quantity: Optional[int] | Omit = omit,
        name: Optional[str] | Omit = omit,
        price: Optional[int] | Omit = omit,
        price_tiers: Optional[Iterable[AddonPriceTierParam]] | Omit = omit,
        pricing_model: Optional[AddonPricingModel] | Omit = omit,
        tax_category: Optional[TaxCategory] | Omit = omit,
        trial_billing: Optional[AddonTrialBilling] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AddonResponse:
        """
        Args:
          currency: The currency of the Addon

          description: Description of the Addon, optional and must be at most 1000 characters.

          image_id: Addon image id after its uploaded to S3. Pass `null` to remove the existing
              image, omit to keep it unchanged.

          max_quantity: The maximum quantity of the addon for each unit of the product. Pass `null` to
              remove the limit, omit to keep it unchanged. Current subscriptions do not
              change.

          min_quantity: The minimum quantity of the addon for each unit of the product. A value of 1 or
              more makes the addon required. Omit it to keep the current value. Current
              subscriptions do not change.

          name: Name of the Addon, optional and must be at most 100 characters.

          price: The unit price of a flat addon. For the volume and graduated pricing models, the
              server stores the first tier price.

          price_tiers: The tiers of a volume or a graduated addon. Omit them to keep the current tiers.
              A change to the flat pricing model removes the tiers.

          pricing_model: The pricing model of the addon. Omit it to keep the current model. A change
              applies to new carts and later changes, not to renewals.

          tax_category: Tax category of the Addon.

          trial_billing: When the addon bills in a trial of its subscription. Omit it to keep the current
              value. A change applies to new signups and later changes, not to complete
              charges.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/addons/{id}", id=id),
            body=maybe_transform(
                {
                    "currency": currency,
                    "description": description,
                    "image_id": image_id,
                    "max_quantity": max_quantity,
                    "min_quantity": min_quantity,
                    "name": name,
                    "price": price,
                    "price_tiers": price_tiers,
                    "pricing_model": pricing_model,
                    "tax_category": tax_category,
                    "trial_billing": trial_billing,
                },
                addon_update_params.AddonUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AddonResponse,
        )

    def list(
        self,
        *,
        archived: bool | Omit = omit,
        locale: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultPageNumberPagination[AddonResponse]:
        """Args:
          archived: List archived addons.

        The default is false.

          locale: Shows the translated name, description and unit of the catalog entities in this
              locale. The value must be a code from `GET /locales`, for example `fr`. A field
              with no translation, an unknown code, or no code shows the base text.

              Do not send a text from a localized response back in a create or update request.
              The base text then changes to the translated text.

          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/addons",
            page=SyncDefaultPageNumberPagination[AddonResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "archived": archived,
                        "locale": locale,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    addon_list_params.AddonListParams,
                ),
            ),
            model=AddonResponse,
        )

    def delete(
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
    ) -> None:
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
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/addons/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def unarchive(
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
    ) -> None:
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
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/addons/{id}/unarchive", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def update_images(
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
    ) -> AddonUpdateImagesResponse:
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
        return self._put(
            path_template("/addons/{id}/images", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AddonUpdateImagesResponse,
        )


class AsyncAddonsResource(AsyncAPIResource):
    @cached_property
    def translations(self) -> AsyncTranslationsResource:
        return AsyncTranslationsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncAddonsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAddonsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAddonsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/dodopayments/dodopayments-python#with_streaming_response
        """
        return AsyncAddonsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        currency: Currency,
        name: str,
        tax_category: TaxCategory,
        description: Optional[str] | Omit = omit,
        max_quantity: Optional[int] | Omit = omit,
        min_quantity: int | Omit = omit,
        price: Optional[int] | Omit = omit,
        price_tiers: Optional[Iterable[AddonPriceTierParam]] | Omit = omit,
        pricing_model: AddonPricingModel | Omit = omit,
        trial_billing: AddonTrialBilling | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AddonResponse:
        """
        Args:
          currency: The currency of the Addon

          name: Name of the Addon

          tax_category: Tax category applied to this Addon

          description: Optional description of the Addon

          max_quantity: The maximum quantity of the addon for each unit of the product. It must be equal
              to or more than `min_quantity`, and 1 or more. Omit it for no limit.

          min_quantity: The minimum quantity of the addon for each unit of the product. A value of 1 or
              more makes the addon required. The default is 0.

          price: The unit price of a flat addon. It is necessary for the flat pricing model. For
              the volume and graduated pricing models, the server stores the first tier price.

          price_tiers: The tiers of a volume or a graduated addon: 2 to 20 tiers. The first tier starts
              at 1. Each next tier starts at the max of the previous tier plus 1. Only the
              last tier has a null max. A volume tier needs a unit_price of 1 or more. A
              graduated tier can have a unit_price of 0, but not all tiers.

          pricing_model: The pricing model of the addon. The default is `flat`.

          trial_billing: When the addon bills in a trial of its subscription. `at_trial_end` (the
              default) bills it with the plan at the trial end. `upfront` charges it at signup
              and at each change in the trial, for the time until the trial end.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/addons",
            body=await async_maybe_transform(
                {
                    "currency": currency,
                    "name": name,
                    "tax_category": tax_category,
                    "description": description,
                    "max_quantity": max_quantity,
                    "min_quantity": min_quantity,
                    "price": price,
                    "price_tiers": price_tiers,
                    "pricing_model": pricing_model,
                    "trial_billing": trial_billing,
                },
                addon_create_params.AddonCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AddonResponse,
        )

    async def retrieve(
        self,
        id: str,
        *,
        locale: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AddonResponse:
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
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/addons/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"locale": locale}, addon_retrieve_params.AddonRetrieveParams),
            ),
            cast_to=AddonResponse,
        )

    async def update(
        self,
        id: str,
        *,
        currency: Optional[Currency] | Omit = omit,
        description: Optional[str] | Omit = omit,
        image_id: Optional[str] | Omit = omit,
        max_quantity: Optional[int] | Omit = omit,
        min_quantity: Optional[int] | Omit = omit,
        name: Optional[str] | Omit = omit,
        price: Optional[int] | Omit = omit,
        price_tiers: Optional[Iterable[AddonPriceTierParam]] | Omit = omit,
        pricing_model: Optional[AddonPricingModel] | Omit = omit,
        tax_category: Optional[TaxCategory] | Omit = omit,
        trial_billing: Optional[AddonTrialBilling] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AddonResponse:
        """
        Args:
          currency: The currency of the Addon

          description: Description of the Addon, optional and must be at most 1000 characters.

          image_id: Addon image id after its uploaded to S3. Pass `null` to remove the existing
              image, omit to keep it unchanged.

          max_quantity: The maximum quantity of the addon for each unit of the product. Pass `null` to
              remove the limit, omit to keep it unchanged. Current subscriptions do not
              change.

          min_quantity: The minimum quantity of the addon for each unit of the product. A value of 1 or
              more makes the addon required. Omit it to keep the current value. Current
              subscriptions do not change.

          name: Name of the Addon, optional and must be at most 100 characters.

          price: The unit price of a flat addon. For the volume and graduated pricing models, the
              server stores the first tier price.

          price_tiers: The tiers of a volume or a graduated addon. Omit them to keep the current tiers.
              A change to the flat pricing model removes the tiers.

          pricing_model: The pricing model of the addon. Omit it to keep the current model. A change
              applies to new carts and later changes, not to renewals.

          tax_category: Tax category of the Addon.

          trial_billing: When the addon bills in a trial of its subscription. Omit it to keep the current
              value. A change applies to new signups and later changes, not to complete
              charges.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/addons/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "currency": currency,
                    "description": description,
                    "image_id": image_id,
                    "max_quantity": max_quantity,
                    "min_quantity": min_quantity,
                    "name": name,
                    "price": price,
                    "price_tiers": price_tiers,
                    "pricing_model": pricing_model,
                    "tax_category": tax_category,
                    "trial_billing": trial_billing,
                },
                addon_update_params.AddonUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AddonResponse,
        )

    def list(
        self,
        *,
        archived: bool | Omit = omit,
        locale: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AddonResponse, AsyncDefaultPageNumberPagination[AddonResponse]]:
        """Args:
          archived: List archived addons.

        The default is false.

          locale: Shows the translated name, description and unit of the catalog entities in this
              locale. The value must be a code from `GET /locales`, for example `fr`. A field
              with no translation, an unknown code, or no code shows the base text.

              Do not send a text from a localized response back in a create or update request.
              The base text then changes to the translated text.

          page_number: Page number default is 0

          page_size: Page size default is 10 max is 100

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/addons",
            page=AsyncDefaultPageNumberPagination[AddonResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "archived": archived,
                        "locale": locale,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    addon_list_params.AddonListParams,
                ),
            ),
            model=AddonResponse,
        )

    async def delete(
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
    ) -> None:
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
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/addons/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def unarchive(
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
    ) -> None:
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
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/addons/{id}/unarchive", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def update_images(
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
    ) -> AddonUpdateImagesResponse:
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
        return await self._put(
            path_template("/addons/{id}/images", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AddonUpdateImagesResponse,
        )


class AddonsResourceWithRawResponse:
    def __init__(self, addons: AddonsResource) -> None:
        self._addons = addons

        self.create = to_raw_response_wrapper(
            addons.create,
        )
        self.retrieve = to_raw_response_wrapper(
            addons.retrieve,
        )
        self.update = to_raw_response_wrapper(
            addons.update,
        )
        self.list = to_raw_response_wrapper(
            addons.list,
        )
        self.delete = to_raw_response_wrapper(
            addons.delete,
        )
        self.unarchive = to_raw_response_wrapper(
            addons.unarchive,
        )
        self.update_images = to_raw_response_wrapper(
            addons.update_images,
        )

    @cached_property
    def translations(self) -> TranslationsResourceWithRawResponse:
        return TranslationsResourceWithRawResponse(self._addons.translations)


class AsyncAddonsResourceWithRawResponse:
    def __init__(self, addons: AsyncAddonsResource) -> None:
        self._addons = addons

        self.create = async_to_raw_response_wrapper(
            addons.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            addons.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            addons.update,
        )
        self.list = async_to_raw_response_wrapper(
            addons.list,
        )
        self.delete = async_to_raw_response_wrapper(
            addons.delete,
        )
        self.unarchive = async_to_raw_response_wrapper(
            addons.unarchive,
        )
        self.update_images = async_to_raw_response_wrapper(
            addons.update_images,
        )

    @cached_property
    def translations(self) -> AsyncTranslationsResourceWithRawResponse:
        return AsyncTranslationsResourceWithRawResponse(self._addons.translations)


class AddonsResourceWithStreamingResponse:
    def __init__(self, addons: AddonsResource) -> None:
        self._addons = addons

        self.create = to_streamed_response_wrapper(
            addons.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            addons.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            addons.update,
        )
        self.list = to_streamed_response_wrapper(
            addons.list,
        )
        self.delete = to_streamed_response_wrapper(
            addons.delete,
        )
        self.unarchive = to_streamed_response_wrapper(
            addons.unarchive,
        )
        self.update_images = to_streamed_response_wrapper(
            addons.update_images,
        )

    @cached_property
    def translations(self) -> TranslationsResourceWithStreamingResponse:
        return TranslationsResourceWithStreamingResponse(self._addons.translations)


class AsyncAddonsResourceWithStreamingResponse:
    def __init__(self, addons: AsyncAddonsResource) -> None:
        self._addons = addons

        self.create = async_to_streamed_response_wrapper(
            addons.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            addons.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            addons.update,
        )
        self.list = async_to_streamed_response_wrapper(
            addons.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            addons.delete,
        )
        self.unarchive = async_to_streamed_response_wrapper(
            addons.unarchive,
        )
        self.update_images = async_to_streamed_response_wrapper(
            addons.update_images,
        )

    @cached_property
    def translations(self) -> AsyncTranslationsResourceWithStreamingResponse:
        return AsyncTranslationsResourceWithStreamingResponse(self._addons.translations)
