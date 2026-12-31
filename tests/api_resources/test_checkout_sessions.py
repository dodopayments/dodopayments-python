# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from dodopayments import DodoPayments, AsyncDodoPayments
from dodopayments.types import (
    CheckoutSessionStatus,
    CheckoutSessionResponse,
    CheckoutSessionPreviewResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCheckoutSessions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: DodoPayments) -> None:
        checkout_session = client.checkout_sessions.create(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        )
        assert_matches_type(CheckoutSessionResponse, checkout_session, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: DodoPayments) -> None:
        checkout_session = client.checkout_sessions.create(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                    "addons": [
                        {
                            "addon_id": "addon_id",
                            "quantity": 0,
                            "max_quantity": 1,
                            "min_quantity": 0,
                        }
                    ],
                    "amount": 0,
                    "credit_entitlements": [
                        {
                            "credit_entitlement_id": "credit_entitlement_id",
                            "credits_amount": "credits_amount",
                        }
                    ],
                }
            ],
            allowed_payment_method_types=["ach"],
            billing_address={
                "country": "AF",
                "city": "city",
                "state": "state",
                "street": "street",
                "zipcode": "zipcode",
            },
            billing_currency="AED",
            cancel_url="cancel_url",
            confirm=True,
            custom_fields=[
                {
                    "field_type": "text",
                    "key": "key",
                    "label": "label",
                    "options": ["string"],
                    "placeholder": "placeholder",
                    "required": True,
                }
            ],
            customer={"customer_id": "customer_id"},
            customer_business_name="customer_business_name",
            customization={
                "checkout_variant": "standard",
                "force_language": "force_language",
                "google_pay_button_style": "standard",
                "payment_method_layout": "accordion",
                "show_inline_discount_input": True,
                "show_non_express_payment_methods": True,
                "show_on_demand_tag": True,
                "show_order_details": True,
                "theme": "dark",
                "theme_config": {
                    "dark": {
                        "bg_primary": "bg_primary",
                        "bg_secondary": "bg_secondary",
                        "border_primary": "border_primary",
                        "border_secondary": "border_secondary",
                        "button_primary": "button_primary",
                        "button_primary_hover": "button_primary_hover",
                        "button_secondary": "button_secondary",
                        "button_secondary_hover": "button_secondary_hover",
                        "button_text_primary": "button_text_primary",
                        "button_text_secondary": "button_text_secondary",
                        "input_focus_border": "input_focus_border",
                        "text_error": "text_error",
                        "text_placeholder": "text_placeholder",
                        "text_primary": "text_primary",
                        "text_secondary": "text_secondary",
                        "text_success": "text_success",
                    },
                    "font_primary_url": "font_primary_url",
                    "font_secondary_url": "font_secondary_url",
                    "font_size": "xs",
                    "font_weight": "normal",
                    "light": {
                        "bg_primary": "bg_primary",
                        "bg_secondary": "bg_secondary",
                        "border_primary": "border_primary",
                        "border_secondary": "border_secondary",
                        "button_primary": "button_primary",
                        "button_primary_hover": "button_primary_hover",
                        "button_secondary": "button_secondary",
                        "button_secondary_hover": "button_secondary_hover",
                        "button_text_primary": "button_text_primary",
                        "button_text_secondary": "button_text_secondary",
                        "input_focus_border": "input_focus_border",
                        "text_error": "text_error",
                        "text_placeholder": "text_placeholder",
                        "text_primary": "text_primary",
                        "text_secondary": "text_secondary",
                        "text_success": "text_success",
                    },
                    "pay_button_text": "pay_button_text",
                    "radius": "radius",
                },
            },
            discount_code="discount_code",
            discount_codes=["string"],
            feature_flags={
                "allow_currency_selection": True,
                "allow_customer_editing_business_name": True,
                "allow_customer_editing_city": True,
                "allow_customer_editing_country": True,
                "allow_customer_editing_email": True,
                "allow_customer_editing_name": True,
                "allow_customer_editing_state": True,
                "allow_customer_editing_street": True,
                "allow_customer_editing_tax_id": True,
                "allow_customer_editing_zipcode": True,
                "allow_discount_code": True,
                "allow_editing_addons": True,
                "allow_phone_number_collection": True,
                "allow_tax_id": True,
                "always_create_new_customer": True,
                "redirect_immediately": True,
                "require_cardholder_name": True,
                "require_phone_number": True,
                "require_tax_id": True,
                "require_terms_acceptance": True,
                "single_page": True,
            },
            force_3ds=True,
            mandate_min_amount_inr_paise=0,
            metadata={"foo": "string"},
            minimal_address=True,
            payment_method_id="payment_method_id",
            product_collection_id="product_collection_id",
            return_url="return_url",
            session_expires_in_minutes=15,
            short_link=True,
            show_saved_payment_methods=True,
            subscription_data={
                "on_demand": {
                    "mandate_only": True,
                    "adaptive_currency_fees_inclusive": True,
                    "product_currency": "AED",
                    "product_description": "product_description",
                    "product_price": 0,
                },
                "trial_period_days": 0,
            },
            tax_id="tax_id",
        )
        assert_matches_type(CheckoutSessionResponse, checkout_session, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: DodoPayments) -> None:
        response = client.checkout_sessions.with_raw_response.create(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        checkout_session = response.parse()
        assert_matches_type(CheckoutSessionResponse, checkout_session, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: DodoPayments) -> None:
        with client.checkout_sessions.with_streaming_response.create(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            checkout_session = response.parse()
            assert_matches_type(CheckoutSessionResponse, checkout_session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: DodoPayments) -> None:
        checkout_session = client.checkout_sessions.retrieve(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        )
        assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: DodoPayments) -> None:
        response = client.checkout_sessions.with_raw_response.retrieve(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        checkout_session = response.parse()
        assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: DodoPayments) -> None:
        with client.checkout_sessions.with_streaming_response.retrieve(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            checkout_session = response.parse()
            assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.checkout_sessions.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_expire(self, client: DodoPayments) -> None:
        checkout_session = client.checkout_sessions.expire(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        )
        assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

    @parametrize
    def test_raw_response_expire(self, client: DodoPayments) -> None:
        response = client.checkout_sessions.with_raw_response.expire(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        checkout_session = response.parse()
        assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

    @parametrize
    def test_streaming_response_expire(self, client: DodoPayments) -> None:
        with client.checkout_sessions.with_streaming_response.expire(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            checkout_session = response.parse()
            assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_expire(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.checkout_sessions.with_raw_response.expire(
                "",
            )

    @parametrize
    def test_method_preview(self, client: DodoPayments) -> None:
        checkout_session = client.checkout_sessions.preview(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        )
        assert_matches_type(CheckoutSessionPreviewResponse, checkout_session, path=["response"])

    @parametrize
    def test_method_preview_with_all_params(self, client: DodoPayments) -> None:
        checkout_session = client.checkout_sessions.preview(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                    "addons": [
                        {
                            "addon_id": "addon_id",
                            "quantity": 0,
                            "max_quantity": 1,
                            "min_quantity": 0,
                        }
                    ],
                    "amount": 0,
                    "credit_entitlements": [
                        {
                            "credit_entitlement_id": "credit_entitlement_id",
                            "credits_amount": "credits_amount",
                        }
                    ],
                }
            ],
            locale="locale",
            allowed_payment_method_types=["ach"],
            billing_address={
                "country": "AF",
                "city": "city",
                "state": "state",
                "street": "street",
                "zipcode": "zipcode",
            },
            billing_currency="AED",
            cancel_url="cancel_url",
            confirm=True,
            custom_fields=[
                {
                    "field_type": "text",
                    "key": "key",
                    "label": "label",
                    "options": ["string"],
                    "placeholder": "placeholder",
                    "required": True,
                }
            ],
            customer={"customer_id": "customer_id"},
            customer_business_name="customer_business_name",
            customization={
                "checkout_variant": "standard",
                "force_language": "force_language",
                "google_pay_button_style": "standard",
                "payment_method_layout": "accordion",
                "show_inline_discount_input": True,
                "show_non_express_payment_methods": True,
                "show_on_demand_tag": True,
                "show_order_details": True,
                "theme": "dark",
                "theme_config": {
                    "dark": {
                        "bg_primary": "bg_primary",
                        "bg_secondary": "bg_secondary",
                        "border_primary": "border_primary",
                        "border_secondary": "border_secondary",
                        "button_primary": "button_primary",
                        "button_primary_hover": "button_primary_hover",
                        "button_secondary": "button_secondary",
                        "button_secondary_hover": "button_secondary_hover",
                        "button_text_primary": "button_text_primary",
                        "button_text_secondary": "button_text_secondary",
                        "input_focus_border": "input_focus_border",
                        "text_error": "text_error",
                        "text_placeholder": "text_placeholder",
                        "text_primary": "text_primary",
                        "text_secondary": "text_secondary",
                        "text_success": "text_success",
                    },
                    "font_primary_url": "font_primary_url",
                    "font_secondary_url": "font_secondary_url",
                    "font_size": "xs",
                    "font_weight": "normal",
                    "light": {
                        "bg_primary": "bg_primary",
                        "bg_secondary": "bg_secondary",
                        "border_primary": "border_primary",
                        "border_secondary": "border_secondary",
                        "button_primary": "button_primary",
                        "button_primary_hover": "button_primary_hover",
                        "button_secondary": "button_secondary",
                        "button_secondary_hover": "button_secondary_hover",
                        "button_text_primary": "button_text_primary",
                        "button_text_secondary": "button_text_secondary",
                        "input_focus_border": "input_focus_border",
                        "text_error": "text_error",
                        "text_placeholder": "text_placeholder",
                        "text_primary": "text_primary",
                        "text_secondary": "text_secondary",
                        "text_success": "text_success",
                    },
                    "pay_button_text": "pay_button_text",
                    "radius": "radius",
                },
            },
            discount_code="discount_code",
            discount_codes=["string"],
            feature_flags={
                "allow_currency_selection": True,
                "allow_customer_editing_business_name": True,
                "allow_customer_editing_city": True,
                "allow_customer_editing_country": True,
                "allow_customer_editing_email": True,
                "allow_customer_editing_name": True,
                "allow_customer_editing_state": True,
                "allow_customer_editing_street": True,
                "allow_customer_editing_tax_id": True,
                "allow_customer_editing_zipcode": True,
                "allow_discount_code": True,
                "allow_editing_addons": True,
                "allow_phone_number_collection": True,
                "allow_tax_id": True,
                "always_create_new_customer": True,
                "redirect_immediately": True,
                "require_cardholder_name": True,
                "require_phone_number": True,
                "require_tax_id": True,
                "require_terms_acceptance": True,
                "single_page": True,
            },
            force_3ds=True,
            mandate_min_amount_inr_paise=0,
            metadata={"foo": "string"},
            minimal_address=True,
            payment_method_id="payment_method_id",
            product_collection_id="product_collection_id",
            return_url="return_url",
            session_expires_in_minutes=15,
            short_link=True,
            show_saved_payment_methods=True,
            subscription_data={
                "on_demand": {
                    "mandate_only": True,
                    "adaptive_currency_fees_inclusive": True,
                    "product_currency": "AED",
                    "product_description": "product_description",
                    "product_price": 0,
                },
                "trial_period_days": 0,
            },
            tax_id="tax_id",
        )
        assert_matches_type(CheckoutSessionPreviewResponse, checkout_session, path=["response"])

    @parametrize
    def test_raw_response_preview(self, client: DodoPayments) -> None:
        response = client.checkout_sessions.with_raw_response.preview(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        checkout_session = response.parse()
        assert_matches_type(CheckoutSessionPreviewResponse, checkout_session, path=["response"])

    @parametrize
    def test_streaming_response_preview(self, client: DodoPayments) -> None:
        with client.checkout_sessions.with_streaming_response.preview(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            checkout_session = response.parse()
            assert_matches_type(CheckoutSessionPreviewResponse, checkout_session, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncCheckoutSessions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncDodoPayments) -> None:
        checkout_session = await async_client.checkout_sessions.create(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        )
        assert_matches_type(CheckoutSessionResponse, checkout_session, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        checkout_session = await async_client.checkout_sessions.create(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                    "addons": [
                        {
                            "addon_id": "addon_id",
                            "quantity": 0,
                            "max_quantity": 1,
                            "min_quantity": 0,
                        }
                    ],
                    "amount": 0,
                    "credit_entitlements": [
                        {
                            "credit_entitlement_id": "credit_entitlement_id",
                            "credits_amount": "credits_amount",
                        }
                    ],
                }
            ],
            allowed_payment_method_types=["ach"],
            billing_address={
                "country": "AF",
                "city": "city",
                "state": "state",
                "street": "street",
                "zipcode": "zipcode",
            },
            billing_currency="AED",
            cancel_url="cancel_url",
            confirm=True,
            custom_fields=[
                {
                    "field_type": "text",
                    "key": "key",
                    "label": "label",
                    "options": ["string"],
                    "placeholder": "placeholder",
                    "required": True,
                }
            ],
            customer={"customer_id": "customer_id"},
            customer_business_name="customer_business_name",
            customization={
                "checkout_variant": "standard",
                "force_language": "force_language",
                "google_pay_button_style": "standard",
                "payment_method_layout": "accordion",
                "show_inline_discount_input": True,
                "show_non_express_payment_methods": True,
                "show_on_demand_tag": True,
                "show_order_details": True,
                "theme": "dark",
                "theme_config": {
                    "dark": {
                        "bg_primary": "bg_primary",
                        "bg_secondary": "bg_secondary",
                        "border_primary": "border_primary",
                        "border_secondary": "border_secondary",
                        "button_primary": "button_primary",
                        "button_primary_hover": "button_primary_hover",
                        "button_secondary": "button_secondary",
                        "button_secondary_hover": "button_secondary_hover",
                        "button_text_primary": "button_text_primary",
                        "button_text_secondary": "button_text_secondary",
                        "input_focus_border": "input_focus_border",
                        "text_error": "text_error",
                        "text_placeholder": "text_placeholder",
                        "text_primary": "text_primary",
                        "text_secondary": "text_secondary",
                        "text_success": "text_success",
                    },
                    "font_primary_url": "font_primary_url",
                    "font_secondary_url": "font_secondary_url",
                    "font_size": "xs",
                    "font_weight": "normal",
                    "light": {
                        "bg_primary": "bg_primary",
                        "bg_secondary": "bg_secondary",
                        "border_primary": "border_primary",
                        "border_secondary": "border_secondary",
                        "button_primary": "button_primary",
                        "button_primary_hover": "button_primary_hover",
                        "button_secondary": "button_secondary",
                        "button_secondary_hover": "button_secondary_hover",
                        "button_text_primary": "button_text_primary",
                        "button_text_secondary": "button_text_secondary",
                        "input_focus_border": "input_focus_border",
                        "text_error": "text_error",
                        "text_placeholder": "text_placeholder",
                        "text_primary": "text_primary",
                        "text_secondary": "text_secondary",
                        "text_success": "text_success",
                    },
                    "pay_button_text": "pay_button_text",
                    "radius": "radius",
                },
            },
            discount_code="discount_code",
            discount_codes=["string"],
            feature_flags={
                "allow_currency_selection": True,
                "allow_customer_editing_business_name": True,
                "allow_customer_editing_city": True,
                "allow_customer_editing_country": True,
                "allow_customer_editing_email": True,
                "allow_customer_editing_name": True,
                "allow_customer_editing_state": True,
                "allow_customer_editing_street": True,
                "allow_customer_editing_tax_id": True,
                "allow_customer_editing_zipcode": True,
                "allow_discount_code": True,
                "allow_editing_addons": True,
                "allow_phone_number_collection": True,
                "allow_tax_id": True,
                "always_create_new_customer": True,
                "redirect_immediately": True,
                "require_cardholder_name": True,
                "require_phone_number": True,
                "require_tax_id": True,
                "require_terms_acceptance": True,
                "single_page": True,
            },
            force_3ds=True,
            mandate_min_amount_inr_paise=0,
            metadata={"foo": "string"},
            minimal_address=True,
            payment_method_id="payment_method_id",
            product_collection_id="product_collection_id",
            return_url="return_url",
            session_expires_in_minutes=15,
            short_link=True,
            show_saved_payment_methods=True,
            subscription_data={
                "on_demand": {
                    "mandate_only": True,
                    "adaptive_currency_fees_inclusive": True,
                    "product_currency": "AED",
                    "product_description": "product_description",
                    "product_price": 0,
                },
                "trial_period_days": 0,
            },
            tax_id="tax_id",
        )
        assert_matches_type(CheckoutSessionResponse, checkout_session, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.checkout_sessions.with_raw_response.create(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        checkout_session = await response.parse()
        assert_matches_type(CheckoutSessionResponse, checkout_session, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.checkout_sessions.with_streaming_response.create(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            checkout_session = await response.parse()
            assert_matches_type(CheckoutSessionResponse, checkout_session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncDodoPayments) -> None:
        checkout_session = await async_client.checkout_sessions.retrieve(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        )
        assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.checkout_sessions.with_raw_response.retrieve(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        checkout_session = await response.parse()
        assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.checkout_sessions.with_streaming_response.retrieve(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            checkout_session = await response.parse()
            assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.checkout_sessions.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_expire(self, async_client: AsyncDodoPayments) -> None:
        checkout_session = await async_client.checkout_sessions.expire(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        )
        assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

    @parametrize
    async def test_raw_response_expire(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.checkout_sessions.with_raw_response.expire(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        checkout_session = await response.parse()
        assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

    @parametrize
    async def test_streaming_response_expire(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.checkout_sessions.with_streaming_response.expire(
            "cks_n010SZaY4NXc7F1ck3Tq1",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            checkout_session = await response.parse()
            assert_matches_type(CheckoutSessionStatus, checkout_session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_expire(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.checkout_sessions.with_raw_response.expire(
                "",
            )

    @parametrize
    async def test_method_preview(self, async_client: AsyncDodoPayments) -> None:
        checkout_session = await async_client.checkout_sessions.preview(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        )
        assert_matches_type(CheckoutSessionPreviewResponse, checkout_session, path=["response"])

    @parametrize
    async def test_method_preview_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        checkout_session = await async_client.checkout_sessions.preview(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                    "addons": [
                        {
                            "addon_id": "addon_id",
                            "quantity": 0,
                            "max_quantity": 1,
                            "min_quantity": 0,
                        }
                    ],
                    "amount": 0,
                    "credit_entitlements": [
                        {
                            "credit_entitlement_id": "credit_entitlement_id",
                            "credits_amount": "credits_amount",
                        }
                    ],
                }
            ],
            locale="locale",
            allowed_payment_method_types=["ach"],
            billing_address={
                "country": "AF",
                "city": "city",
                "state": "state",
                "street": "street",
                "zipcode": "zipcode",
            },
            billing_currency="AED",
            cancel_url="cancel_url",
            confirm=True,
            custom_fields=[
                {
                    "field_type": "text",
                    "key": "key",
                    "label": "label",
                    "options": ["string"],
                    "placeholder": "placeholder",
                    "required": True,
                }
            ],
            customer={"customer_id": "customer_id"},
            customer_business_name="customer_business_name",
            customization={
                "checkout_variant": "standard",
                "force_language": "force_language",
                "google_pay_button_style": "standard",
                "payment_method_layout": "accordion",
                "show_inline_discount_input": True,
                "show_non_express_payment_methods": True,
                "show_on_demand_tag": True,
                "show_order_details": True,
                "theme": "dark",
                "theme_config": {
                    "dark": {
                        "bg_primary": "bg_primary",
                        "bg_secondary": "bg_secondary",
                        "border_primary": "border_primary",
                        "border_secondary": "border_secondary",
                        "button_primary": "button_primary",
                        "button_primary_hover": "button_primary_hover",
                        "button_secondary": "button_secondary",
                        "button_secondary_hover": "button_secondary_hover",
                        "button_text_primary": "button_text_primary",
                        "button_text_secondary": "button_text_secondary",
                        "input_focus_border": "input_focus_border",
                        "text_error": "text_error",
                        "text_placeholder": "text_placeholder",
                        "text_primary": "text_primary",
                        "text_secondary": "text_secondary",
                        "text_success": "text_success",
                    },
                    "font_primary_url": "font_primary_url",
                    "font_secondary_url": "font_secondary_url",
                    "font_size": "xs",
                    "font_weight": "normal",
                    "light": {
                        "bg_primary": "bg_primary",
                        "bg_secondary": "bg_secondary",
                        "border_primary": "border_primary",
                        "border_secondary": "border_secondary",
                        "button_primary": "button_primary",
                        "button_primary_hover": "button_primary_hover",
                        "button_secondary": "button_secondary",
                        "button_secondary_hover": "button_secondary_hover",
                        "button_text_primary": "button_text_primary",
                        "button_text_secondary": "button_text_secondary",
                        "input_focus_border": "input_focus_border",
                        "text_error": "text_error",
                        "text_placeholder": "text_placeholder",
                        "text_primary": "text_primary",
                        "text_secondary": "text_secondary",
                        "text_success": "text_success",
                    },
                    "pay_button_text": "pay_button_text",
                    "radius": "radius",
                },
            },
            discount_code="discount_code",
            discount_codes=["string"],
            feature_flags={
                "allow_currency_selection": True,
                "allow_customer_editing_business_name": True,
                "allow_customer_editing_city": True,
                "allow_customer_editing_country": True,
                "allow_customer_editing_email": True,
                "allow_customer_editing_name": True,
                "allow_customer_editing_state": True,
                "allow_customer_editing_street": True,
                "allow_customer_editing_tax_id": True,
                "allow_customer_editing_zipcode": True,
                "allow_discount_code": True,
                "allow_editing_addons": True,
                "allow_phone_number_collection": True,
                "allow_tax_id": True,
                "always_create_new_customer": True,
                "redirect_immediately": True,
                "require_cardholder_name": True,
                "require_phone_number": True,
                "require_tax_id": True,
                "require_terms_acceptance": True,
                "single_page": True,
            },
            force_3ds=True,
            mandate_min_amount_inr_paise=0,
            metadata={"foo": "string"},
            minimal_address=True,
            payment_method_id="payment_method_id",
            product_collection_id="product_collection_id",
            return_url="return_url",
            session_expires_in_minutes=15,
            short_link=True,
            show_saved_payment_methods=True,
            subscription_data={
                "on_demand": {
                    "mandate_only": True,
                    "adaptive_currency_fees_inclusive": True,
                    "product_currency": "AED",
                    "product_description": "product_description",
                    "product_price": 0,
                },
                "trial_period_days": 0,
            },
            tax_id="tax_id",
        )
        assert_matches_type(CheckoutSessionPreviewResponse, checkout_session, path=["response"])

    @parametrize
    async def test_raw_response_preview(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.checkout_sessions.with_raw_response.preview(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        checkout_session = await response.parse()
        assert_matches_type(CheckoutSessionPreviewResponse, checkout_session, path=["response"])

    @parametrize
    async def test_streaming_response_preview(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.checkout_sessions.with_streaming_response.preview(
            product_cart=[
                {
                    "product_id": "product_id",
                    "quantity": 0,
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            checkout_session = await response.parse()
            assert_matches_type(CheckoutSessionPreviewResponse, checkout_session, path=["response"])

        assert cast(Any, response.is_closed) is True
