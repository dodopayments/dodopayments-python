# CheckoutSessions

Types:

```python
from dodopayments.types import (
    AppliedDiscount,
    CheckoutAddon,
    CheckoutSessionBillingAddress,
    CheckoutSessionCustomization,
    CheckoutSessionFlags,
    CheckoutSessionRequest,
    CheckoutSessionResponse,
    CheckoutSessionStatus,
    CustomField,
    DiscountCoverage,
    ProductItemReq,
    SubscriptionData,
    ThemeConfig,
    ThemeModeConfig,
    CheckoutSessionPreviewResponse,
)
```

Methods:

- <code title="post /checkouts">client.checkout_sessions.<a href="./src/dodopayments/resources/checkout_sessions.py">create</a>(\*\*<a href="src/dodopayments/types/checkout_session_create_params.py">params</a>) -> <a href="./src/dodopayments/types/checkout_session_response.py">CheckoutSessionResponse</a></code>
- <code title="get /checkouts/{id}">client.checkout_sessions.<a href="./src/dodopayments/resources/checkout_sessions.py">retrieve</a>(id) -> <a href="./src/dodopayments/types/checkout_session_status.py">CheckoutSessionStatus</a></code>
- <code title="post /checkouts/{id}/expire">client.checkout_sessions.<a href="./src/dodopayments/resources/checkout_sessions.py">expire</a>(id) -> <a href="./src/dodopayments/types/checkout_session_status.py">CheckoutSessionStatus</a></code>
- <code title="post /checkouts/preview">client.checkout_sessions.<a href="./src/dodopayments/resources/checkout_sessions.py">preview</a>(\*\*<a href="src/dodopayments/types/checkout_session_preview_params.py">params</a>) -> <a href="./src/dodopayments/types/checkout_session_preview_response.py">CheckoutSessionPreviewResponse</a></code>

# Payments

Types:

```python
from dodopayments.types import (
    AcceptedPolicy,
    AttachExistingCustomer,
    BillingAddress,
    ChargeType,
    CreateNewCustomer,
    CustomFieldResponse,
    CustomerLimitedDetails,
    CustomerRequest,
    IntentStatus,
    ManualRetry,
    ManualRetryState,
    NewCustomer,
    OneTimeProductCartItem,
    Payment,
    PaymentMethodTypes,
    PaymentRefundStatus,
    RefundListItem,
    SubscriptionServicePeriod,
    ThreeDSFlow,
    ThreeDSStatus,
    PaymentCreateResponse,
    PaymentListResponse,
    PaymentRetrieveLineItemsResponse,
)
```

Methods:

- <code title="post /payments">client.payments.<a href="./src/dodopayments/resources/payments.py">create</a>(\*\*<a href="src/dodopayments/types/payment_create_params.py">params</a>) -> <a href="./src/dodopayments/types/payment_create_response.py">PaymentCreateResponse</a></code>
- <code title="get /payments/{payment_id}">client.payments.<a href="./src/dodopayments/resources/payments.py">retrieve</a>(payment_id) -> <a href="./src/dodopayments/types/payment.py">Payment</a></code>
- <code title="get /payments">client.payments.<a href="./src/dodopayments/resources/payments.py">list</a>(\*\*<a href="src/dodopayments/types/payment_list_params.py">params</a>) -> <a href="./src/dodopayments/types/payment_list_response.py">SyncDefaultPageNumberPagination[PaymentListResponse]</a></code>
- <code title="post /payments/{payment_id}/cancel">client.payments.<a href="./src/dodopayments/resources/payments.py">cancel</a>(payment_id) -> <a href="./src/dodopayments/types/payment.py">Payment</a></code>
- <code title="get /payments/{payment_id}/line-items">client.payments.<a href="./src/dodopayments/resources/payments.py">retrieve_line_items</a>(payment_id, \*\*<a href="src/dodopayments/types/payment_retrieve_line_items_params.py">params</a>) -> <a href="./src/dodopayments/types/payment_retrieve_line_items_response.py">PaymentRetrieveLineItemsResponse</a></code>
- <code title="get /payments/{payment_id}/retry">client.payments.<a href="./src/dodopayments/resources/payments.py">retrieve_retry_state</a>(payment_id) -> <a href="./src/dodopayments/types/manual_retry_state.py">ManualRetryState</a></code>
- <code title="post /payments/{payment_id}/retry">client.payments.<a href="./src/dodopayments/resources/payments.py">retry</a>(payment_id) -> <a href="./src/dodopayments/types/manual_retry.py">ManualRetry</a></code>

# Subscriptions

Types:

```python
from dodopayments.types import (
    AddonCartResponseItem,
    AttachAddon,
    CancellationFeedback,
    CreditEntitlementCartResponse,
    FuturePayment,
    MeterCartResponseItem,
    MeterCreditEntitlementCartResponse,
    OnDemandSubscription,
    ScheduledPlanChange,
    Subscription,
    SubscriptionCancelledBy,
    SubscriptionStatus,
    TimeInterval,
    UpdateSubscriptionPlanReq,
    UsageThresholdFailureAction,
    SubscriptionCreateResponse,
    SubscriptionListResponse,
    SubscriptionChangePlanResponse,
    SubscriptionChargeResponse,
    SubscriptionPreviewChangePlanResponse,
    SubscriptionRetrieveCreditUsageResponse,
    SubscriptionRetrieveUsageHistoryResponse,
    SubscriptionStartTrialResponse,
    SubscriptionUpdatePaymentMethodResponse,
)
```

Methods:

- <code title="post /subscriptions">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">create</a>(\*\*<a href="src/dodopayments/types/subscription_create_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription_create_response.py">SubscriptionCreateResponse</a></code>
- <code title="get /subscriptions/{subscription_id}">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">retrieve</a>(subscription_id, \*\*<a href="src/dodopayments/types/subscription_retrieve_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription.py">Subscription</a></code>
- <code title="patch /subscriptions/{subscription_id}">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">update</a>(subscription_id, \*\*<a href="src/dodopayments/types/subscription_update_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription.py">Subscription</a></code>
- <code title="get /subscriptions">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">list</a>(\*\*<a href="src/dodopayments/types/subscription_list_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription_list_response.py">SyncDefaultPageNumberPagination[SubscriptionListResponse]</a></code>
- <code title="delete /subscriptions/{subscription_id}/change-plan/scheduled">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">cancel_change_plan</a>(subscription_id) -> None</code>
- <code title="post /subscriptions/{subscription_id}/change-plan">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">change_plan</a>(subscription_id, \*\*<a href="src/dodopayments/types/subscription_change_plan_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription_change_plan_response.py">SubscriptionChangePlanResponse</a></code>
- <code title="post /subscriptions/{subscription_id}/charge">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">charge</a>(subscription_id, \*\*<a href="src/dodopayments/types/subscription_charge_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription_charge_response.py">SubscriptionChargeResponse</a></code>
- <code title="post /subscriptions/{subscription_id}/change-plan/preview">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">preview_change_plan</a>(subscription_id, \*\*<a href="src/dodopayments/types/subscription_preview_change_plan_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription_preview_change_plan_response.py">SubscriptionPreviewChangePlanResponse</a></code>
- <code title="get /subscriptions/{subscription_id}/credit-usage">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">retrieve_credit_usage</a>(subscription_id) -> <a href="./src/dodopayments/types/subscription_retrieve_credit_usage_response.py">SubscriptionRetrieveCreditUsageResponse</a></code>
- <code title="get /subscriptions/{subscription_id}/upcoming-invoice">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">retrieve_upcoming_invoice</a>(subscription_id) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="get /subscriptions/{subscription_id}/usage-history">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">retrieve_usage_history</a>(subscription_id, \*\*<a href="src/dodopayments/types/subscription_retrieve_usage_history_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription_retrieve_usage_history_response.py">SyncDefaultPageNumberPagination[SubscriptionRetrieveUsageHistoryResponse]</a></code>
- <code title="post /billing/subscriptions">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">start_trial</a>(\*\*<a href="src/dodopayments/types/subscription_start_trial_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription_start_trial_response.py">SubscriptionStartTrialResponse</a></code>
- <code title="post /subscriptions/{subscription_id}/update-payment-method">client.subscriptions.<a href="./src/dodopayments/resources/subscriptions.py">update_payment_method</a>(subscription_id, \*\*<a href="src/dodopayments/types/subscription_update_payment_method_params.py">params</a>) -> <a href="./src/dodopayments/types/subscription_update_payment_method_response.py">SubscriptionUpdatePaymentMethodResponse</a></code>

# Invoices

Types:

```python
from dodopayments.types import (
    CollectionMethod,
    DunningState,
    Invoice,
    InvoiceEvent,
    InvoiceLine,
    InvoiceStatus,
    InvoiceCreateHostedLinkResponse,
    InvoiceListEventsResponse,
)
```

Methods:

- <code title="post /billing/invoices">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">create</a>(\*\*<a href="src/dodopayments/types/invoice_create_params.py">params</a>) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="get /billing/invoices/{invoice_id}">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">retrieve</a>(invoice_id) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="patch /billing/invoices/{invoice_id}">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">update</a>(invoice_id, \*\*<a href="src/dodopayments/types/invoice_update_params.py">params</a>) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="get /billing/invoices">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">list</a>(\*\*<a href="src/dodopayments/types/invoice_list_params.py">params</a>) -> <a href="./src/dodopayments/types/invoice.py">SyncDefaultPageNumberPagination[Invoice]</a></code>
- <code title="delete /billing/invoices/{invoice_id}">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">delete</a>(invoice_id) -> None</code>
- <code title="post /billing/invoices/{invoice_id}/notes">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">add_note</a>(invoice_id, \*\*<a href="src/dodopayments/types/invoice_add_note_params.py">params</a>) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="post /billing/invoices/{invoice_id}/hosted-link">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">create_hosted_link</a>(invoice_id) -> <a href="./src/dodopayments/types/invoice_create_hosted_link_response.py">InvoiceCreateHostedLinkResponse</a></code>
- <code title="post /billing/invoices/{invoice_id}/duplicate">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">duplicate</a>(invoice_id) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="post /billing/invoices/{invoice_id}/finalize">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">finalize</a>(invoice_id, \*\*<a href="src/dodopayments/types/invoice_finalize_params.py">params</a>) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="get /billing/invoices/{invoice_id}/events">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">list_events</a>(invoice_id) -> <a href="./src/dodopayments/types/invoice_list_events_response.py">InvoiceListEventsResponse</a></code>
- <code title="post /billing/invoices/{invoice_id}/mark-uncollectable">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">mark_uncollectable</a>(invoice_id) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="post /billing/invoices/preview">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">preview</a>(\*\*<a href="src/dodopayments/types/invoice_preview_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /billing/invoices/{invoice_id}/preview">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">preview_existing</a>(invoice_id, \*\*<a href="src/dodopayments/types/invoice_preview_existing_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="post /billing/invoices/{invoice_id}/retry">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">retry</a>(invoice_id) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="post /billing/invoices/{invoice_id}/send">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">send</a>(invoice_id) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="post /billing/invoices/{invoice_id}/dunning">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">update_dunning</a>(invoice_id, \*\*<a href="src/dodopayments/types/invoice_update_dunning_params.py">params</a>) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>
- <code title="post /billing/invoices/{invoice_id}/void">client.invoices.<a href="./src/dodopayments/resources/invoices/invoices.py">void</a>(invoice_id) -> <a href="./src/dodopayments/types/invoice.py">Invoice</a></code>

## Payments

Methods:

- <code title="get /invoices/payments/{payment_id}">client.invoices.payments.<a href="./src/dodopayments/resources/invoices/payments.py">retrieve</a>(payment_id, \*\*<a href="src/dodopayments/types/invoices/payment_retrieve_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /invoices/payouts/{payout_id}">client.invoices.payments.<a href="./src/dodopayments/resources/invoices/payments.py">retrieve_payout</a>(payout_id, \*\*<a href="src/dodopayments/types/invoices/payment_retrieve_payout_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /invoices/refunds/{refund_id}">client.invoices.payments.<a href="./src/dodopayments/resources/invoices/payments.py">retrieve_refund</a>(refund_id, \*\*<a href="src/dodopayments/types/invoices/payment_retrieve_refund_params.py">params</a>) -> BinaryAPIResponse</code>

# Licenses

Types:

```python
from dodopayments.types import LicenseActivateResponse, LicenseValidateResponse
```

Methods:

- <code title="post /licenses/activate">client.licenses.<a href="./src/dodopayments/resources/licenses.py">activate</a>(\*\*<a href="src/dodopayments/types/license_activate_params.py">params</a>) -> <a href="./src/dodopayments/types/license_activate_response.py">LicenseActivateResponse</a></code>
- <code title="post /licenses/deactivate">client.licenses.<a href="./src/dodopayments/resources/licenses.py">deactivate</a>(\*\*<a href="src/dodopayments/types/license_deactivate_params.py">params</a>) -> None</code>
- <code title="post /licenses/validate">client.licenses.<a href="./src/dodopayments/resources/licenses.py">validate</a>(\*\*<a href="src/dodopayments/types/license_validate_params.py">params</a>) -> <a href="./src/dodopayments/types/license_validate_response.py">LicenseValidateResponse</a></code>

# LicenseKeys

Types:

```python
from dodopayments.types import LicenseKey, LicenseKeyStatus
```

Methods:

- <code title="post /license_keys">client.license_keys.<a href="./src/dodopayments/resources/license_keys.py">create</a>(\*\*<a href="src/dodopayments/types/license_key_create_params.py">params</a>) -> <a href="./src/dodopayments/types/license_key.py">LicenseKey</a></code>
- <code title="get /license_keys/{id}">client.license_keys.<a href="./src/dodopayments/resources/license_keys.py">retrieve</a>(id) -> <a href="./src/dodopayments/types/license_key.py">LicenseKey</a></code>
- <code title="patch /license_keys/{id}">client.license_keys.<a href="./src/dodopayments/resources/license_keys.py">update</a>(id, \*\*<a href="src/dodopayments/types/license_key_update_params.py">params</a>) -> <a href="./src/dodopayments/types/license_key.py">LicenseKey</a></code>
- <code title="get /license_keys">client.license_keys.<a href="./src/dodopayments/resources/license_keys.py">list</a>(\*\*<a href="src/dodopayments/types/license_key_list_params.py">params</a>) -> <a href="./src/dodopayments/types/license_key.py">SyncDefaultPageNumberPagination[LicenseKey]</a></code>

# LicenseKeyInstances

Types:

```python
from dodopayments.types import LicenseKeyInstance
```

Methods:

- <code title="get /license_key_instances/{id}">client.license_key_instances.<a href="./src/dodopayments/resources/license_key_instances.py">retrieve</a>(id) -> <a href="./src/dodopayments/types/license_key_instance.py">LicenseKeyInstance</a></code>
- <code title="patch /license_key_instances/{id}">client.license_key_instances.<a href="./src/dodopayments/resources/license_key_instances.py">update</a>(id, \*\*<a href="src/dodopayments/types/license_key_instance_update_params.py">params</a>) -> <a href="./src/dodopayments/types/license_key_instance.py">LicenseKeyInstance</a></code>
- <code title="get /license_key_instances">client.license_key_instances.<a href="./src/dodopayments/resources/license_key_instances.py">list</a>(\*\*<a href="src/dodopayments/types/license_key_instance_list_params.py">params</a>) -> <a href="./src/dodopayments/types/license_key_instance.py">SyncDefaultPageNumberPagination[LicenseKeyInstance]</a></code>

# Customers

Types:

```python
from dodopayments.types import (
    Customer,
    CustomerPortalSession,
    CustomerListCreditEntitlementsResponse,
    CustomerListEntitlementsResponse,
    CustomerRetrievePaymentMethodsResponse,
)
```

Methods:

- <code title="post /customers">client.customers.<a href="./src/dodopayments/resources/customers/customers.py">create</a>(\*\*<a href="src/dodopayments/types/customer_create_params.py">params</a>) -> <a href="./src/dodopayments/types/customer.py">Customer</a></code>
- <code title="get /customers/{customer_id}">client.customers.<a href="./src/dodopayments/resources/customers/customers.py">retrieve</a>(customer_id) -> <a href="./src/dodopayments/types/customer.py">Customer</a></code>
- <code title="patch /customers/{customer_id}">client.customers.<a href="./src/dodopayments/resources/customers/customers.py">update</a>(customer_id, \*\*<a href="src/dodopayments/types/customer_update_params.py">params</a>) -> <a href="./src/dodopayments/types/customer.py">Customer</a></code>
- <code title="get /customers">client.customers.<a href="./src/dodopayments/resources/customers/customers.py">list</a>(\*\*<a href="src/dodopayments/types/customer_list_params.py">params</a>) -> <a href="./src/dodopayments/types/customer.py">SyncDefaultPageNumberPagination[Customer]</a></code>
- <code title="delete /customers/{customer_id}/payment-methods/{payment_method_id}">client.customers.<a href="./src/dodopayments/resources/customers/customers.py">delete_payment_method</a>(payment_method_id, \*, customer_id) -> None</code>
- <code title="get /customers/{customer_id}/credit-entitlements">client.customers.<a href="./src/dodopayments/resources/customers/customers.py">list_credit_entitlements</a>(customer_id) -> <a href="./src/dodopayments/types/customer_list_credit_entitlements_response.py">CustomerListCreditEntitlementsResponse</a></code>
- <code title="get /customers/{customer_id}/entitlement-grants">client.customers.<a href="./src/dodopayments/resources/customers/customers.py">list_entitlement_grants</a>(customer_id, \*\*<a href="src/dodopayments/types/customer_list_entitlement_grants_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlements/entitlement_grant.py">SyncDefaultPageNumberPagination[EntitlementGrant]</a></code>
- <code title="get /customers/{customer_id}/entitlements">client.customers.<a href="./src/dodopayments/resources/customers/customers.py">list_entitlements</a>(customer_id) -> <a href="./src/dodopayments/types/customer_list_entitlements_response.py">CustomerListEntitlementsResponse</a></code>
- <code title="get /customers/{customer_id}/payment-methods">client.customers.<a href="./src/dodopayments/resources/customers/customers.py">retrieve_payment_methods</a>(customer_id, \*\*<a href="src/dodopayments/types/customer_retrieve_payment_methods_params.py">params</a>) -> <a href="./src/dodopayments/types/customer_retrieve_payment_methods_response.py">CustomerRetrievePaymentMethodsResponse</a></code>

## CustomerPortal

Methods:

- <code title="post /customers/{customer_id}/customer-portal/session">client.customers.customer_portal.<a href="./src/dodopayments/resources/customers/customer_portal.py">create</a>(customer_id, \*\*<a href="src/dodopayments/types/customers/customer_portal_create_params.py">params</a>) -> <a href="./src/dodopayments/types/customer_portal_session.py">CustomerPortalSession</a></code>

## Wallets

Types:

```python
from dodopayments.types.customers import CustomerWallet, WalletListResponse
```

Methods:

- <code title="get /customers/{customer_id}/wallets">client.customers.wallets.<a href="./src/dodopayments/resources/customers/wallets/wallets.py">list</a>(customer_id) -> <a href="./src/dodopayments/types/customers/wallet_list_response.py">WalletListResponse</a></code>

### LedgerEntries

Types:

```python
from dodopayments.types.customers.wallets import CustomerWalletTransaction
```

Methods:

- <code title="post /customers/{customer_id}/wallets/ledger-entries">client.customers.wallets.ledger_entries.<a href="./src/dodopayments/resources/customers/wallets/ledger_entries.py">create</a>(customer_id, \*\*<a href="src/dodopayments/types/customers/wallets/ledger_entry_create_params.py">params</a>) -> <a href="./src/dodopayments/types/customers/customer_wallet.py">CustomerWallet</a></code>
- <code title="get /customers/{customer_id}/wallets/ledger-entries">client.customers.wallets.ledger_entries.<a href="./src/dodopayments/resources/customers/wallets/ledger_entries.py">list</a>(customer_id, \*\*<a href="src/dodopayments/types/customers/wallets/ledger_entry_list_params.py">params</a>) -> <a href="./src/dodopayments/types/customers/wallets/customer_wallet_transaction.py">SyncDefaultPageNumberPagination[CustomerWalletTransaction]</a></code>

## Emails

Types:

```python
from dodopayments.types.customers import (
    EmailBody,
    EmailFailureCode,
    EmailLogItem,
    EmailLogStatus,
    EmailPolicies,
)
```

Methods:

- <code title="get /customers/{customer_id}/emails">client.customers.emails.<a href="./src/dodopayments/resources/customers/emails.py">list</a>(customer_id, \*\*<a href="src/dodopayments/types/customers/email_list_params.py">params</a>) -> <a href="./src/dodopayments/types/customers/email_log_item.py">SyncDefaultPageNumberPagination[EmailLogItem]</a></code>
- <code title="get /customers/{customer_id}/emails/{email_log_id}/body">client.customers.emails.<a href="./src/dodopayments/resources/customers/emails.py">retrieve_body</a>(email_log_id, \*, customer_id) -> <a href="./src/dodopayments/types/customers/email_body.py">EmailBody</a></code>

# Blocklist

## Customers

Types:

```python
from dodopayments.types.blocklist import (
    BlockByCustomerID,
    BlockByEmail,
    BlockIdentifier,
    BlockedCustomer,
    BlockedCustomerSource,
    CreateBlockedCustomerRequest,
)
```

Methods:

- <code title="post /blocklist/customers">client.blocklist.customers.<a href="./src/dodopayments/resources/blocklist/customers/customers.py">create</a>(\*\*<a href="src/dodopayments/types/blocklist/customer_create_params.py">params</a>) -> <a href="./src/dodopayments/types/blocklist/blocked_customer.py">BlockedCustomer</a></code>
- <code title="get /blocklist/customers/{entry_id}">client.blocklist.customers.<a href="./src/dodopayments/resources/blocklist/customers/customers.py">retrieve</a>(entry_id) -> <a href="./src/dodopayments/types/blocklist/blocked_customer.py">BlockedCustomer</a></code>
- <code title="get /blocklist/customers">client.blocklist.customers.<a href="./src/dodopayments/resources/blocklist/customers/customers.py">list</a>(\*\*<a href="src/dodopayments/types/blocklist/customer_list_params.py">params</a>) -> <a href="./src/dodopayments/types/blocklist/blocked_customer.py">SyncDefaultPageNumberPagination[BlockedCustomer]</a></code>
- <code title="delete /blocklist/customers/{entry_id}">client.blocklist.customers.<a href="./src/dodopayments/resources/blocklist/customers/customers.py">delete</a>(entry_id) -> None</code>

### Notes

Types:

```python
from dodopayments.types.blocklist.customers import BlockedCustomerNote, NoteRequest
```

Methods:

- <code title="post /blocklist/customers/{entry_id}/notes">client.blocklist.customers.notes.<a href="./src/dodopayments/resources/blocklist/customers/notes.py">create</a>(entry_id, \*\*<a href="src/dodopayments/types/blocklist/customers/note_create_params.py">params</a>) -> <a href="./src/dodopayments/types/blocklist/customers/blocked_customer_note.py">BlockedCustomerNote</a></code>
- <code title="patch /blocklist/customers/{entry_id}/notes/{note_id}">client.blocklist.customers.notes.<a href="./src/dodopayments/resources/blocklist/customers/notes.py">update</a>(note_id, \*, entry_id, \*\*<a href="src/dodopayments/types/blocklist/customers/note_update_params.py">params</a>) -> <a href="./src/dodopayments/types/blocklist/customers/blocked_customer_note.py">BlockedCustomerNote</a></code>

# Refunds

Types:

```python
from dodopayments.types import Refund, RefundNetworkReferenceType, RefundStatus
```

Methods:

- <code title="post /refunds">client.refunds.<a href="./src/dodopayments/resources/refunds.py">create</a>(\*\*<a href="src/dodopayments/types/refund_create_params.py">params</a>) -> <a href="./src/dodopayments/types/refund.py">Refund</a></code>
- <code title="get /refunds/{refund_id}">client.refunds.<a href="./src/dodopayments/resources/refunds.py">retrieve</a>(refund_id) -> <a href="./src/dodopayments/types/refund.py">Refund</a></code>
- <code title="get /refunds">client.refunds.<a href="./src/dodopayments/resources/refunds.py">list</a>(\*\*<a href="src/dodopayments/types/refund_list_params.py">params</a>) -> <a href="./src/dodopayments/types/refund_list_item.py">SyncDefaultPageNumberPagination[RefundListItem]</a></code>

# Disputes

Types:

```python
from dodopayments.types import Dispute, DisputeStage, DisputeStatus, GetDispute, DisputeListResponse
```

Methods:

- <code title="get /disputes/{dispute_id}">client.disputes.<a href="./src/dodopayments/resources/disputes/disputes.py">retrieve</a>(dispute_id) -> <a href="./src/dodopayments/types/get_dispute.py">GetDispute</a></code>
- <code title="get /disputes">client.disputes.<a href="./src/dodopayments/resources/disputes/disputes.py">list</a>(\*\*<a href="src/dodopayments/types/dispute_list_params.py">params</a>) -> <a href="./src/dodopayments/types/dispute_list_response.py">SyncDefaultPageNumberPagination[DisputeListResponse]</a></code>
- <code title="post /disputes/{dispute_id}/accept">client.disputes.<a href="./src/dodopayments/resources/disputes/disputes.py">accept</a>(dispute_id) -> <a href="./src/dodopayments/types/get_dispute.py">GetDispute</a></code>
- <code title="post /disputes/{dispute_id}/challenge">client.disputes.<a href="./src/dodopayments/resources/disputes/disputes.py">challenge</a>(dispute_id, \*\*<a href="src/dodopayments/types/dispute_challenge_params.py">params</a>) -> <a href="./src/dodopayments/types/get_dispute.py">GetDispute</a></code>

## Evidences

Types:

```python
from dodopayments.types.disputes import (
    DisputeEvidence,
    DisputeEvidenceFile,
    EvidenceFileInput,
    EvidenceFileType,
)
```

Methods:

- <code title="get /disputes/{dispute_id}/evidences/{evidence_id}">client.disputes.evidences.<a href="./src/dodopayments/resources/disputes/evidences.py">retrieve</a>(evidence_id, \*, dispute_id) -> <a href="./src/dodopayments/types/disputes/dispute_evidence.py">DisputeEvidence</a></code>
- <code title="get /disputes/{dispute_id}/evidences">client.disputes.evidences.<a href="./src/dodopayments/resources/disputes/evidences.py">list</a>(dispute_id, \*\*<a href="src/dodopayments/types/disputes/evidence_list_params.py">params</a>) -> <a href="./src/dodopayments/types/disputes/dispute_evidence.py">SyncDefaultPageNumberPagination[DisputeEvidence]</a></code>

## EvidenceFiles

Types:

```python
from dodopayments.types.disputes import EvidenceFileUpload
```

Methods:

- <code title="post /disputes/{dispute_id}/evidence-files">client.disputes.evidence_files.<a href="./src/dodopayments/resources/disputes/evidence_files.py">create</a>(dispute_id) -> <a href="./src/dodopayments/types/disputes/evidence_file_upload.py">EvidenceFileUpload</a></code>

# Payouts

Types:

```python
from dodopayments.types import PayoutListResponse
```

Methods:

- <code title="get /payouts">client.payouts.<a href="./src/dodopayments/resources/payouts/payouts.py">list</a>(\*\*<a href="src/dodopayments/types/payout_list_params.py">params</a>) -> <a href="./src/dodopayments/types/payout_list_response.py">SyncDefaultPageNumberPagination[PayoutListResponse]</a></code>

## Breakup

Types:

```python
from dodopayments.types.payouts import BreakupRetrieveResponse
```

Methods:

- <code title="get /payouts/{payout_id}/breakup">client.payouts.breakup.<a href="./src/dodopayments/resources/payouts/breakup/breakup.py">retrieve</a>(payout_id) -> <a href="./src/dodopayments/types/payouts/breakup_retrieve_response.py">BreakupRetrieveResponse</a></code>

### Details

Types:

```python
from dodopayments.types.payouts.breakup import DetailListResponse
```

Methods:

- <code title="get /payouts/{payout_id}/breakup/details">client.payouts.breakup.details.<a href="./src/dodopayments/resources/payouts/breakup/details.py">list</a>(payout_id, \*\*<a href="src/dodopayments/types/payouts/breakup/detail_list_params.py">params</a>) -> <a href="./src/dodopayments/types/payouts/breakup/detail_list_response.py">SyncDefaultPageNumberPagination[DetailListResponse]</a></code>
- <code title="get /payouts/{payout_id}/breakup/details/csv">client.payouts.breakup.details.<a href="./src/dodopayments/resources/payouts/breakup/details.py">download_csv</a>(payout_id) -> None</code>
- <code title="get /payouts/{payout_id}/breakup/details/xlsx">client.payouts.breakup.details.<a href="./src/dodopayments/resources/payouts/breakup/details.py">download_xlsx</a>(payout_id) -> BinaryAPIResponse</code>

# Products

Types:

```python
from dodopayments.types import (
    AddMeterToPrice,
    AttachCreditEntitlement,
    AttachProductEntitlement,
    CbbProrationBehavior,
    CreditEntitlementMappingResponse,
    DigitalProductDelivery,
    DigitalProductDeliveryFile,
    LicenseKeyDuration,
    Price,
    Product,
    ProductEntitlementSummary,
    ProductListResponse,
    ProductUpdateFilesResponse,
)
```

Methods:

- <code title="post /products">client.products.<a href="./src/dodopayments/resources/products/products.py">create</a>(\*\*<a href="src/dodopayments/types/product_create_params.py">params</a>) -> <a href="./src/dodopayments/types/product.py">Product</a></code>
- <code title="get /products/{id}">client.products.<a href="./src/dodopayments/resources/products/products.py">retrieve</a>(id, \*\*<a href="src/dodopayments/types/product_retrieve_params.py">params</a>) -> <a href="./src/dodopayments/types/product.py">Product</a></code>
- <code title="patch /products/{id}">client.products.<a href="./src/dodopayments/resources/products/products.py">update</a>(id, \*\*<a href="src/dodopayments/types/product_update_params.py">params</a>) -> None</code>
- <code title="get /products">client.products.<a href="./src/dodopayments/resources/products/products.py">list</a>(\*\*<a href="src/dodopayments/types/product_list_params.py">params</a>) -> <a href="./src/dodopayments/types/product_list_response.py">SyncDefaultPageNumberPagination[ProductListResponse]</a></code>
- <code title="delete /products/{id}">client.products.<a href="./src/dodopayments/resources/products/products.py">archive</a>(id) -> None</code>
- <code title="post /products/{id}/unarchive">client.products.<a href="./src/dodopayments/resources/products/products.py">unarchive</a>(id) -> None</code>
- <code title="put /products/{id}/files">client.products.<a href="./src/dodopayments/resources/products/products.py">update_files</a>(id, \*\*<a href="src/dodopayments/types/product_update_files_params.py">params</a>) -> <a href="./src/dodopayments/types/product_update_files_response.py">ProductUpdateFilesResponse</a></code>

## Translations

Types:

```python
from dodopayments.types.products import ProductTranslation, ProductTranslationsListResponse
```

Methods:

- <code title="put /products/{id}/translations/{locale}">client.products.translations.<a href="./src/dodopayments/resources/products/translations.py">update</a>(locale, \*, id, \*\*<a href="src/dodopayments/types/products/translation_update_params.py">params</a>) -> <a href="./src/dodopayments/types/products/product_translation.py">ProductTranslation</a></code>
- <code title="get /products/{id}/translations">client.products.translations.<a href="./src/dodopayments/resources/products/translations.py">list</a>(id, \*\*<a href="src/dodopayments/types/products/translation_list_params.py">params</a>) -> <a href="./src/dodopayments/types/products/product_translations_list_response.py">ProductTranslationsListResponse</a></code>
- <code title="delete /products/{id}/translations/{locale}">client.products.translations.<a href="./src/dodopayments/resources/products/translations.py">delete</a>(locale, \*, id) -> None</code>

## Images

Types:

```python
from dodopayments.types.products import ImageUpdateResponse
```

Methods:

- <code title="put /products/{id}/images">client.products.images.<a href="./src/dodopayments/resources/products/images.py">update</a>(id, \*\*<a href="src/dodopayments/types/products/image_update_params.py">params</a>) -> <a href="./src/dodopayments/types/products/image_update_response.py">ImageUpdateResponse</a></code>

## ShortLinks

Types:

```python
from dodopayments.types.products import ShortLinkCreateResponse, ShortLinkListResponse
```

Methods:

- <code title="post /products/{id}/short_links">client.products.short_links.<a href="./src/dodopayments/resources/products/short_links.py">create</a>(id, \*\*<a href="src/dodopayments/types/products/short_link_create_params.py">params</a>) -> <a href="./src/dodopayments/types/products/short_link_create_response.py">ShortLinkCreateResponse</a></code>
- <code title="get /products/short_links">client.products.short_links.<a href="./src/dodopayments/resources/products/short_links.py">list</a>(\*\*<a href="src/dodopayments/types/products/short_link_list_params.py">params</a>) -> <a href="./src/dodopayments/types/products/short_link_list_response.py">SyncDefaultPageNumberPagination[ShortLinkListResponse]</a></code>

## LocalizedPrices

Types:

```python
from dodopayments.types.products import ListLocalizedPricesResponse, LocalizedPrice, PricingMode
```

Methods:

- <code title="post /products/{product_id}/localized-prices">client.products.localized_prices.<a href="./src/dodopayments/resources/products/localized_prices.py">create</a>(product_id, \*\*<a href="src/dodopayments/types/products/localized_price_create_params.py">params</a>) -> <a href="./src/dodopayments/types/products/localized_price.py">LocalizedPrice</a></code>
- <code title="get /products/{product_id}/localized-prices/{id}">client.products.localized_prices.<a href="./src/dodopayments/resources/products/localized_prices.py">retrieve</a>(id, \*, product_id) -> <a href="./src/dodopayments/types/products/localized_price.py">LocalizedPrice</a></code>
- <code title="patch /products/{product_id}/localized-prices/{id}">client.products.localized_prices.<a href="./src/dodopayments/resources/products/localized_prices.py">update</a>(id, \*, product_id, \*\*<a href="src/dodopayments/types/products/localized_price_update_params.py">params</a>) -> <a href="./src/dodopayments/types/products/localized_price.py">LocalizedPrice</a></code>
- <code title="get /products/{product_id}/localized-prices">client.products.localized_prices.<a href="./src/dodopayments/resources/products/localized_prices.py">list</a>(product_id) -> <a href="./src/dodopayments/types/products/list_localized_prices_response.py">ListLocalizedPricesResponse</a></code>
- <code title="delete /products/{product_id}/localized-prices/{id}">client.products.localized_prices.<a href="./src/dodopayments/resources/products/localized_prices.py">archive</a>(id, \*, product_id) -> None</code>

# Misc

Types:

```python
from dodopayments.types import (
    CountryCode,
    Currency,
    FeeAmount,
    Locale,
    LocaleInfo,
    Metadata,
    TaxCategory,
    Translation,
    TranslationsListResponse,
    MiscListLocalesResponse,
    MiscListSupportedCountriesResponse,
)
```

Methods:

- <code title="get /locales">client.misc.<a href="./src/dodopayments/resources/misc.py">list_locales</a>() -> <a href="./src/dodopayments/types/misc_list_locales_response.py">MiscListLocalesResponse</a></code>
- <code title="get /checkout/supported_countries">client.misc.<a href="./src/dodopayments/resources/misc.py">list_supported_countries</a>() -> <a href="./src/dodopayments/types/misc_list_supported_countries_response.py">MiscListSupportedCountriesResponse</a></code>

# Discounts

Types:

```python
from dodopayments.types import (
    Discount,
    DiscountDetail,
    DiscountType,
    DiscountRetrieveReservationsResponse,
)
```

Methods:

- <code title="post /discounts">client.discounts.<a href="./src/dodopayments/resources/discounts.py">create</a>(\*\*<a href="src/dodopayments/types/discount_create_params.py">params</a>) -> <a href="./src/dodopayments/types/discount.py">Discount</a></code>
- <code title="get /discounts/{discount_id}">client.discounts.<a href="./src/dodopayments/resources/discounts.py">retrieve</a>(discount_id) -> <a href="./src/dodopayments/types/discount.py">Discount</a></code>
- <code title="patch /discounts/{discount_id}">client.discounts.<a href="./src/dodopayments/resources/discounts.py">update</a>(discount_id, \*\*<a href="src/dodopayments/types/discount_update_params.py">params</a>) -> <a href="./src/dodopayments/types/discount.py">Discount</a></code>
- <code title="get /discounts">client.discounts.<a href="./src/dodopayments/resources/discounts.py">list</a>(\*\*<a href="src/dodopayments/types/discount_list_params.py">params</a>) -> <a href="./src/dodopayments/types/discount.py">SyncDefaultPageNumberPagination[Discount]</a></code>
- <code title="delete /discounts/{discount_id}">client.discounts.<a href="./src/dodopayments/resources/discounts.py">delete</a>(discount_id) -> None</code>
- <code title="get /discounts/code/{code}">client.discounts.<a href="./src/dodopayments/resources/discounts.py">retrieve_by_code</a>(code) -> <a href="./src/dodopayments/types/discount.py">Discount</a></code>
- <code title="get /discounts/{discount_id}/reservations">client.discounts.<a href="./src/dodopayments/resources/discounts.py">retrieve_reservations</a>(discount_id) -> <a href="./src/dodopayments/types/discount_retrieve_reservations_response.py">DiscountRetrieveReservationsResponse</a></code>

# UpsellFunnels

Types:

```python
from dodopayments.types import (
    UpsellDraftOffer,
    UpsellFunnel,
    UpsellFunnelDraft,
    UpsellFunnelListItem,
    UpsellFunnelStatus,
    UpsellFunnelTrigger,
    UpsellFunnelVersion,
    UpsellLiveCollection,
    UpsellLiveProduct,
    UpsellOffer,
    UpsellOfferAddon,
    UpsellOfferCondition,
    UpsellOfferKind,
    UpsellProductOptions,
    UpsellReport,
    UpsellReportEdge,
    UpsellReportOffer,
    UpsellReportRevenue,
    UpsellTriggerScope,
    UpsellTriggerSummary,
    UpsellUpgradeProduct,
)
```

Methods:

- <code title="post /upsell-funnels">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">create</a>(\*\*<a href="src/dodopayments/types/upsell_funnel_create_params.py">params</a>) -> <a href="./src/dodopayments/types/upsell_funnel.py">UpsellFunnel</a></code>
- <code title="get /upsell-funnels/{id}">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">retrieve</a>(id) -> <a href="./src/dodopayments/types/upsell_funnel.py">UpsellFunnel</a></code>
- <code title="patch /upsell-funnels/{id}">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">update</a>(id, \*\*<a href="src/dodopayments/types/upsell_funnel_update_params.py">params</a>) -> <a href="./src/dodopayments/types/upsell_funnel.py">UpsellFunnel</a></code>
- <code title="get /upsell-funnels">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">list</a>(\*\*<a href="src/dodopayments/types/upsell_funnel_list_params.py">params</a>) -> <a href="./src/dodopayments/types/upsell_funnel_list_item.py">SyncDefaultPageNumberPagination[UpsellFunnelListItem]</a></code>
- <code title="post /upsell-funnels/{id}/archive">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">archive</a>(id) -> <a href="./src/dodopayments/types/upsell_funnel.py">UpsellFunnel</a></code>
- <code title="post /upsell-funnels/{id}/publish">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">publish</a>(id) -> <a href="./src/dodopayments/types/upsell_funnel.py">UpsellFunnel</a></code>
- <code title="post /upsell-funnels/{id}/restore">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">restore</a>(id) -> <a href="./src/dodopayments/types/upsell_funnel.py">UpsellFunnel</a></code>
- <code title="get /upsell-funnels/product-options">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">retrieve_product_options</a>(\*\*<a href="src/dodopayments/types/upsell_funnel_retrieve_product_options_params.py">params</a>) -> <a href="./src/dodopayments/types/upsell_product_options.py">UpsellProductOptions</a></code>
- <code title="get /upsell-funnels/{id}/report">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">retrieve_report</a>(id, \*\*<a href="src/dodopayments/types/upsell_funnel_retrieve_report_params.py">params</a>) -> <a href="./src/dodopayments/types/upsell_report.py">UpsellReport</a></code>
- <code title="post /upsell-funnels/{id}/unpublish">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">unpublish</a>(id) -> <a href="./src/dodopayments/types/upsell_funnel.py">UpsellFunnel</a></code>
- <code title="put /upsell-funnels/{id}/draft">client.upsell_funnels.<a href="./src/dodopayments/resources/upsell_funnels.py">update_draft</a>(id, \*\*<a href="src/dodopayments/types/upsell_funnel_update_draft_params.py">params</a>) -> <a href="./src/dodopayments/types/upsell_funnel.py">UpsellFunnel</a></code>

# UpsellJourneys

Types:

```python
from dodopayments.types import (
    UpsellJourney,
    UpsellJourneyStatus,
    UpsellJourneyStep,
    UpsellPayMode,
    UpsellStepOutcome,
)
```

Methods:

- <code title="get /upsell-journeys/{id}">client.upsell_journeys.<a href="./src/dodopayments/resources/upsell_journeys.py">retrieve</a>(id) -> <a href="./src/dodopayments/types/upsell_journey.py">UpsellJourney</a></code>

# Addons

Types:

```python
from dodopayments.types import (
    AddonPriceTier,
    AddonPricingModel,
    AddonResponse,
    AddonTrialBilling,
    PriceBreakdown,
    AddonUpdateImagesResponse,
)
```

Methods:

- <code title="post /addons">client.addons.<a href="./src/dodopayments/resources/addons/addons.py">create</a>(\*\*<a href="src/dodopayments/types/addon_create_params.py">params</a>) -> <a href="./src/dodopayments/types/addon_response.py">AddonResponse</a></code>
- <code title="get /addons/{id}">client.addons.<a href="./src/dodopayments/resources/addons/addons.py">retrieve</a>(id, \*\*<a href="src/dodopayments/types/addon_retrieve_params.py">params</a>) -> <a href="./src/dodopayments/types/addon_response.py">AddonResponse</a></code>
- <code title="patch /addons/{id}">client.addons.<a href="./src/dodopayments/resources/addons/addons.py">update</a>(id, \*\*<a href="src/dodopayments/types/addon_update_params.py">params</a>) -> <a href="./src/dodopayments/types/addon_response.py">AddonResponse</a></code>
- <code title="get /addons">client.addons.<a href="./src/dodopayments/resources/addons/addons.py">list</a>(\*\*<a href="src/dodopayments/types/addon_list_params.py">params</a>) -> <a href="./src/dodopayments/types/addon_response.py">SyncDefaultPageNumberPagination[AddonResponse]</a></code>
- <code title="delete /addons/{id}">client.addons.<a href="./src/dodopayments/resources/addons/addons.py">delete</a>(id) -> None</code>
- <code title="post /addons/{id}/unarchive">client.addons.<a href="./src/dodopayments/resources/addons/addons.py">unarchive</a>(id) -> None</code>
- <code title="put /addons/{id}/images">client.addons.<a href="./src/dodopayments/resources/addons/addons.py">update_images</a>(id) -> <a href="./src/dodopayments/types/addon_update_images_response.py">AddonUpdateImagesResponse</a></code>

## Translations

Methods:

- <code title="put /addons/{id}/translations/{locale}">client.addons.translations.<a href="./src/dodopayments/resources/addons/translations.py">update</a>(locale, \*, id, \*\*<a href="src/dodopayments/types/addons/translation_update_params.py">params</a>) -> <a href="./src/dodopayments/types/translation.py">Translation</a></code>
- <code title="get /addons/{id}/translations">client.addons.translations.<a href="./src/dodopayments/resources/addons/translations.py">list</a>(id, \*\*<a href="src/dodopayments/types/addons/translation_list_params.py">params</a>) -> <a href="./src/dodopayments/types/translations_list_response.py">TranslationsListResponse</a></code>
- <code title="delete /addons/{id}/translations/{locale}">client.addons.translations.<a href="./src/dodopayments/resources/addons/translations.py">delete</a>(locale, \*, id) -> None</code>

# Brands

Types:

```python
from dodopayments.types import (
    Brand,
    BrandListResponse,
    BrandArchiveResponse,
    BrandUpdateImagesResponse,
)
```

Methods:

- <code title="post /brands">client.brands.<a href="./src/dodopayments/resources/brands/brands.py">create</a>(\*\*<a href="src/dodopayments/types/brand_create_params.py">params</a>) -> <a href="./src/dodopayments/types/brand.py">Brand</a></code>
- <code title="get /brands/{id}">client.brands.<a href="./src/dodopayments/resources/brands/brands.py">retrieve</a>(id) -> <a href="./src/dodopayments/types/brand.py">Brand</a></code>
- <code title="patch /brands/{id}">client.brands.<a href="./src/dodopayments/resources/brands/brands.py">update</a>(id, \*\*<a href="src/dodopayments/types/brand_update_params.py">params</a>) -> <a href="./src/dodopayments/types/brand.py">Brand</a></code>
- <code title="get /brands">client.brands.<a href="./src/dodopayments/resources/brands/brands.py">list</a>(\*\*<a href="src/dodopayments/types/brand_list_params.py">params</a>) -> <a href="./src/dodopayments/types/brand_list_response.py">BrandListResponse</a></code>
- <code title="post /brands/{id}/archive">client.brands.<a href="./src/dodopayments/resources/brands/brands.py">archive</a>(id, \*\*<a href="src/dodopayments/types/brand_archive_params.py">params</a>) -> <a href="./src/dodopayments/types/brand_archive_response.py">BrandArchiveResponse</a></code>
- <code title="put /brands/{id}/images">client.brands.<a href="./src/dodopayments/resources/brands/brands.py">update_images</a>(id) -> <a href="./src/dodopayments/types/brand_update_images_response.py">BrandUpdateImagesResponse</a></code>

## Policies

Types:

```python
from dodopayments.types.brands import BrandPolicies
```

Methods:

- <code title="get /brands/{id}/policies">client.brands.policies.<a href="./src/dodopayments/resources/brands/policies.py">retrieve</a>(id) -> <a href="./src/dodopayments/types/brands/brand_policies.py">BrandPolicies</a></code>
- <code title="put /brands/{id}/policies">client.brands.policies.<a href="./src/dodopayments/resources/brands/policies.py">update</a>(id, \*\*<a href="src/dodopayments/types/brands/policy_update_params.py">params</a>) -> <a href="./src/dodopayments/types/brands/brand_policies.py">BrandPolicies</a></code>

# Webhooks

Types:

```python
from dodopayments.types import (
    WebhookDetails,
    WebhookRetrieveSecretResponse,
    AbandonedCheckoutDetectedWebhookEvent,
    AbandonedCheckoutRecoveredWebhookEvent,
    CheckoutSessionBlockedWebhookEvent,
    CheckoutSessionCreatedWebhookEvent,
    CheckoutSessionExpiredWebhookEvent,
    CheckoutSessionUpdatedWebhookEvent,
    CreditAddedWebhookEvent,
    CreditAutoTopUpFailedWebhookEvent,
    CreditAutoTopUpSucceededWebhookEvent,
    CreditBalanceLowWebhookEvent,
    CreditDeductedWebhookEvent,
    CreditExpiredWebhookEvent,
    CreditManualAdjustmentWebhookEvent,
    CreditOverageChargedWebhookEvent,
    CreditOverageResetWebhookEvent,
    CreditRolledOverWebhookEvent,
    CreditRolloverForfeitedWebhookEvent,
    CustomerCreatedWebhookEvent,
    CustomerUpdatedWebhookEvent,
    DiscountCreatedWebhookEvent,
    DiscountDeletedWebhookEvent,
    DiscountUpdatedWebhookEvent,
    DisputeAcceptedWebhookEvent,
    DisputeCancelledWebhookEvent,
    DisputeChallengedWebhookEvent,
    DisputeExpiredWebhookEvent,
    DisputeLostWebhookEvent,
    DisputeOpenedWebhookEvent,
    DisputeWonWebhookEvent,
    DunningRecoveredWebhookEvent,
    DunningStartedWebhookEvent,
    EntitlementGrantCreatedWebhookEvent,
    EntitlementGrantDeliveredWebhookEvent,
    EntitlementGrantFailedWebhookEvent,
    EntitlementGrantRevokedWebhookEvent,
    InvoiceFinalizedWebhookEvent,
    InvoiceMarkedUncollectableWebhookEvent,
    InvoicePaidWebhookEvent,
    InvoicePastDueWebhookEvent,
    InvoicePaymentFailedWebhookEvent,
    InvoiceReopenedWebhookEvent,
    InvoiceSentWebhookEvent,
    InvoiceVoidedWebhookEvent,
    LicenseKeyCreatedWebhookEvent,
    PaymentCancelledWebhookEvent,
    PaymentFailedWebhookEvent,
    PaymentProcessingWebhookEvent,
    PaymentSucceededWebhookEvent,
    PayoutCreatedWebhookEvent,
    PayoutFailedWebhookEvent,
    PayoutInProgressWebhookEvent,
    PayoutOnHoldWebhookEvent,
    PayoutSuccessWebhookEvent,
    ProductCreatedWebhookEvent,
    ProductUpdatedWebhookEvent,
    RefundFailedWebhookEvent,
    RefundSucceededWebhookEvent,
    SubscriptionActiveWebhookEvent,
    SubscriptionCancelledWebhookEvent,
    SubscriptionExpiredWebhookEvent,
    SubscriptionFailedWebhookEvent,
    SubscriptionOnHoldWebhookEvent,
    SubscriptionPastDueWebhookEvent,
    SubscriptionPausedWebhookEvent,
    SubscriptionPaymentMethodInactiveWebhookEvent,
    SubscriptionPlanChangedWebhookEvent,
    SubscriptionReactivatedWebhookEvent,
    SubscriptionRenewedWebhookEvent,
    SubscriptionUnpausedWebhookEvent,
    SubscriptionUpcomingResumeWebhookEvent,
    SubscriptionUpdatePaymentMethodWebhookEvent,
    SubscriptionUpdatedWebhookEvent,
    AbandonedCheckoutDetectedWebhookEvent,
    AbandonedCheckoutRecoveredWebhookEvent,
    CheckoutSessionBlockedWebhookEvent,
    CheckoutSessionCreatedWebhookEvent,
    CheckoutSessionExpiredWebhookEvent,
    CheckoutSessionUpdatedWebhookEvent,
    CreditAddedWebhookEvent,
    CreditAutoTopUpFailedWebhookEvent,
    CreditAutoTopUpSucceededWebhookEvent,
    CreditBalanceLowWebhookEvent,
    CreditDeductedWebhookEvent,
    CreditExpiredWebhookEvent,
    CreditManualAdjustmentWebhookEvent,
    CreditOverageChargedWebhookEvent,
    CreditOverageResetWebhookEvent,
    CreditRolledOverWebhookEvent,
    CreditRolloverForfeitedWebhookEvent,
    CustomerCreatedWebhookEvent,
    CustomerUpdatedWebhookEvent,
    DiscountCreatedWebhookEvent,
    DiscountDeletedWebhookEvent,
    DiscountUpdatedWebhookEvent,
    DisputeAcceptedWebhookEvent,
    DisputeCancelledWebhookEvent,
    DisputeChallengedWebhookEvent,
    DisputeExpiredWebhookEvent,
    DisputeLostWebhookEvent,
    DisputeOpenedWebhookEvent,
    DisputeWonWebhookEvent,
    DunningRecoveredWebhookEvent,
    DunningStartedWebhookEvent,
    EntitlementGrantCreatedWebhookEvent,
    EntitlementGrantDeliveredWebhookEvent,
    EntitlementGrantFailedWebhookEvent,
    EntitlementGrantRevokedWebhookEvent,
    InvoiceFinalizedWebhookEvent,
    InvoiceMarkedUncollectableWebhookEvent,
    InvoicePaidWebhookEvent,
    InvoicePastDueWebhookEvent,
    InvoicePaymentFailedWebhookEvent,
    InvoiceReopenedWebhookEvent,
    InvoiceSentWebhookEvent,
    InvoiceVoidedWebhookEvent,
    LicenseKeyCreatedWebhookEvent,
    PaymentCancelledWebhookEvent,
    PaymentFailedWebhookEvent,
    PaymentProcessingWebhookEvent,
    PaymentSucceededWebhookEvent,
    PayoutCreatedWebhookEvent,
    PayoutFailedWebhookEvent,
    PayoutInProgressWebhookEvent,
    PayoutOnHoldWebhookEvent,
    PayoutSuccessWebhookEvent,
    ProductCreatedWebhookEvent,
    ProductUpdatedWebhookEvent,
    RefundFailedWebhookEvent,
    RefundSucceededWebhookEvent,
    SubscriptionActiveWebhookEvent,
    SubscriptionCancelledWebhookEvent,
    SubscriptionExpiredWebhookEvent,
    SubscriptionFailedWebhookEvent,
    SubscriptionOnHoldWebhookEvent,
    SubscriptionPastDueWebhookEvent,
    SubscriptionPausedWebhookEvent,
    SubscriptionPaymentMethodInactiveWebhookEvent,
    SubscriptionPlanChangedWebhookEvent,
    SubscriptionReactivatedWebhookEvent,
    SubscriptionRenewedWebhookEvent,
    SubscriptionUnpausedWebhookEvent,
    SubscriptionUpcomingResumeWebhookEvent,
    SubscriptionUpdatePaymentMethodWebhookEvent,
    SubscriptionUpdatedWebhookEvent,
    UnsafeUnwrapWebhookEvent,
    UnwrapWebhookEvent,
)
```

Methods:

- <code title="post /webhooks">client.webhooks.<a href="./src/dodopayments/resources/webhooks/webhooks.py">create</a>(\*\*<a href="src/dodopayments/types/webhook_create_params.py">params</a>) -> <a href="./src/dodopayments/types/webhook_details.py">WebhookDetails</a></code>
- <code title="get /webhooks/{webhook_id}">client.webhooks.<a href="./src/dodopayments/resources/webhooks/webhooks.py">retrieve</a>(webhook_id) -> <a href="./src/dodopayments/types/webhook_details.py">WebhookDetails</a></code>
- <code title="patch /webhooks/{webhook_id}">client.webhooks.<a href="./src/dodopayments/resources/webhooks/webhooks.py">update</a>(webhook_id, \*\*<a href="src/dodopayments/types/webhook_update_params.py">params</a>) -> <a href="./src/dodopayments/types/webhook_details.py">WebhookDetails</a></code>
- <code title="get /webhooks">client.webhooks.<a href="./src/dodopayments/resources/webhooks/webhooks.py">list</a>(\*\*<a href="src/dodopayments/types/webhook_list_params.py">params</a>) -> <a href="./src/dodopayments/types/webhook_details.py">SyncCursorPagePagination[WebhookDetails]</a></code>
- <code title="delete /webhooks/{webhook_id}">client.webhooks.<a href="./src/dodopayments/resources/webhooks/webhooks.py">delete</a>(webhook_id) -> None</code>
- <code title="get /webhooks/{webhook_id}/secret">client.webhooks.<a href="./src/dodopayments/resources/webhooks/webhooks.py">retrieve_secret</a>(webhook_id) -> <a href="./src/dodopayments/types/webhook_retrieve_secret_response.py">WebhookRetrieveSecretResponse</a></code>

## Headers

Types:

```python
from dodopayments.types.webhooks import HeaderRetrieveResponse
```

Methods:

- <code title="get /webhooks/{webhook_id}/headers">client.webhooks.headers.<a href="./src/dodopayments/resources/webhooks/headers.py">retrieve</a>(webhook_id) -> <a href="./src/dodopayments/types/webhooks/header_retrieve_response.py">HeaderRetrieveResponse</a></code>
- <code title="patch /webhooks/{webhook_id}/headers">client.webhooks.headers.<a href="./src/dodopayments/resources/webhooks/headers.py">update</a>(webhook_id, \*\*<a href="src/dodopayments/types/webhooks/header_update_params.py">params</a>) -> None</code>

# WebhookEvents

Types:

```python
from dodopayments.types import WebhookEventType, WebhookPayload
```

# UsageEvents

Types:

```python
from dodopayments.types import Event, EventInput, UsageEventIngestResponse
```

Methods:

- <code title="get /events/{event_id}">client.usage_events.<a href="./src/dodopayments/resources/usage_events.py">retrieve</a>(event_id) -> <a href="./src/dodopayments/types/event.py">Event</a></code>
- <code title="get /events">client.usage_events.<a href="./src/dodopayments/resources/usage_events.py">list</a>(\*\*<a href="src/dodopayments/types/usage_event_list_params.py">params</a>) -> <a href="./src/dodopayments/types/event.py">SyncDefaultPageNumberPagination[Event]</a></code>
- <code title="post /events/ingest">client.usage_events.<a href="./src/dodopayments/resources/usage_events.py">ingest</a>(\*\*<a href="src/dodopayments/types/usage_event_ingest_params.py">params</a>) -> <a href="./src/dodopayments/types/usage_event_ingest_response.py">UsageEventIngestResponse</a></code>

# Meters

Types:

```python
from dodopayments.types import (
    Conjunction,
    FilterOperator,
    FilterType,
    Meter,
    MeterAggregation,
    MeterFilter,
)
```

Methods:

- <code title="post /meters">client.meters.<a href="./src/dodopayments/resources/meters/meters.py">create</a>(\*\*<a href="src/dodopayments/types/meter_create_params.py">params</a>) -> <a href="./src/dodopayments/types/meter.py">Meter</a></code>
- <code title="get /meters/{id}">client.meters.<a href="./src/dodopayments/resources/meters/meters.py">retrieve</a>(id, \*\*<a href="src/dodopayments/types/meter_retrieve_params.py">params</a>) -> <a href="./src/dodopayments/types/meter.py">Meter</a></code>
- <code title="patch /meters/{id}">client.meters.<a href="./src/dodopayments/resources/meters/meters.py">update</a>(id, \*\*<a href="src/dodopayments/types/meter_update_params.py">params</a>) -> <a href="./src/dodopayments/types/meter.py">Meter</a></code>
- <code title="get /meters">client.meters.<a href="./src/dodopayments/resources/meters/meters.py">list</a>(\*\*<a href="src/dodopayments/types/meter_list_params.py">params</a>) -> <a href="./src/dodopayments/types/meter.py">SyncDefaultPageNumberPagination[Meter]</a></code>
- <code title="delete /meters/{id}">client.meters.<a href="./src/dodopayments/resources/meters/meters.py">archive</a>(id) -> None</code>
- <code title="post /meters/{id}/unarchive">client.meters.<a href="./src/dodopayments/resources/meters/meters.py">unarchive</a>(id) -> None</code>

## Translations

Methods:

- <code title="put /meters/{id}/translations/{locale}">client.meters.translations.<a href="./src/dodopayments/resources/meters/translations.py">update</a>(locale, \*, id, \*\*<a href="src/dodopayments/types/meters/translation_update_params.py">params</a>) -> <a href="./src/dodopayments/types/translation.py">Translation</a></code>
- <code title="get /meters/{id}/translations">client.meters.translations.<a href="./src/dodopayments/resources/meters/translations.py">list</a>(id, \*\*<a href="src/dodopayments/types/meters/translation_list_params.py">params</a>) -> <a href="./src/dodopayments/types/translations_list_response.py">TranslationsListResponse</a></code>
- <code title="delete /meters/{id}/translations/{locale}">client.meters.translations.<a href="./src/dodopayments/resources/meters/translations.py">delete</a>(locale, \*, id) -> None</code>

# Balances

Types:

```python
from dodopayments.types import BalanceLedgerEntry
```

Methods:

- <code title="get /balances/ledger">client.balances.<a href="./src/dodopayments/resources/balances.py">retrieve_ledger</a>(\*\*<a href="src/dodopayments/types/balance_retrieve_ledger_params.py">params</a>) -> <a href="./src/dodopayments/types/balance_ledger_entry.py">SyncDefaultPageNumberPagination[BalanceLedgerEntry]</a></code>

# CreditEntitlements

Types:

```python
from dodopayments.types import (
    AutoTopUpRequest,
    AutoTopUpResponse,
    CbbOverageBehavior,
    CreditEntitlement,
)
```

Methods:

- <code title="post /credit-entitlements">client.credit_entitlements.<a href="./src/dodopayments/resources/credit_entitlements/credit_entitlements.py">create</a>(\*\*<a href="src/dodopayments/types/credit_entitlement_create_params.py">params</a>) -> <a href="./src/dodopayments/types/credit_entitlement.py">CreditEntitlement</a></code>
- <code title="get /credit-entitlements/{id}">client.credit_entitlements.<a href="./src/dodopayments/resources/credit_entitlements/credit_entitlements.py">retrieve</a>(id, \*\*<a href="src/dodopayments/types/credit_entitlement_retrieve_params.py">params</a>) -> <a href="./src/dodopayments/types/credit_entitlement.py">CreditEntitlement</a></code>
- <code title="patch /credit-entitlements/{id}">client.credit_entitlements.<a href="./src/dodopayments/resources/credit_entitlements/credit_entitlements.py">update</a>(id, \*\*<a href="src/dodopayments/types/credit_entitlement_update_params.py">params</a>) -> None</code>
- <code title="get /credit-entitlements">client.credit_entitlements.<a href="./src/dodopayments/resources/credit_entitlements/credit_entitlements.py">list</a>(\*\*<a href="src/dodopayments/types/credit_entitlement_list_params.py">params</a>) -> <a href="./src/dodopayments/types/credit_entitlement.py">SyncDefaultPageNumberPagination[CreditEntitlement]</a></code>
- <code title="delete /credit-entitlements/{id}">client.credit_entitlements.<a href="./src/dodopayments/resources/credit_entitlements/credit_entitlements.py">delete</a>(id) -> None</code>
- <code title="post /credit-entitlements/{id}/undelete">client.credit_entitlements.<a href="./src/dodopayments/resources/credit_entitlements/credit_entitlements.py">undelete</a>(id) -> None</code>

## Translations

Types:

```python
from dodopayments.types.credit_entitlements import (
    CreditEntitlementTranslation,
    CreditEntitlementTranslationsListResponse,
)
```

Methods:

- <code title="put /credit-entitlements/{id}/translations/{locale}">client.credit_entitlements.translations.<a href="./src/dodopayments/resources/credit_entitlements/translations.py">update</a>(locale, \*, id, \*\*<a href="src/dodopayments/types/credit_entitlements/translation_update_params.py">params</a>) -> <a href="./src/dodopayments/types/credit_entitlements/credit_entitlement_translation.py">CreditEntitlementTranslation</a></code>
- <code title="get /credit-entitlements/{id}/translations">client.credit_entitlements.translations.<a href="./src/dodopayments/resources/credit_entitlements/translations.py">list</a>(id, \*\*<a href="src/dodopayments/types/credit_entitlements/translation_list_params.py">params</a>) -> <a href="./src/dodopayments/types/credit_entitlements/credit_entitlement_translations_list_response.py">CreditEntitlementTranslationsListResponse</a></code>
- <code title="delete /credit-entitlements/{id}/translations/{locale}">client.credit_entitlements.translations.<a href="./src/dodopayments/resources/credit_entitlements/translations.py">delete</a>(locale, \*, id) -> None</code>

## Balances

Types:

```python
from dodopayments.types.credit_entitlements import (
    CreditLedgerEntry,
    CustomerCreditBalance,
    LedgerEntryType,
    BalanceCreateLedgerEntryResponse,
    BalanceListGrantsResponse,
)
```

Methods:

- <code title="get /credit-entitlements/{credit_entitlement_id}/balances/{customer_id}">client.credit_entitlements.balances.<a href="./src/dodopayments/resources/credit_entitlements/balances.py">retrieve</a>(customer_id, \*, credit_entitlement_id) -> <a href="./src/dodopayments/types/credit_entitlements/customer_credit_balance.py">CustomerCreditBalance</a></code>
- <code title="get /credit-entitlements/{credit_entitlement_id}/balances">client.credit_entitlements.balances.<a href="./src/dodopayments/resources/credit_entitlements/balances.py">list</a>(credit_entitlement_id, \*\*<a href="src/dodopayments/types/credit_entitlements/balance_list_params.py">params</a>) -> <a href="./src/dodopayments/types/credit_entitlements/customer_credit_balance.py">SyncDefaultPageNumberPagination[CustomerCreditBalance]</a></code>
- <code title="post /credit-entitlements/{credit_entitlement_id}/balances/{customer_id}/ledger-entries">client.credit_entitlements.balances.<a href="./src/dodopayments/resources/credit_entitlements/balances.py">create_ledger_entry</a>(customer_id, \*, credit_entitlement_id, \*\*<a href="src/dodopayments/types/credit_entitlements/balance_create_ledger_entry_params.py">params</a>) -> <a href="./src/dodopayments/types/credit_entitlements/balance_create_ledger_entry_response.py">BalanceCreateLedgerEntryResponse</a></code>
- <code title="get /credit-entitlements/{credit_entitlement_id}/balances/{customer_id}/grants">client.credit_entitlements.balances.<a href="./src/dodopayments/resources/credit_entitlements/balances.py">list_grants</a>(customer_id, \*, credit_entitlement_id, \*\*<a href="src/dodopayments/types/credit_entitlements/balance_list_grants_params.py">params</a>) -> <a href="./src/dodopayments/types/credit_entitlements/balance_list_grants_response.py">SyncDefaultPageNumberPagination[BalanceListGrantsResponse]</a></code>
- <code title="get /credit-entitlements/{credit_entitlement_id}/balances/{customer_id}/ledger">client.credit_entitlements.balances.<a href="./src/dodopayments/resources/credit_entitlements/balances.py">list_ledger</a>(customer_id, \*, credit_entitlement_id, \*\*<a href="src/dodopayments/types/credit_entitlements/balance_list_ledger_params.py">params</a>) -> <a href="./src/dodopayments/types/credit_entitlements/credit_ledger_entry.py">SyncDefaultPageNumberPagination[CreditLedgerEntry]</a></code>

# Entitlements

Types:

```python
from dodopayments.types import (
    Entitlement,
    EntitlementIntegrationType,
    Feature,
    FeatureType,
    GitHubPermission,
    IntegrationConfig,
    IntegrationConfigResponse,
)
```

Methods:

- <code title="post /entitlements">client.entitlements.<a href="./src/dodopayments/resources/entitlements/entitlements.py">create</a>(\*\*<a href="src/dodopayments/types/entitlement_create_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlement.py">Entitlement</a></code>
- <code title="get /entitlements/{id}">client.entitlements.<a href="./src/dodopayments/resources/entitlements/entitlements.py">retrieve</a>(id, \*\*<a href="src/dodopayments/types/entitlement_retrieve_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlement.py">Entitlement</a></code>
- <code title="patch /entitlements/{id}">client.entitlements.<a href="./src/dodopayments/resources/entitlements/entitlements.py">update</a>(id, \*\*<a href="src/dodopayments/types/entitlement_update_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlement.py">Entitlement</a></code>
- <code title="get /entitlements">client.entitlements.<a href="./src/dodopayments/resources/entitlements/entitlements.py">list</a>(\*\*<a href="src/dodopayments/types/entitlement_list_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlement.py">SyncDefaultPageNumberPagination[Entitlement]</a></code>
- <code title="delete /entitlements/{id}">client.entitlements.<a href="./src/dodopayments/resources/entitlements/entitlements.py">delete</a>(id) -> None</code>

## Translations

Types:

```python
from dodopayments.types.entitlements import (
    EntitlementTranslation,
    EntitlementTranslationsListResponse,
)
```

Methods:

- <code title="put /entitlements/{id}/translations/{locale}">client.entitlements.translations.<a href="./src/dodopayments/resources/entitlements/translations.py">update</a>(locale, \*, id, \*\*<a href="src/dodopayments/types/entitlements/translation_update_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlements/entitlement_translation.py">EntitlementTranslation</a></code>
- <code title="get /entitlements/{id}/translations">client.entitlements.translations.<a href="./src/dodopayments/resources/entitlements/translations.py">list</a>(id, \*\*<a href="src/dodopayments/types/entitlements/translation_list_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlements/entitlement_translations_list_response.py">EntitlementTranslationsListResponse</a></code>
- <code title="delete /entitlements/{id}/translations/{locale}">client.entitlements.translations.<a href="./src/dodopayments/resources/entitlements/translations.py">delete</a>(locale, \*, id) -> None</code>

## Files

Types:

```python
from dodopayments.types.entitlements import FileUploadResponse
```

Methods:

- <code title="delete /entitlements/{id}/files/{file_id}">client.entitlements.files.<a href="./src/dodopayments/resources/entitlements/files.py">delete</a>(file_id, \*, id) -> None</code>
- <code title="post /entitlements/{id}/files">client.entitlements.files.<a href="./src/dodopayments/resources/entitlements/files.py">upload</a>(id) -> <a href="./src/dodopayments/types/entitlements/file_upload_response.py">FileUploadResponse</a></code>

## Grants

Types:

```python
from dodopayments.types.entitlements import EntitlementGrant, LicenseKeyGrant
```

Methods:

- <code title="post /entitlements/{id}/grants">client.entitlements.grants.<a href="./src/dodopayments/resources/entitlements/grants.py">create</a>(id, \*\*<a href="src/dodopayments/types/entitlements/grant_create_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlements/entitlement_grant.py">EntitlementGrant</a></code>
- <code title="patch /entitlements/{id}/grants/{grant_id}">client.entitlements.grants.<a href="./src/dodopayments/resources/entitlements/grants.py">update</a>(grant_id, \*, id, \*\*<a href="src/dodopayments/types/entitlements/grant_update_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlements/entitlement_grant.py">EntitlementGrant</a></code>
- <code title="get /entitlements/{id}/grants">client.entitlements.grants.<a href="./src/dodopayments/resources/entitlements/grants.py">list</a>(id, \*\*<a href="src/dodopayments/types/entitlements/grant_list_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlements/entitlement_grant.py">SyncDefaultPageNumberPagination[EntitlementGrant]</a></code>
- <code title="post /grants/{grant_id}/license-key">client.entitlements.grants.<a href="./src/dodopayments/resources/entitlements/grants.py">fulfill_license_key</a>(grant_id, \*\*<a href="src/dodopayments/types/entitlements/grant_fulfill_license_key_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlements/entitlement_grant.py">EntitlementGrant</a></code>
- <code title="get /entitlements/grants">client.entitlements.grants.<a href="./src/dodopayments/resources/entitlements/grants.py">list_all</a>(\*\*<a href="src/dodopayments/types/entitlements/grant_list_all_params.py">params</a>) -> <a href="./src/dodopayments/types/entitlements/entitlement_grant.py">SyncDefaultPageNumberPagination[EntitlementGrant]</a></code>
- <code title="delete /entitlements/{id}/grants/{grant_id}">client.entitlements.grants.<a href="./src/dodopayments/resources/entitlements/grants.py">revoke</a>(grant_id, \*, id) -> <a href="./src/dodopayments/types/entitlements/entitlement_grant.py">EntitlementGrant</a></code>

# ProductCollections

Types:

```python
from dodopayments.types import (
    ProductCollection,
    ProductCollectionListResponse,
    ProductCollectionUnarchiveResponse,
    ProductCollectionUpdateImagesResponse,
)
```

Methods:

- <code title="post /product-collections">client.product_collections.<a href="./src/dodopayments/resources/product_collections/product_collections.py">create</a>(\*\*<a href="src/dodopayments/types/product_collection_create_params.py">params</a>) -> <a href="./src/dodopayments/types/product_collection.py">ProductCollection</a></code>
- <code title="get /product-collections/{id}">client.product_collections.<a href="./src/dodopayments/resources/product_collections/product_collections.py">retrieve</a>(id, \*\*<a href="src/dodopayments/types/product_collection_retrieve_params.py">params</a>) -> <a href="./src/dodopayments/types/product_collection.py">ProductCollection</a></code>
- <code title="patch /product-collections/{id}">client.product_collections.<a href="./src/dodopayments/resources/product_collections/product_collections.py">update</a>(id, \*\*<a href="src/dodopayments/types/product_collection_update_params.py">params</a>) -> None</code>
- <code title="get /product-collections">client.product_collections.<a href="./src/dodopayments/resources/product_collections/product_collections.py">list</a>(\*\*<a href="src/dodopayments/types/product_collection_list_params.py">params</a>) -> <a href="./src/dodopayments/types/product_collection_list_response.py">SyncDefaultPageNumberPagination[ProductCollectionListResponse]</a></code>
- <code title="delete /product-collections/{id}">client.product_collections.<a href="./src/dodopayments/resources/product_collections/product_collections.py">delete</a>(id) -> None</code>
- <code title="post /product-collections/{id}/unarchive">client.product_collections.<a href="./src/dodopayments/resources/product_collections/product_collections.py">unarchive</a>(id) -> <a href="./src/dodopayments/types/product_collection_unarchive_response.py">ProductCollectionUnarchiveResponse</a></code>
- <code title="put /product-collections/{id}/images">client.product_collections.<a href="./src/dodopayments/resources/product_collections/product_collections.py">update_images</a>(id, \*\*<a href="src/dodopayments/types/product_collection_update_images_params.py">params</a>) -> <a href="./src/dodopayments/types/product_collection_update_images_response.py">ProductCollectionUpdateImagesResponse</a></code>

## Translations

Methods:

- <code title="put /product-collections/{id}/translations/{locale}">client.product_collections.translations.<a href="./src/dodopayments/resources/product_collections/translations.py">update</a>(locale, \*, id, \*\*<a href="src/dodopayments/types/product_collections/translation_update_params.py">params</a>) -> <a href="./src/dodopayments/types/translation.py">Translation</a></code>
- <code title="get /product-collections/{id}/translations">client.product_collections.translations.<a href="./src/dodopayments/resources/product_collections/translations.py">list</a>(id, \*\*<a href="src/dodopayments/types/product_collections/translation_list_params.py">params</a>) -> <a href="./src/dodopayments/types/translations_list_response.py">TranslationsListResponse</a></code>
- <code title="delete /product-collections/{id}/translations/{locale}">client.product_collections.translations.<a href="./src/dodopayments/resources/product_collections/translations.py">delete</a>(locale, \*, id) -> None</code>

## Groups

Types:

```python
from dodopayments.types.product_collections import (
    GroupProduct,
    ProductCollectionGroupDetails,
    ProductCollectionGroupResponse,
)
```

Methods:

- <code title="post /product-collections/{id}/groups">client.product_collections.groups.<a href="./src/dodopayments/resources/product_collections/groups/groups.py">create</a>(id, \*\*<a href="src/dodopayments/types/product_collections/group_create_params.py">params</a>) -> <a href="./src/dodopayments/types/product_collections/product_collection_group_response.py">ProductCollectionGroupResponse</a></code>
- <code title="patch /product-collections/{id}/groups/{group_id}">client.product_collections.groups.<a href="./src/dodopayments/resources/product_collections/groups/groups.py">update</a>(group_id, \*, id, \*\*<a href="src/dodopayments/types/product_collections/group_update_params.py">params</a>) -> None</code>
- <code title="delete /product-collections/{id}/groups/{group_id}">client.product_collections.groups.<a href="./src/dodopayments/resources/product_collections/groups/groups.py">delete</a>(group_id, \*, id) -> None</code>

### Items

Types:

```python
from dodopayments.types.product_collections.groups import (
    ProductCollectionProduct,
    ItemCreateResponse,
)
```

Methods:

- <code title="post /product-collections/{id}/groups/{group_id}/items">client.product_collections.groups.items.<a href="./src/dodopayments/resources/product_collections/groups/items.py">create</a>(group_id, \*, id, \*\*<a href="src/dodopayments/types/product_collections/groups/item_create_params.py">params</a>) -> <a href="./src/dodopayments/types/product_collections/groups/item_create_response.py">ItemCreateResponse</a></code>
- <code title="patch /product-collections/{id}/groups/{group_id}/items/{item_id}">client.product_collections.groups.items.<a href="./src/dodopayments/resources/product_collections/groups/items.py">update</a>(item_id, \*, id, group_id, \*\*<a href="src/dodopayments/types/product_collections/groups/item_update_params.py">params</a>) -> None</code>
- <code title="delete /product-collections/{id}/groups/{group_id}/items/{item_id}">client.product_collections.groups.items.<a href="./src/dodopayments/resources/product_collections/groups/items.py">delete</a>(item_id, \*, id, group_id) -> None</code>

# Moderation

Types:

```python
from dodopayments.types import (
    ModerationCategory,
    ModerationCategoryProvenance,
    ModerationCategoryScores,
    ModerationDecision,
    ModerationProvenance,
    ModerationRetrieveUsageResponse,
    ModerationScreenResponse,
)
```

Methods:

- <code title="get /moderation/usage">client.moderation.<a href="./src/dodopayments/resources/moderation.py">retrieve_usage</a>() -> <a href="./src/dodopayments/types/moderation_retrieve_usage_response.py">ModerationRetrieveUsageResponse</a></code>
- <code title="post /moderation/screen">client.moderation.<a href="./src/dodopayments/resources/moderation.py">screen</a>(\*\*<a href="src/dodopayments/types/moderation_screen_params.py">params</a>) -> <a href="./src/dodopayments/types/moderation_screen_response.py">ModerationScreenResponse</a></code>

# AppInstallation

Types:

```python
from dodopayments.types import AppInstallationRetrieveSettingsResponse
```

Methods:

- <code title="get /app-installation/settings">client.app_installation.<a href="./src/dodopayments/resources/app_installation.py">retrieve_settings</a>() -> <a href="./src/dodopayments/types/app_installation_retrieve_settings_response.py">AppInstallationRetrieveSettingsResponse</a></code>

# AuditLogs

Types:

```python
from dodopayments.types import AuditEntry
```

Methods:

- <code title="get /audit-logs/{id}">client.audit_logs.<a href="./src/dodopayments/resources/audit_logs.py">retrieve</a>(id) -> <a href="./src/dodopayments/types/audit_entry.py">AuditEntry</a></code>
- <code title="get /audit-logs">client.audit_logs.<a href="./src/dodopayments/resources/audit_logs.py">list</a>(\*\*<a href="src/dodopayments/types/audit_log_list_params.py">params</a>) -> <a href="./src/dodopayments/types/audit_entry.py">SyncItemsCursorPagination[AuditEntry]</a></code>

# SecurityHistory

Methods:

- <code title="get /security-history">client.security_history.<a href="./src/dodopayments/resources/security_history.py">list</a>(\*\*<a href="src/dodopayments/types/security_history_list_params.py">params</a>) -> <a href="./src/dodopayments/types/audit_entry.py">SyncItemsCursorPagination[AuditEntry]</a></code>

# Me

Types:

```python
from dodopayments.types import CredentialKind, MeCredential, MeResponse
```

Methods:

- <code title="get /me">client.me.<a href="./src/dodopayments/resources/me.py">retrieve</a>() -> <a href="./src/dodopayments/types/me_response.py">MeResponse</a></code>
