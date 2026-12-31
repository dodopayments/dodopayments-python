# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from dodopayments import DodoPayments, AsyncDodoPayments
from dodopayments.types import (
    Invoice,
    Subscription,
    SubscriptionListResponse,
    SubscriptionChargeResponse,
    SubscriptionCreateResponse,
    SubscriptionChangePlanResponse,
    SubscriptionStartTrialResponse,
    SubscriptionPreviewChangePlanResponse,
    SubscriptionRetrieveCreditUsageResponse,
    SubscriptionUpdatePaymentMethodResponse,
    SubscriptionRetrieveUsageHistoryResponse,
)
from dodopayments._utils import parse_datetime
from dodopayments.pagination import SyncDefaultPageNumberPagination, AsyncDefaultPageNumberPagination

# pyright: reportDeprecated=false

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSubscriptions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: DodoPayments) -> None:
        with pytest.warns(DeprecationWarning):
            subscription = client.subscriptions.create(
                billing={"country": "AF"},
                customer={"customer_id": "customer_id"},
                product_id="product_id",
                quantity=0,
            )

        assert_matches_type(SubscriptionCreateResponse, subscription, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: DodoPayments) -> None:
        with pytest.warns(DeprecationWarning):
            subscription = client.subscriptions.create(
                billing={
                    "country": "AF",
                    "city": "city",
                    "state": "state",
                    "street": "street",
                    "zipcode": "zipcode",
                },
                customer={"customer_id": "customer_id"},
                product_id="product_id",
                quantity=0,
                addons=[
                    {
                        "addon_id": "addon_id",
                        "quantity": 0,
                    }
                ],
                allow_upsell=True,
                allowed_payment_method_types=["ach"],
                billing_currency="AED",
                customer_business_name="customer_business_name",
                discount_code="discount_code",
                discount_codes=["string"],
                force_3ds=True,
                mandate_min_amount_inr_paise=0,
                metadata={"foo": "string"},
                on_demand={
                    "mandate_only": True,
                    "adaptive_currency_fees_inclusive": True,
                    "product_currency": "AED",
                    "product_description": "product_description",
                    "product_price": 0,
                },
                one_time_product_cart=[
                    {
                        "product_id": "product_id",
                        "quantity": 0,
                        "addons": [
                            {
                                "addon_id": "addon_id",
                                "quantity": 0,
                            }
                        ],
                        "amount": 0,
                    }
                ],
                payment_link=True,
                payment_method_id="payment_method_id",
                redirect_immediately=True,
                require_phone_number=True,
                return_url="return_url",
                short_link=True,
                show_saved_payment_methods=True,
                tax_id="tax_id",
                trial_period_days=0,
            )

        assert_matches_type(SubscriptionCreateResponse, subscription, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: DodoPayments) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.subscriptions.with_raw_response.create(
                billing={"country": "AF"},
                customer={"customer_id": "customer_id"},
                product_id="product_id",
                quantity=0,
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(SubscriptionCreateResponse, subscription, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: DodoPayments) -> None:
        with pytest.warns(DeprecationWarning):
            with client.subscriptions.with_streaming_response.create(
                billing={"country": "AF"},
                customer={"customer_id": "customer_id"},
                product_id="product_id",
                quantity=0,
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                subscription = response.parse()
                assert_matches_type(SubscriptionCreateResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.retrieve(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    def test_method_retrieve_with_all_params(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.retrieve(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            locale="locale",
        )
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.retrieve(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.retrieve(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(Subscription, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.retrieve(
                subscription_id="",
            )

    @parametrize
    def test_method_update(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.update(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.update(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            billing={
                "country": "AF",
                "city": "city",
                "state": "state",
                "street": "street",
                "zipcode": "zipcode",
            },
            cancel_at_next_billing_date=True,
            cancel_reason="cancelled_by_customer",
            cancellation_comment="cancellation_comment",
            cancellation_feedback="too_expensive",
            credit_entitlement_cart=[
                {
                    "credit_entitlement_id": "credit_entitlement_id",
                    "auto_top_up": {
                        "enabled": True,
                        "credits": "credits",
                        "max_refills_per_period": 0,
                        "threshold": "threshold",
                    },
                    "credits_amount": "credits_amount",
                    "expires_after_days": 0,
                    "low_balance_threshold_percent": 0,
                    "max_rollover_count": 0,
                    "overage_enabled": True,
                    "overage_limit": "overage_limit",
                    "rollover_enabled": True,
                    "rollover_percentage": 0,
                    "rollover_timeframe_count": 0,
                    "rollover_timeframe_interval": "Day",
                }
            ],
            customer_business_name="customer_business_name",
            customer_name="customer_name",
            disable_on_demand={"next_billing_date": parse_datetime("2019-12-27T18:11:19.117Z")},
            metadata={"foo": "string"},
            next_billing_date=parse_datetime("2019-12-27T18:11:19.117Z"),
            pause=True,
            pause_at_next_billing_date=True,
            resumes_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="pending",
            subscription_period_count=0,
            subscription_period_interval="Day",
            tax_id="tax_id",
            usage_threshold_amount=0,
            usage_threshold_failure_action="hold",
        )
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.update(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.update(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(Subscription, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.update(
                subscription_id="",
            )

    @parametrize
    def test_method_list(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.list()
        assert_matches_type(SyncDefaultPageNumberPagination[SubscriptionListResponse], subscription, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.list(
            billing_country=["AF"],
            brand_id="brand_id",
            cancel_at_next_billing_date=True,
            created_at_gte=parse_datetime("2019-12-27T18:11:19.117Z"),
            created_at_lte=parse_datetime("2019-12-27T18:11:19.117Z"),
            currency="AED",
            customer_id="customer_id",
            locale="locale",
            next_billing_date_gte=parse_datetime("2019-12-27T18:11:19.117Z"),
            next_billing_date_lte=parse_datetime("2019-12-27T18:11:19.117Z"),
            page_number=0,
            page_size=0,
            payment_frequency_interval=["Day"],
            product_id="product_id",
            q="q",
            recurring_pre_tax_amount_gte=0,
            recurring_pre_tax_amount_lte=0,
            sort_by="created_at",
            sort_order="asc",
            status="pending",
            statuses=["pending"],
        )
        assert_matches_type(SyncDefaultPageNumberPagination[SubscriptionListResponse], subscription, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(SyncDefaultPageNumberPagination[SubscriptionListResponse], subscription, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(
                SyncDefaultPageNumberPagination[SubscriptionListResponse], subscription, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_cancel_change_plan(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.cancel_change_plan(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert subscription is None

    @parametrize
    def test_raw_response_cancel_change_plan(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.cancel_change_plan(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert subscription is None

    @parametrize
    def test_streaming_response_cancel_change_plan(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.cancel_change_plan(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert subscription is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_cancel_change_plan(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.cancel_change_plan(
                "",
            )

    @parametrize
    def test_method_change_plan(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        )
        assert_matches_type(SubscriptionChangePlanResponse, subscription, path=["response"])

    @parametrize
    def test_method_change_plan_with_all_params(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
            adaptive_currency_fees_inclusive=True,
            addons=[
                {
                    "addon_id": "addon_id",
                    "quantity": 0,
                }
            ],
            cancel_older_payment_link=True,
            cancel_scheduled_change_plan=True,
            collect_via_payment_link=True,
            credit="customer_balance",
            discount_code="discount_code",
            discount_codes=["string"],
            effective_at="immediately",
            invoice={
                "collection_method": "auto_charge",
                "finalize": True,
                "payment_terms": {"type": "due_on_receipt"},
            },
            metadata={"foo": "string"},
            on_payment_failure="prevent_change",
            return_url="return_url",
        )
        assert_matches_type(SubscriptionChangePlanResponse, subscription, path=["response"])

    @parametrize
    def test_raw_response_change_plan(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(SubscriptionChangePlanResponse, subscription, path=["response"])

    @parametrize
    def test_streaming_response_change_plan(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(SubscriptionChangePlanResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_change_plan(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.change_plan(
                subscription_id="",
                product_id="product_id",
                proration_billing_mode="prorated_immediately",
                quantity=0,
            )

    @parametrize
    def test_method_charge(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.charge(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_price=0,
        )
        assert_matches_type(SubscriptionChargeResponse, subscription, path=["response"])

    @parametrize
    def test_method_charge_with_all_params(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.charge(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_price=0,
            adaptive_currency_fees_inclusive=True,
            customer_balance_config={
                "allow_customer_credits_purchase": True,
                "allow_customer_credits_usage": True,
            },
            metadata={"foo": "string"},
            product_currency="AED",
            product_description="product_description",
        )
        assert_matches_type(SubscriptionChargeResponse, subscription, path=["response"])

    @parametrize
    def test_raw_response_charge(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.charge(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_price=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(SubscriptionChargeResponse, subscription, path=["response"])

    @parametrize
    def test_streaming_response_charge(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.charge(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_price=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(SubscriptionChargeResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_charge(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.charge(
                subscription_id="",
                product_price=0,
            )

    @parametrize
    def test_method_preview_change_plan(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.preview_change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        )
        assert_matches_type(SubscriptionPreviewChangePlanResponse, subscription, path=["response"])

    @parametrize
    def test_method_preview_change_plan_with_all_params(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.preview_change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
            adaptive_currency_fees_inclusive=True,
            addons=[
                {
                    "addon_id": "addon_id",
                    "quantity": 0,
                }
            ],
            cancel_older_payment_link=True,
            cancel_scheduled_change_plan=True,
            collect_via_payment_link=True,
            credit="customer_balance",
            discount_code="discount_code",
            discount_codes=["string"],
            effective_at="immediately",
            invoice={
                "collection_method": "auto_charge",
                "finalize": True,
                "payment_terms": {"type": "due_on_receipt"},
            },
            metadata={"foo": "string"},
            on_payment_failure="prevent_change",
            return_url="return_url",
        )
        assert_matches_type(SubscriptionPreviewChangePlanResponse, subscription, path=["response"])

    @parametrize
    def test_raw_response_preview_change_plan(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.preview_change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(SubscriptionPreviewChangePlanResponse, subscription, path=["response"])

    @parametrize
    def test_streaming_response_preview_change_plan(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.preview_change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(SubscriptionPreviewChangePlanResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_preview_change_plan(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.preview_change_plan(
                subscription_id="",
                product_id="product_id",
                proration_billing_mode="prorated_immediately",
                quantity=0,
            )

    @parametrize
    def test_method_retrieve_credit_usage(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.retrieve_credit_usage(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert_matches_type(SubscriptionRetrieveCreditUsageResponse, subscription, path=["response"])

    @parametrize
    def test_raw_response_retrieve_credit_usage(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.retrieve_credit_usage(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(SubscriptionRetrieveCreditUsageResponse, subscription, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_credit_usage(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.retrieve_credit_usage(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(SubscriptionRetrieveCreditUsageResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_credit_usage(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.retrieve_credit_usage(
                "",
            )

    @parametrize
    def test_method_retrieve_upcoming_invoice(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.retrieve_upcoming_invoice(
            "subscription_id",
        )
        assert_matches_type(Invoice, subscription, path=["response"])

    @parametrize
    def test_raw_response_retrieve_upcoming_invoice(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.retrieve_upcoming_invoice(
            "subscription_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(Invoice, subscription, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_upcoming_invoice(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.retrieve_upcoming_invoice(
            "subscription_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(Invoice, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_upcoming_invoice(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.retrieve_upcoming_invoice(
                "",
            )

    @parametrize
    def test_method_retrieve_usage_history(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.retrieve_usage_history(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert_matches_type(
            SyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse], subscription, path=["response"]
        )

    @parametrize
    def test_method_retrieve_usage_history_with_all_params(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.retrieve_usage_history(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            end_date=parse_datetime("2019-12-27T18:11:19.117Z"),
            meter_id="meter_id",
            page_number=0,
            page_size=0,
            start_date=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(
            SyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse], subscription, path=["response"]
        )

    @parametrize
    def test_raw_response_retrieve_usage_history(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.retrieve_usage_history(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(
            SyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse], subscription, path=["response"]
        )

    @parametrize
    def test_streaming_response_retrieve_usage_history(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.retrieve_usage_history(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(
                SyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse],
                subscription,
                path=["response"],
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_usage_history(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.retrieve_usage_history(
                subscription_id="",
            )

    @parametrize
    def test_method_start_trial(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.start_trial(
            collection_method="auto_charge",
            currency="AED",
            customer_id="customer_id",
            product_id="product_id",
        )
        assert_matches_type(SubscriptionStartTrialResponse, subscription, path=["response"])

    @parametrize
    def test_method_start_trial_with_all_params(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.start_trial(
            collection_method="auto_charge",
            currency="AED",
            customer_id="customer_id",
            product_id="product_id",
            billing_address={
                "country": "AF",
                "city": "city",
                "state": "state",
                "street": "street",
                "zipcode": "zipcode",
            },
            payment_method_id="payment_method_id",
            payment_terms={"type": "due_on_receipt"},
            quantity=0,
            review_required=True,
            tax_id="tax_id",
            trial_period_days=0,
            api_idempotency_key="Idempotency-Key",
        )
        assert_matches_type(SubscriptionStartTrialResponse, subscription, path=["response"])

    @parametrize
    def test_raw_response_start_trial(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.start_trial(
            collection_method="auto_charge",
            currency="AED",
            customer_id="customer_id",
            product_id="product_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(SubscriptionStartTrialResponse, subscription, path=["response"])

    @parametrize
    def test_streaming_response_start_trial(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.start_trial(
            collection_method="auto_charge",
            currency="AED",
            customer_id="customer_id",
            product_id="product_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(SubscriptionStartTrialResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_update_payment_method(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.update_payment_method(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            payment_method={"type": "new"},
        )
        assert_matches_type(SubscriptionUpdatePaymentMethodResponse, subscription, path=["response"])

    @parametrize
    def test_method_update_payment_method_with_all_params(self, client: DodoPayments) -> None:
        subscription = client.subscriptions.update_payment_method(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            payment_method={
                "type": "new",
                "allowed_payment_method_types": ["ach"],
                "return_url": "return_url",
            },
        )
        assert_matches_type(SubscriptionUpdatePaymentMethodResponse, subscription, path=["response"])

    @parametrize
    def test_raw_response_update_payment_method(self, client: DodoPayments) -> None:
        response = client.subscriptions.with_raw_response.update_payment_method(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            payment_method={"type": "new"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = response.parse()
        assert_matches_type(SubscriptionUpdatePaymentMethodResponse, subscription, path=["response"])

    @parametrize
    def test_streaming_response_update_payment_method(self, client: DodoPayments) -> None:
        with client.subscriptions.with_streaming_response.update_payment_method(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            payment_method={"type": "new"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = response.parse()
            assert_matches_type(SubscriptionUpdatePaymentMethodResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_payment_method(self, client: DodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            client.subscriptions.with_raw_response.update_payment_method(
                subscription_id="",
                payment_method={"type": "new"},
            )


class TestAsyncSubscriptions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncDodoPayments) -> None:
        with pytest.warns(DeprecationWarning):
            subscription = await async_client.subscriptions.create(
                billing={"country": "AF"},
                customer={"customer_id": "customer_id"},
                product_id="product_id",
                quantity=0,
            )

        assert_matches_type(SubscriptionCreateResponse, subscription, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        with pytest.warns(DeprecationWarning):
            subscription = await async_client.subscriptions.create(
                billing={
                    "country": "AF",
                    "city": "city",
                    "state": "state",
                    "street": "street",
                    "zipcode": "zipcode",
                },
                customer={"customer_id": "customer_id"},
                product_id="product_id",
                quantity=0,
                addons=[
                    {
                        "addon_id": "addon_id",
                        "quantity": 0,
                    }
                ],
                allow_upsell=True,
                allowed_payment_method_types=["ach"],
                billing_currency="AED",
                customer_business_name="customer_business_name",
                discount_code="discount_code",
                discount_codes=["string"],
                force_3ds=True,
                mandate_min_amount_inr_paise=0,
                metadata={"foo": "string"},
                on_demand={
                    "mandate_only": True,
                    "adaptive_currency_fees_inclusive": True,
                    "product_currency": "AED",
                    "product_description": "product_description",
                    "product_price": 0,
                },
                one_time_product_cart=[
                    {
                        "product_id": "product_id",
                        "quantity": 0,
                        "addons": [
                            {
                                "addon_id": "addon_id",
                                "quantity": 0,
                            }
                        ],
                        "amount": 0,
                    }
                ],
                payment_link=True,
                payment_method_id="payment_method_id",
                redirect_immediately=True,
                require_phone_number=True,
                return_url="return_url",
                short_link=True,
                show_saved_payment_methods=True,
                tax_id="tax_id",
                trial_period_days=0,
            )

        assert_matches_type(SubscriptionCreateResponse, subscription, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncDodoPayments) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.subscriptions.with_raw_response.create(
                billing={"country": "AF"},
                customer={"customer_id": "customer_id"},
                product_id="product_id",
                quantity=0,
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(SubscriptionCreateResponse, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncDodoPayments) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.subscriptions.with_streaming_response.create(
                billing={"country": "AF"},
                customer={"customer_id": "customer_id"},
                product_id="product_id",
                quantity=0,
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                subscription = await response.parse()
                assert_matches_type(SubscriptionCreateResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.retrieve(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.retrieve(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            locale="locale",
        )
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.retrieve(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.retrieve(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(Subscription, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.retrieve(
                subscription_id="",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.update(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.update(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            billing={
                "country": "AF",
                "city": "city",
                "state": "state",
                "street": "street",
                "zipcode": "zipcode",
            },
            cancel_at_next_billing_date=True,
            cancel_reason="cancelled_by_customer",
            cancellation_comment="cancellation_comment",
            cancellation_feedback="too_expensive",
            credit_entitlement_cart=[
                {
                    "credit_entitlement_id": "credit_entitlement_id",
                    "auto_top_up": {
                        "enabled": True,
                        "credits": "credits",
                        "max_refills_per_period": 0,
                        "threshold": "threshold",
                    },
                    "credits_amount": "credits_amount",
                    "expires_after_days": 0,
                    "low_balance_threshold_percent": 0,
                    "max_rollover_count": 0,
                    "overage_enabled": True,
                    "overage_limit": "overage_limit",
                    "rollover_enabled": True,
                    "rollover_percentage": 0,
                    "rollover_timeframe_count": 0,
                    "rollover_timeframe_interval": "Day",
                }
            ],
            customer_business_name="customer_business_name",
            customer_name="customer_name",
            disable_on_demand={"next_billing_date": parse_datetime("2019-12-27T18:11:19.117Z")},
            metadata={"foo": "string"},
            next_billing_date=parse_datetime("2019-12-27T18:11:19.117Z"),
            pause=True,
            pause_at_next_billing_date=True,
            resumes_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="pending",
            subscription_period_count=0,
            subscription_period_interval="Day",
            tax_id="tax_id",
            usage_threshold_amount=0,
            usage_threshold_failure_action="hold",
        )
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.update(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(Subscription, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.update(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(Subscription, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.update(
                subscription_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.list()
        assert_matches_type(AsyncDefaultPageNumberPagination[SubscriptionListResponse], subscription, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.list(
            billing_country=["AF"],
            brand_id="brand_id",
            cancel_at_next_billing_date=True,
            created_at_gte=parse_datetime("2019-12-27T18:11:19.117Z"),
            created_at_lte=parse_datetime("2019-12-27T18:11:19.117Z"),
            currency="AED",
            customer_id="customer_id",
            locale="locale",
            next_billing_date_gte=parse_datetime("2019-12-27T18:11:19.117Z"),
            next_billing_date_lte=parse_datetime("2019-12-27T18:11:19.117Z"),
            page_number=0,
            page_size=0,
            payment_frequency_interval=["Day"],
            product_id="product_id",
            q="q",
            recurring_pre_tax_amount_gte=0,
            recurring_pre_tax_amount_lte=0,
            sort_by="created_at",
            sort_order="asc",
            status="pending",
            statuses=["pending"],
        )
        assert_matches_type(AsyncDefaultPageNumberPagination[SubscriptionListResponse], subscription, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(AsyncDefaultPageNumberPagination[SubscriptionListResponse], subscription, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(
                AsyncDefaultPageNumberPagination[SubscriptionListResponse], subscription, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_cancel_change_plan(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.cancel_change_plan(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert subscription is None

    @parametrize
    async def test_raw_response_cancel_change_plan(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.cancel_change_plan(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert subscription is None

    @parametrize
    async def test_streaming_response_cancel_change_plan(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.cancel_change_plan(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert subscription is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_cancel_change_plan(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.cancel_change_plan(
                "",
            )

    @parametrize
    async def test_method_change_plan(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        )
        assert_matches_type(SubscriptionChangePlanResponse, subscription, path=["response"])

    @parametrize
    async def test_method_change_plan_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
            adaptive_currency_fees_inclusive=True,
            addons=[
                {
                    "addon_id": "addon_id",
                    "quantity": 0,
                }
            ],
            cancel_older_payment_link=True,
            cancel_scheduled_change_plan=True,
            collect_via_payment_link=True,
            credit="customer_balance",
            discount_code="discount_code",
            discount_codes=["string"],
            effective_at="immediately",
            invoice={
                "collection_method": "auto_charge",
                "finalize": True,
                "payment_terms": {"type": "due_on_receipt"},
            },
            metadata={"foo": "string"},
            on_payment_failure="prevent_change",
            return_url="return_url",
        )
        assert_matches_type(SubscriptionChangePlanResponse, subscription, path=["response"])

    @parametrize
    async def test_raw_response_change_plan(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(SubscriptionChangePlanResponse, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_change_plan(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(SubscriptionChangePlanResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_change_plan(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.change_plan(
                subscription_id="",
                product_id="product_id",
                proration_billing_mode="prorated_immediately",
                quantity=0,
            )

    @parametrize
    async def test_method_charge(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.charge(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_price=0,
        )
        assert_matches_type(SubscriptionChargeResponse, subscription, path=["response"])

    @parametrize
    async def test_method_charge_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.charge(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_price=0,
            adaptive_currency_fees_inclusive=True,
            customer_balance_config={
                "allow_customer_credits_purchase": True,
                "allow_customer_credits_usage": True,
            },
            metadata={"foo": "string"},
            product_currency="AED",
            product_description="product_description",
        )
        assert_matches_type(SubscriptionChargeResponse, subscription, path=["response"])

    @parametrize
    async def test_raw_response_charge(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.charge(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_price=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(SubscriptionChargeResponse, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_charge(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.charge(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_price=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(SubscriptionChargeResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_charge(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.charge(
                subscription_id="",
                product_price=0,
            )

    @parametrize
    async def test_method_preview_change_plan(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.preview_change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        )
        assert_matches_type(SubscriptionPreviewChangePlanResponse, subscription, path=["response"])

    @parametrize
    async def test_method_preview_change_plan_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.preview_change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
            adaptive_currency_fees_inclusive=True,
            addons=[
                {
                    "addon_id": "addon_id",
                    "quantity": 0,
                }
            ],
            cancel_older_payment_link=True,
            cancel_scheduled_change_plan=True,
            collect_via_payment_link=True,
            credit="customer_balance",
            discount_code="discount_code",
            discount_codes=["string"],
            effective_at="immediately",
            invoice={
                "collection_method": "auto_charge",
                "finalize": True,
                "payment_terms": {"type": "due_on_receipt"},
            },
            metadata={"foo": "string"},
            on_payment_failure="prevent_change",
            return_url="return_url",
        )
        assert_matches_type(SubscriptionPreviewChangePlanResponse, subscription, path=["response"])

    @parametrize
    async def test_raw_response_preview_change_plan(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.preview_change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(SubscriptionPreviewChangePlanResponse, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_preview_change_plan(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.preview_change_plan(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            product_id="product_id",
            proration_billing_mode="prorated_immediately",
            quantity=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(SubscriptionPreviewChangePlanResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_preview_change_plan(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.preview_change_plan(
                subscription_id="",
                product_id="product_id",
                proration_billing_mode="prorated_immediately",
                quantity=0,
            )

    @parametrize
    async def test_method_retrieve_credit_usage(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.retrieve_credit_usage(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert_matches_type(SubscriptionRetrieveCreditUsageResponse, subscription, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_credit_usage(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.retrieve_credit_usage(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(SubscriptionRetrieveCreditUsageResponse, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_credit_usage(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.retrieve_credit_usage(
            "sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(SubscriptionRetrieveCreditUsageResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_credit_usage(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.retrieve_credit_usage(
                "",
            )

    @parametrize
    async def test_method_retrieve_upcoming_invoice(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.retrieve_upcoming_invoice(
            "subscription_id",
        )
        assert_matches_type(Invoice, subscription, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_upcoming_invoice(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.retrieve_upcoming_invoice(
            "subscription_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(Invoice, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_upcoming_invoice(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.retrieve_upcoming_invoice(
            "subscription_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(Invoice, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_upcoming_invoice(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.retrieve_upcoming_invoice(
                "",
            )

    @parametrize
    async def test_method_retrieve_usage_history(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.retrieve_usage_history(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )
        assert_matches_type(
            AsyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse], subscription, path=["response"]
        )

    @parametrize
    async def test_method_retrieve_usage_history_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.retrieve_usage_history(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            end_date=parse_datetime("2019-12-27T18:11:19.117Z"),
            meter_id="meter_id",
            page_number=0,
            page_size=0,
            start_date=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(
            AsyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse], subscription, path=["response"]
        )

    @parametrize
    async def test_raw_response_retrieve_usage_history(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.retrieve_usage_history(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(
            AsyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse], subscription, path=["response"]
        )

    @parametrize
    async def test_streaming_response_retrieve_usage_history(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.retrieve_usage_history(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(
                AsyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse],
                subscription,
                path=["response"],
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_usage_history(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.retrieve_usage_history(
                subscription_id="",
            )

    @parametrize
    async def test_method_start_trial(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.start_trial(
            collection_method="auto_charge",
            currency="AED",
            customer_id="customer_id",
            product_id="product_id",
        )
        assert_matches_type(SubscriptionStartTrialResponse, subscription, path=["response"])

    @parametrize
    async def test_method_start_trial_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.start_trial(
            collection_method="auto_charge",
            currency="AED",
            customer_id="customer_id",
            product_id="product_id",
            billing_address={
                "country": "AF",
                "city": "city",
                "state": "state",
                "street": "street",
                "zipcode": "zipcode",
            },
            payment_method_id="payment_method_id",
            payment_terms={"type": "due_on_receipt"},
            quantity=0,
            review_required=True,
            tax_id="tax_id",
            trial_period_days=0,
            api_idempotency_key="Idempotency-Key",
        )
        assert_matches_type(SubscriptionStartTrialResponse, subscription, path=["response"])

    @parametrize
    async def test_raw_response_start_trial(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.start_trial(
            collection_method="auto_charge",
            currency="AED",
            customer_id="customer_id",
            product_id="product_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(SubscriptionStartTrialResponse, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_start_trial(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.start_trial(
            collection_method="auto_charge",
            currency="AED",
            customer_id="customer_id",
            product_id="product_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(SubscriptionStartTrialResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_update_payment_method(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.update_payment_method(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            payment_method={"type": "new"},
        )
        assert_matches_type(SubscriptionUpdatePaymentMethodResponse, subscription, path=["response"])

    @parametrize
    async def test_method_update_payment_method_with_all_params(self, async_client: AsyncDodoPayments) -> None:
        subscription = await async_client.subscriptions.update_payment_method(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            payment_method={
                "type": "new",
                "allowed_payment_method_types": ["ach"],
                "return_url": "return_url",
            },
        )
        assert_matches_type(SubscriptionUpdatePaymentMethodResponse, subscription, path=["response"])

    @parametrize
    async def test_raw_response_update_payment_method(self, async_client: AsyncDodoPayments) -> None:
        response = await async_client.subscriptions.with_raw_response.update_payment_method(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            payment_method={"type": "new"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subscription = await response.parse()
        assert_matches_type(SubscriptionUpdatePaymentMethodResponse, subscription, path=["response"])

    @parametrize
    async def test_streaming_response_update_payment_method(self, async_client: AsyncDodoPayments) -> None:
        async with async_client.subscriptions.with_streaming_response.update_payment_method(
            subscription_id="sub_Iuaq622bbmmfOGrVTqdXv",
            payment_method={"type": "new"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subscription = await response.parse()
            assert_matches_type(SubscriptionUpdatePaymentMethodResponse, subscription, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_payment_method(self, async_client: AsyncDodoPayments) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `subscription_id` but received ''"):
            await async_client.subscriptions.with_raw_response.update_payment_method(
                subscription_id="",
                payment_method={"type": "new"},
            )
